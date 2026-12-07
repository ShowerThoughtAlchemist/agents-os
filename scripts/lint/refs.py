"""List path references in loaded and shared files that do not exist (read-only).

Usage: python -I refs.py
A reference is a backticked token, an absolute agents-os path, or a bare token that looks like a
relative path. Each is resolved against the repo root, the file's own folder, and, for a lane's
file, the lane folder and its work/* folders. Placeholders (<...>, YYYY, DATE, *) are skipped.
"""
import glob
import json
import os
import re

ROOT = os.environ.get("AGENTS_OS_ROOT") or (r"C:\agents-os" if os.name == "nt" else os.path.expanduser("~/agents-os"))


def read(p):
    with open(p, encoding="utf-8-sig") as fh:
        return fh.read()


lanes = json.loads(read(os.path.join(ROOT, "board", "lanes.json")))["lanes"]
cf = next(l for l in lanes if l.get("id") == "cos")["folder"]

files = ["CLAUDE.md", f"{cf}/role.md", f"{cf}/lessons.md", f"{cf}/decisions.md", "agents-os-setup.md"]
for pat in ["shared/*", "templates/*", "lanes/*/*.md", ".claude/skills/*/SKILL.md", ".claude/agents/*.md",
            "lanes/*/.claude/skills/*/SKILL.md", "lanes/*/.claude/agents/*.md", "briefs/standing/*.md"]:
    files += glob.glob(pat, root_dir=ROOT)

TOK = re.compile(
    r"`([^`\n]+)`"
    r"|(" + re.escape(ROOT) + r"[\\/][^\s`'\")]+)"
    r"|(?<![\w/.:\\-])((?:[\w.-]+[/\\])+[\w.-]*\.(?:md|json|py|html|txt|csv))(?![\w/])"
)
PLACEHOLDER = re.compile(r"[<>{}*]|YYYY|DATE|\.\.\.|^https?:|^//|^~")
ABS = re.compile(r"^[A-Za-z]:[\\/]")


def lane_of(rel):
    p = rel.replace("\\", "/").split("/")
    return os.path.join(ROOT, "lanes", p[1]) if p[0] == "lanes" and len(p) > 1 else None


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
            if PLACEHOLDER.search(t):
                continue
            if re.match(r"^[A-Za-z]+\(", t) or t.startswith(("mcp__", "git ", "python", "claude ")):
                continue
            t2 = t.split()[0]
            if " " in t and not ABS.match(t):
                # a command or phrase in backticks: keep it only if its first word looks like a path
                if not ("/" in t2 or "\\" in t2):
                    continue
            if ABS.match(t2):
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
            if not any(os.path.exists(c) for c in cands):
                out.append(f"{rel}:{i}\t{t2}")

for o in out:
    print(o)
print(f"\n{len(out)} unresolved")
