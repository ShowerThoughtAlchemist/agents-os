"""git_guard.py: Claude Code PreToolUse hook for lane sessions.

Blocks a Bash or PowerShell command that runs git anywhere in it, not only at
the start. Wire it with the matcher "Bash|PowerShell". Python 3, standard
library only, one file.

Hook contract (https://code.claude.com/docs/en/hooks):
- stdin: one JSON object; we read tool_name and tool_input.command.
- block: reason on stderr, exit 2. Claude sees stderr as the denial reason.
- allow: exit 0, print nothing.
- input that isn't JSON or has no string tool_input.command: allow.
- an unexpected error: exit 1 (non-blocking; a hook error notice shows).
"""

import base64
import json
import re
import sys

REASON = "Lanes never run Git. Ask the chief of staff."

# ---- BEGIN SHARED TOKENIZER (keep identical in git_guard.py and cd_guard.py) ----
#
# A small shell lexer, good enough for bash and PowerShell command lines. It
# splits a command into segments at command separators and gives each segment
# its words, its quoted strings and its bash heredoc bodies. It is not a full
# parser: it aims to find every word at command position, and errs toward
# finding too many rather than too few.

SEPARATORS = ";&|(){}"
MAX_DEPTH = 8
HERE_STRING_OPEN = re.compile(r"[ \t]*\r?\n")
# PowerShell reads curly quotes as quotes and a no-break space as a space.
PS_CHARS = str.maketrans({"‘": "'", "’": "'", "‚": "'",
                          "‛": "'", "“": '"', "”": '"',
                          "„": '"', " ": " "})


class Word:
    __slots__ = ("value", "raw", "qstart")

    def __init__(self, value, raw, qstart=None):
        self.value = value    # the word after quote and escape removal
        self.raw = raw        # same, but bash backslashes outside quotes kept
        self.qstart = qstart  # index in value where the first quoted part starts


class Segment:
    def __init__(self):
        self.words = []     # Word objects, in order
        self.strings = []   # (content, kind); kind: single, double, here-single, here-double
        self.heredocs = []  # (body, quoted) for bash heredocs


def tokenize(cmd, ps):
    """Split cmd into segments. ps=True uses PowerShell rules, else bash."""
    if ps:
        cmd = cmd.translate(PS_CHARS)
    segments = [Segment()]
    val, raw = [], []
    state = {"in_word": False, "len": 0, "qstart": None}
    pending = []  # heredocs waiting for the end of the line
    i, n = 0, len(cmd)

    def add(v, r=None, quoted=False):
        if quoted and state["qstart"] is None:
            state["qstart"] = state["len"]
        val.append(v)
        raw.append(v if r is None else r)
        state["len"] += len(v)
        state["in_word"] = True

    def end_word():
        if state["in_word"]:
            segments[-1].words.append(
                Word("".join(val), "".join(raw), state["qstart"]))
        val.clear()
        raw.clear()
        state.update(in_word=False, len=0, qstart=None)

    def end_segment():
        end_word()
        last = segments[-1]
        if last.words or last.strings or last.heredocs:
            segments.append(Segment())

    def read_heredocs(i):
        for seg, delim, quoted, strip_tabs in pending:
            lines = []
            while i < n:
                j = cmd.find("\n", i)
                if j == -1:
                    j = n
                line = cmd[i:j].rstrip("\r")
                i = j + 1
                check = line.lstrip("\t") if strip_tabs else line
                if check == delim:
                    break
                lines.append(line)
            seg.heredocs.append(("\n".join(lines), quoted))
        pending.clear()
        return min(i, n)

    while i < n:
        c = cmd[i]

        if c in "\r\n":
            end_segment()
            i += 1
            if c == "\r" and i < n and cmd[i] == "\n":
                i += 1
            if pending:
                i = read_heredocs(i)
            continue

        if c in " \t" or (ps and c.isspace()):
            end_word()
            i += 1
            continue

        if c == "#" and not state["in_word"]:  # comment to end of line
            j = cmd.find("\n", i)
            i = n if j == -1 else j
            continue

        if ps and cmd.startswith("<#", i) and not state["in_word"]:
            j = cmd.find("#>", i + 2)  # PowerShell block comment
            i = n if j == -1 else j + 2
            continue

        if c == "`" and not ps:  # bash command substitution
            end_segment()
            i += 1
            continue

        if c in SEPARATORS:
            end_segment()
            i += 1
            continue

        if not ps and cmd.startswith("<<<", i):  # bash here-string: plain word
            add("<<<")
            i += 3
            continue

        if not ps and cmd.startswith("<<", i) and not re.match(
                r"<<-?[ \t]*\d", cmd[i:i + 40]):  # heredoc, not 1<<2
            end_word()
            i += 2
            strip_tabs = False
            if i < n and cmd[i] == "-":
                strip_tabs = True
                i += 1
            while i < n and cmd[i] in " \t":
                i += 1
            delim, quoted = [], False
            while i < n and cmd[i] not in " \t\r\n" + SEPARATORS:
                if cmd[i] in "'\"\\":
                    quoted = True
                else:
                    delim.append(cmd[i])
                i += 1
            if delim:
                pending.append((segments[-1], "".join(delim), quoted, strip_tabs))
            continue

        if c == "$" and i + 1 < n and cmd[i + 1] == "{":  # ${name}: one word
            j = cmd.find("}", i + 2)
            j = n - 1 if j == -1 else j
            add(cmd[i:j + 1])
            i = j + 1
            continue

        if ps and c == "@" and i + 1 < n and cmd[i + 1] in "'\"":
            m = HERE_STRING_OPEN.match(cmd, i + 2)
            if m:  # PowerShell here-string @' ... '@ or @" ... "@
                q = cmd[i + 1]
                start = m.end()
                close = re.compile(r"\r?\n" + re.escape(q) + "@").search(cmd, start)
                end = close.start() if close else n
                content = cmd[start:end]
                kind = "here-single" if q == "'" else "here-double"
                segments[-1].strings.append((content, kind))
                add(content, quoted=True)
                i = close.end() if close else n
                continue

        if c == "'":
            j = cmd.find("'", i + 1)
            j = n if j == -1 else j
            content = cmd[i + 1:j]
            segments[-1].strings.append((content, "single"))
            add(content, quoted=True)
            i = j + 1
            continue

        if c == '"':
            i += 1
            buf = []
            while i < n and cmd[i] != '"':
                ch = cmd[i]
                if not ps and ch == "\\" and i + 1 < n and cmd[i + 1] in '$`"\\\n':
                    if cmd[i + 1] != "\n":
                        buf.append(cmd[i + 1])
                    i += 2
                    continue
                if ps and ch == "`" and i + 1 < n:
                    buf.append(cmd[i + 1])
                    i += 2
                    continue
                buf.append(ch)
                i += 1
            i += 1  # past the closing quote
            content = "".join(buf)
            segments[-1].strings.append((content, "double"))
            add(content, quoted=True)
            continue

        if not ps and c == "\\":  # bash escape outside quotes
            if i + 1 < n and cmd[i + 1] == "\n":
                i += 2  # line continuation
                continue
            if i + 1 < n:
                add(cmd[i + 1], "\\" + cmd[i + 1])
                i += 2
            else:
                add("\\")
                i += 1
            continue

        if ps and c == "`":  # PowerShell escape outside quotes
            if cmd.startswith("`\r\n", i):
                i += 3
                continue
            if cmd.startswith("`\n", i):
                i += 2
                continue
            if i + 1 < n:
                add(cmd[i + 1])
                i += 2
            else:
                i += 1
            continue

        add(c)
        i += 1

    end_word()
    return [s for s in segments if s.words or s.strings or s.heredocs]


def name_of(word):
    """Command name of a word: last path part, lower case, no .exe-style end."""
    base = re.split(r"[\\/]", word)[-1].lower()
    for ext in (".exe", ".cmd", ".bat", ".com"):
        if base.endswith(ext):
            return base[:-len(ext)]
    return base


ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*\+?=")
NUMBER = re.compile(r"^\d+(\.\d+)?[smhd]?$")
# PowerShell assignment: $x = ..., [string]$x += ..., and glued $x=...
PS_VAR = re.compile(r"^(\[[^\]]*\])*\$[\w:.{}]+$")
PS_ASSIGN_OPS = {"=", "+=", "-=", "*=", "/=", "%=", "??="}
PS_GLUED = re.compile(r"^(\[[^\]]*\])*\$[\w:.{}]+(?:\?\?|[-+*/%])?=(.+)$", re.S)
# A redirection before the command: 2>/dev/null git, > out.txt git
REDIRECT_FIRST = re.compile(r"^[\d*]?(>>?|<)")
BARE_REDIRECT_FIRST = re.compile(r"^[\d*]?(>>?|<)&?$")
FIND_EXEC = {"-exec", "-execdir", "-ok", "-okdir"}

# Words that only prefix the real command: shell keywords and negation.
KEYWORDS = {"!", "if", "then", "else", "elif", "elseif", "do", "while",
            "until", "coproc", "."}

# Words that run the command after them. Each maps to its options that take
# a value, so that value is skipped too. Other options are skipped alone.
LAUNCHERS = {
    "env": {"-u", "--unset", "-C", "--chdir"},
    "command": set(),
    "builtin": set(),
    "exec": {"-a"},
    "sudo": {"-u", "-g", "-h", "-p", "-r", "-t", "-U", "-C"},
    "doas": {"-u"},
    "time": {"-f", "-o"},
    "nohup": set(),
    "setsid": set(),
    "nice": {"-n"},
    "timeout": {"-s", "-k"},
    "stdbuf": {"-i", "-o", "-e"},
    "xargs": {"-I", "-n", "-L", "-P", "-d", "-s", "-E", "-a"},
    "watch": {"-n"},
    "gtimeout": {"-s", "-k"},
    "noglob": set(),
    "nocorrect": set(),
    "xcrun": {"-sdk", "--sdk", "-toolchain", "--toolchain"},
    "arch": {"-e", "-d", "-arch"},
    "caffeinate": {"-t", "-w"},
    "bash": {"-o", "-O", "--rcfile", "--init-file"},
    "sh": {"-o"},
    "zsh": {"-o"},
    "dash": {"-o"},
    "ksh": {"-o"},
    "cmd": set(),
    "call": set(),
    "wsl": {"-d", "--distribution", "-u", "--user", "--cd"},
    "powershell": {"-executionpolicy", "-ep", "-ex", "-file", "-f",
                   "-windowstyle", "-w", "-workingdirectory", "-wd",
                   "-configurationname", "-inputformat", "-outputformat",
                   "-settingsfile", "-version"},
    "pwsh": {"-executionpolicy", "-ep", "-ex", "-file", "-f",
             "-windowstyle", "-w", "-workingdirectory", "-wd",
             "-configurationname", "-inputformat", "-outputformat",
             "-settingsfile", "-version"},
}
CASE_FREE_OPTIONS = {"powershell", "pwsh", "cmd"}

# Launchers whose program can sit anywhere in the segment: every later word
# counts as a command word.
ANY_WORD_LAUNCHERS = {"start-process", "saps", "start"}

# Words that run their arguments as a new command line.
EVAL_WORDS = {"eval", "iex", "invoke-expression"}

# Words that run a shell, so text fed to them (strings, heredocs) is code.
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "cmd", "powershell", "pwsh",
          "wsl"} | EVAL_WORDS


def is_option(word):
    if word.startswith("-") and len(word) > 1:
        return True
    return re.fullmatch(r"/[A-Za-z?]{1,2}", word) is not None  # cmd /c, /k


def decode_encoded_command(text):
    try:
        return base64.b64decode(text, validate=False).decode("utf-16-le")
    except Exception:
        return ""


def command_positions(words):
    """Return (positions, rescans) for one segment.

    positions: indexes of words that run as a command.
    rescans: text to scan again as a whole command line (eval, iex,
    powershell -EncodedCommand).
    """
    positions, rescans = [], []
    i, n = 0, len(words)
    while i < n:
        w = words[i].value
        if PS_VAR.match(w) and i + 1 < n and words[i + 1].value in PS_ASSIGN_OPS:
            i += 2  # PowerShell: $x = <command>
            if i < n and words[i].qstart == 0:
                break  # $x = "text": a string, not a command
            continue
        m = PS_GLUED.match(w)
        if m:  # PowerShell: $x=<command>; rewrite the word in place
            if words[i].qstart is not None and words[i].qstart <= m.start(2):
                break  # $x='text': a string, not a command
            words[i] = Word(m.group(2), m.group(2))
            w = words[i].value
        if REDIRECT_FIRST.match(w):
            i += 2 if BARE_REDIRECT_FIRST.match(w) else 1  # 2>/dev/null git
            continue
        name = name_of(w)
        if ASSIGNMENT.match(w) or name in KEYWORDS:
            i += 1
            continue
        positions.append(i)
        if name in EVAL_WORDS:
            rest = words[i + 1:]
            while rest and is_option(rest[0].value):
                rest = rest[1:]  # iex -Command '...'
            rescans.append(" ".join(x.value for x in rest))
            break
        if name in ANY_WORD_LAUNCHERS:
            positions.extend(range(i + 1, n))
            break
        if name == "find":  # find ... -exec git ...
            positions.extend(k + 1 for k in range(i + 1, n - 1)
                             if words[k].value in FIND_EXEC)
            break
        if name == "command" and i + 1 < n and words[i + 1].value in ("-v", "-V"):
            break  # command -v only looks the name up
        if name not in LAUNCHERS:
            break
        opts = LAUNCHERS[name]
        case_free = name in CASE_FREE_OPTIONS
        i += 1
        while i < n:
            a = words[i].value
            key = a.lower() if case_free else a
            if name in ("powershell", "pwsh") and key.startswith("-e") and (
                    "-encodedcommand".startswith(key) or key == "-ec"):
                if i + 1 < n:
                    rescans.append(decode_encoded_command(words[i + 1].value))
                i += 2
                continue
            if key in opts:
                i += 2
                continue
            if is_option(a) or ASSIGNMENT.match(a) or NUMBER.match(a):
                i += 1
                continue
            break
    return positions, rescans

# ---- END SHARED TOKENIZER ----


def runs_git(cmd, ps, depth=0):
    """True if the command line runs git anywhere."""
    if depth > MAX_DEPTH:
        return False
    for seg in tokenize(cmd, ps):
        positions, rescans = command_positions(seg.words)
        for p in positions:
            w = seg.words[p]
            if name_of(w.value) == "git" or name_of(w.raw) == "git":
                return True
        for text in rescans:
            if runs_git(text, ps, depth + 1):
                return True
        shell_fed = any(name_of(seg.words[p].value) in SHELLS for p in positions)
        for content, kind in seg.strings:
            if kind.startswith("here-") and not shell_fed and not (
                    kind == "here-double" and "$(" in content):
                continue  # a here-string is data unless something runs it
            if (kind in ("single", "double") and len(content.split()) <= 1
                    and "$(" not in content and (ps or "`" not in content)):
                continue  # one token ("git", 'C:\Git') can't be a command line;
                # a quoted word at command position is checked above
            if runs_git(content, ps, depth + 1):
                return True
        for body, quoted in seg.heredocs:
            expands = not quoted and ("$(" in body or "`" in body)
            if (shell_fed or expands) and runs_git(body, ps, depth + 1):
                return True
    return False


def read_input():
    data = sys.stdin.buffer.read()
    try:
        obj = json.loads(data.decode("utf-8-sig"))
    except ValueError:
        return None
    return obj if isinstance(obj, dict) else None


def main():
    obj = read_input()
    if obj is None:
        return 0
    tool_input = obj.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0
    command = tool_input.get("command")
    if not isinstance(command, str):
        return 0
    ps = str(obj.get("tool_name", "")).lower() == "powershell"
    if runs_git(command, ps):
        sys.stderr.write(REASON + "\n")
        return 2
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except Exception as exc:  # visible, non-blocking error
        sys.stderr.write("git_guard: internal error: %s\n" % exc)
        code = 1
    sys.exit(code)
