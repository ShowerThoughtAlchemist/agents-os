"""Tests for git_guard.py. Standard library only.

Each test runs the hook as a subprocess with sample PreToolUse JSON on stdin
and checks the exit code and the stderr reason.

Run: python -m unittest discover -s <this folder> -v
"""

import base64
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "git_guard.py")
REASON = "Lanes never run Git. Ask the chief of staff."


def payload(command, tool="Bash"):
    return {
        "session_id": "abc123",
        "transcript_path": "C:\\Users\\user\\.claude\\projects\\x\\abc123.jsonl",
        "cwd": "C:\\agents-os\\lanes\\sample-lane",
        "permission_mode": "default",
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": {"command": command, "description": "test call"},
        "tool_use_id": "toolu_01ABC",
    }


def run_hook(data):
    if not isinstance(data, bytes):
        data = json.dumps(data).encode("utf-8")
    return subprocess.run([sys.executable, "-I", SCRIPT], input=data,
                          capture_output=True, timeout=30)


def ps_encoded(text):
    return base64.b64encode(text.encode("utf-16-le")).decode("ascii")


# (tool, command) pairs that must be blocked.
BLOCK = [
    ("Bash", "git status"),
    ("Bash", "ls && git status"),
    ("Bash", "ls || git status"),
    ("Bash", "ls; git log"),
    ("Bash", "cat patch.diff | git apply"),
    ("Bash", "sleep 1 & git status"),
    ("Bash", "(git status)"),
    ("Bash", "{ git status; }"),
    ("Bash", "ls\ngit status"),
    ("Bash", "ls\r\ngit status"),
    ("Bash", "echo $(git rev-parse HEAD)"),
    ("Bash", "echo `git rev-parse HEAD`"),
    ("Bash", 'echo "$(git log -1)"'),
    ("Bash", "FOO=bar git push"),
    ("Bash", "env GIT_DIR=x git status"),
    ("Bash", "command git status"),
    ("Bash", "exec git status"),
    ("Bash", "sudo -u root git pull"),
    ("Bash", "xargs -n1 git show < shas.txt"),
    ("Bash", "time git status"),
    ("Bash", "nohup git fetch &"),
    ("Bash", "timeout 10 git fetch"),
    ("Bash", "if git diff --quiet; then echo ok; fi"),
    ("Bash", "! git diff --quiet"),
    ("Bash", "/usr/bin/git status"),
    ("Bash", '"C:/Program Files/Git/bin/git" status'),
    ("Bash", '"C:\\Program Files\\Git\\cmd\\git.exe" status'),
    ("Bash", "C:\\Git\\cmd\\git.exe status"),
    ("Bash", "\\git status"),
    ("Bash", "g''it status"),
    ("Bash", 'bash -c "git status"'),
    ("Bash", "sh -c 'cd /c/x && git log'"),
    ("Bash", "cmd /c git status"),
    ("Bash", 'cmd.exe /c "git status"'),
    ("Bash", 'powershell -Command "git log"'),
    ("Bash", "bash <<'EOF'\ngit status\nEOF"),
    ("Bash", "cat <<EOF\n$(git log -1)\nEOF"),
    ("Bash", "GIT status"),
    ("PowerShell", "git status"),
    ("PowerShell", "Get-ChildItem; git status"),
    ("PowerShell", "& git status"),
    ("PowerShell", '& "C:\\Program Files\\Git\\cmd\\git.exe" status'),
    ("PowerShell", "& 'git.exe' log"),
    ("PowerShell", "GIT status"),
    ("PowerShell", "Git.exe log"),
    ("PowerShell", "git.exe -C C:\\agents-os status"),
    ("PowerShell", "Write-Output (git log -1)"),
    ("PowerShell", '"$(git rev-parse HEAD)"'),
    ("PowerShell", '$h = "$(git rev-parse HEAD)"'),
    ("PowerShell", 'iex "git status"'),
    ("PowerShell", "Invoke-Expression 'git log'"),
    ("PowerShell", "Start-Process git -ArgumentList status"),
    ("PowerShell", 'Start-Process -FilePath "C:\\Program Files\\Git\\cmd\\git.exe" -ArgumentList "log"'),
    ("PowerShell", "powershell -NoProfile -Command git log"),
    ("PowerShell", "pwsh -c 'git status'"),
    ("PowerShell", "Get-Item x | ForEach-Object { git add $_ }"),
    ("PowerShell", "1..3 | % { git status }"),
    ("PowerShell", "$env:GIT_DIR = 'x'; git status"),
    ("PowerShell", "Get-ChildItem `\n; git status"),
    ("PowerShell", "powershell -EncodedCommand " + ps_encoded("git status")),
    ("PowerShell", "if ($true) { git status }"),
    # Round 2, B1: PowerShell assignment puts the command at command position.
    ("PowerShell", "$s = git status --porcelain"),
    ("PowerShell", "$h=git rev-parse HEAD"),
    ("PowerShell", "$log += git log -1"),
    ("PowerShell", "[string]$b = git branch --show-current"),
    ("PowerShell", "$null = git fetch"),
    ("PowerShell", "$p = Start-Process git -ArgumentList status -PassThru"),
    ("Bash", "x=$(git log -1)"),
    ("Bash", "x=`git log -1`"),
    # Round 2, S1: comments end at the line end; an apostrophe in one is not a quote.
    ("Bash", "# Lane's folder\ngit status"),
    ("PowerShell", "# the user's ask\ngit status"),
    ("PowerShell", "<# the user's note #> git status"),
    # Round 2, S3: one-token strings that still run code.
    ("Bash", 'echo "$(git)"'),
    # Round 2, nits.
    ("Bash", "find . -name '*.md' -exec git add {} +"),
    ("Bash", "xargs -0 git add < files.txt"),
    ("Bash", "2>/dev/null git status"),
    ("Bash", "echo $((1<<2))\ngit status"),
    ("PowerShell", "Get-ChildItem; git status"),
    ("PowerShell", "& “git” status"),
    ("PowerShell", "Invoke-Expression -Command 'git log'"),
    # Mac and zsh wrappers that run the next word.
    ("Bash", "xcrun git status"),
    ("Bash", "xcrun --sdk macosx git status"),
    ("Bash", "arch -arm64 git status"),
    ("Bash", "caffeinate -i git status"),
    ("Bash", "caffeinate -t 60 git status"),
    ("Bash", "noglob git add *.md"),
    ("Bash", "nocorrect git status"),
    ("Bash", "gtimeout 5 git status"),
]

# (tool, command) pairs that must pass.
PASS = [
    ("Bash", "ls -la"),
    ("Bash", "echo digit"),
    ("Bash", "cat .gitignore"),
    ("Bash", "ls .git/"),
    ("Bash", "cat 'C:\\agents-os-git\\x'"),
    ("Bash", "cat /c/agents-os-git/notes.txt"),
    ("Bash", "echo git"),
    ("Bash", "grep git file.txt"),
    ("Bash", "gitk --all"),
    ("Bash", "curl -s https://github.com/x/y"),
    ("Bash", "python -I C:/agents-os/scripts/digit.py"),
    ("Bash", "command -v git"),
    ("Bash", "ls # git status"),
    ("Bash", "echo hi > git.log"),
    ("Bash", 'rg -n "gitignore" .'),
    ("Bash", "cat > notes.md <<'EOF'\ngit status is banned here\nEOF"),
    ("Bash", "cat > notes.md <<EOF\ngit status is banned here\nEOF"),
    ("Bash", "ls ${GIT_HOME}/bin"),
    ("PowerShell", "Get-ChildItem C:\\agents-os"),
    ("PowerShell", "Get-Content .\\.gitignore"),
    ("PowerShell", "Write-Output git"),
    ("PowerShell", "Select-String -Path x.txt -Pattern gitignore"),
    ("PowerShell", "Test-Path C:\\agents-os-git\\x"),
    ("PowerShell", "Get-Command git"),
    ("PowerShell", "$digit = 5; Write-Host $digit"),
    ("PowerShell", "Set-Content -Path x.md -Value @'\ngit status\n'@"),
    ("PowerShell", "Get-ChildItem | Where-Object Name -like '*digit*'"),
    # Round 2, B1: assignments of plain values and strings.
    ("PowerShell", "$x = 5"),
    ("PowerShell", "$tool = 'git'"),
    ("PowerShell", "$t='git'"),
    ("PowerShell", '$p = "C:\\Program Files\\Git\\cmd\\git.exe"'),
    ("PowerShell", "$n = Get-Date"),
    # Round 2, S1: comments and # inside words.
    ("Bash", "ls # check; git later"),
    ("Bash", "ls #x"),
    ("Bash", "echo $# ${#x}"),
    ("PowerShell", "Write-Host a#b; # git status later"),
    # Round 2, S3: one-token quoted strings are data.
    ("PowerShell", 'Test-Path "$env:ProgramFiles\\Git\\cmd\\git.exe"'),
    ("PowerShell", 'Get-ChildItem "$env:LOCALAPPDATA\\Programs\\Git"'),
    ("PowerShell", '(Get-Item "$env:ProgramFiles\\Git\\cmd\\git.exe").VersionInfo.FileVersion'),
    ("PowerShell", "Test-Path 'C:\\Git'"),
    ("PowerShell", "'{\"tool\":\"git\"}' | Set-Content x.json"),
    ("Bash", 'echo "git"'),
    ("Bash", 'ls "C:/tools/git"'),
    ("Bash", "python -c \"print('git')\""),
    ("Bash", "find . -name '*.md' -exec grep -l git {} +"),
    # Mac and zsh wrappers running something else.
    ("Bash", "xcrun --find clang"),
    ("Bash", "caffeinate -t 60 make"),
    ("Bash", "arch"),
    ("Bash", "noglob ls *.gitignore"),
]


class GitGuardCases(unittest.TestCase):
    pass


def _make(tool, command, blocked):
    def test(self):
        p = run_hook(payload(command, tool))
        if blocked:
            self.assertEqual(p.returncode, 2, "should block: %r" % command)
            self.assertEqual(p.stderr.decode("utf-8").strip(), REASON)
        else:
            self.assertEqual(p.returncode, 0,
                             "should pass: %r (stderr %r)" % (command, p.stderr))
            self.assertEqual(p.stderr, b"")
        self.assertEqual(p.stdout, b"")
    return test


for _k, (_tool, _cmd) in enumerate(BLOCK, 1):
    setattr(GitGuardCases, "test_block_%02d_%s" % (_k, _tool.lower()),
            _make(_tool, _cmd, True))
for _k, (_tool, _cmd) in enumerate(PASS, 1):
    setattr(GitGuardCases, "test_pass_%02d_%s" % (_k, _tool.lower()),
            _make(_tool, _cmd, False))


class GitGuardInput(unittest.TestCase):
    def test_not_json_allows(self):
        p = run_hook(b"this is not json")
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_empty_stdin_allows(self):
        p = run_hook(b"")
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_no_tool_input_allows(self):
        data = payload("git status")
        del data["tool_input"]
        p = run_hook(data)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_command_not_string_allows(self):
        data = payload("git status")
        data["tool_input"]["command"] = ["git", "status"]
        p = run_hook(data)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_bom_input_still_blocks(self):
        data = b"\xef\xbb\xbf" + json.dumps(payload("ls && git status")).encode("utf-8")
        p = run_hook(data)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stderr.decode("utf-8").strip(), REASON)

    def test_monitor_style_call_blocks(self):
        # A Bash matcher also fires on Monitor commands, delivered as Bash.
        p = run_hook(payload("tail -f log.txt | grep x; git status", "Bash"))
        self.assertEqual(p.returncode, 2)

    def test_known_false_positive_quoted_text(self):
        # A quoted string of two or more words is scanned as a command, so
        # this harmless call is blocked. One-word strings ("git") are not.
        # Accepted and documented in the README.
        p = run_hook(payload('grep "git status" notes.txt'))
        self.assertEqual(p.returncode, 2)
        p = run_hook(payload("Select-String -Pattern 'git push' x.txt", "PowerShell"))
        self.assertEqual(p.returncode, 2)

    def test_known_gap_python_list_args(self):
        # A script running git with a list of one-word strings is not seen.
        # Documented in the README's known limits.
        p = run_hook(payload("python -c \"import subprocess; subprocess.run(['git','status'])\""))
        self.assertEqual(p.returncode, 0)


class SharedTokenizer(unittest.TestCase):
    def test_tokenizer_copies_identical(self):
        def section(name):
            with open(os.path.join(os.path.dirname(HERE), name), encoding="utf-8") as f:
                src = f.read()
            a = src.index("# ---- BEGIN SHARED TOKENIZER")
            b = src.index("# ---- END SHARED TOKENIZER ----")
            return src[a:b]
        self.assertEqual(section("git_guard.py"), section("cd_guard.py"))


if __name__ == "__main__":
    unittest.main()
