"""List path references in loaded and shared files that do not exist (read-only).

Usage: python -I refs.py
A reference is a backticked token, an absolute agents-os path, or a bare token that looks like a
relative path. Each is resolved against the repo root, the file's own folder, and, for a lane's
file, the lane folder and its work/* folders. A shared file's reference also passes if any session
folder has it. Placeholders (<...>, YYYY, DATE, *), slash commands (/clear) and the other platform's
example paths are skipped. The repo root is found from this file's own place (scripts/lint/).
"""
import glob
import json
import os
import re

# The repo root is two folders above this file (scripts/lint/). AGENTS_OS_ROOT overrides it.
ROOT = os.environ.get("AGENTS_OS_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    with open(p, encoding="utf-8-sig") as fh:
        return fh.read()


lanes = json.loads(read(os.path.join(ROOT, "board", "lanes.json")))["lanes"]
cf = next(l for l in lanes if l.get("id") == "cos")["folder"]

files = ["CLAUDE.md", f"{cf}/role.md", f"{cf}/lessons.md", f"{cf}/decisions.md", "agents-os-setup.md"]
for pat in ["shared/*", "templates/*", "lanes/*/*.md", ".claude/skills/*/SKILL.md", ".claude/agents/*.md",
            "lanes/*/.claude/skills/*/SKILL.md", "lanes/*/.claude/agents/*.md", "briefs/standing/*.md"]:
    # glob's root_dir needs Python 3.10; Apple's Command Line Tools ship 3.9
    files += [os.path.relpath(p, ROOT).replace("\\", "/") for p in glob.glob(os.path.join(ROOT, *pat.split("/")))]

TOK = re.compile(
    r"`([^`\n]+)`"
    r"|(" + re.escape(ROOT) + r"[\\/][^\s`'\")]+)"
    r"|(?<![\w/.:\\-])((?:[\w.-]+[/\\])+[\w.-]*\.(?:md|json|py|html|txt|csv))(?![\w/])"
)
PLACEHOLDER = re.compile(r"[<>{}*]|YYYY|DATE|\.\.\.|^https?:|^//|^~|^/Users/sam\b")
SLASH_COMMAND = re.compile(r"^/[a-z][a-z-]*$")  # /clear, /status: typed in the app, not a path
ABS = re.compile(r"^[A-Za-z]:[\\/]")


def lane_of(rel):
    p = rel.replace("\\", "/").split("/")
    return os.path.join(ROOT, "lanes", p[1]) if p[0] == "lanes" and len(p) > 1 else None


# A shared file may name a folder every session has ("your `reports/`"): accept it if any session has it.
session_dirs = [os.path.join(ROOT, cf)] + glob.glob(os.path.join(ROOT, "lanes", "*"))


out = []
for rel in sorted(set(files)):
    full = os.path.join(ROOT, rel)
    try:
        lines = read(full).splitlines()
    except Exception:
        continue
    for i, line in enumerate(lines, 1):
        for m in TOK.finditer(line):
            t = (m.group(1) or m.group(2) or m.group(3) or "").strip().rstrip(".,;:)")
            if not t or not ("/" in t or "\\" in t):
                continue
            if PLACEHOLDER.search(t) or SLASH_COMMAND.match(t.split()[0]):
                continue
            if re.match(r"^[A-Za-z]+\(", t) or t.startswith(("mcp__", "git ", "python", "claude ")):
                continue
            t2 = t.split()[0]
            if " " in t and not ABS.match(t):
                # a command or phrase in backticks: keep it only if its first word looks like a path
                if not ("/" in t2 or "\\" in t2):
                    continue
            if ABS.match(t2):
                if os.name != "nt":
                    continue  # a Windows example path in a file read on a Mac
                cands = [t2]
            else:
                p = t2.replace("\\", "/")
                while p.startswith("./"):
                    p = p[2:]
                cands = [os.path.join(ROOT, p), os.path.join(os.path.dirname(full), p)]
                lo = lane_of(rel)
                if lo:
                    cands += [os.path.join(lo, p)]
                    cands += [os.path.join(w, p) for w in glob.glob(os.path.join(lo, "work", "*"))]
                else:
                    cands += [os.path.join(d, p) for d in session_dirs]
            if not any(os.path.exists(c) for c in cands):
                out.append(f"{rel}:{i}\t{t2}")

for o in out:
    print(o)
print(f"\n{len(out)} unresolved")
