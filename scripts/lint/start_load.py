"""Count characters each session loads at start: the chief of staff and each open lane (read-only).

Usage: python -I start_load.py
The chief of staff is the row with "id": "cos" in board/lanes.json. Its start hook loads role.md,
lessons.md, decisions.md and mistakes-log.md from its folder. A lane loads its CLAUDE.md and the
files it imports with @. Every session also loads the root CLAUDE.md and the descriptions of the
skills and agents it can see.
"""
import json
import os
import re

# The repo root is two folders above this file (scripts/lint/). AGENTS_OS_ROOT overrides it.
ROOT = os.environ.get("AGENTS_OS_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOOK_ECHO = "# Chief of staff: role and files, loaded by the start hook\n"


def read(p):
    with open(p, encoding="utf-8-sig") as fh:
        return fh.read()


def desc(p):
    m = re.match(r"---\r?\n(.*?)\r?\n---", read(p), re.S)
    if not m:
        return ""
    out, grab = [], False
    for line in m.group(1).splitlines():
        if grab:
            if line.startswith((" ", "\t")):
                out.append(line.strip())
                continue
            break
        if line.startswith("description:"):
            v = line[len("description:"):].strip()
            if v in (">-", ">", "|", "|-"):
                grab = True
            else:
                out.append(v)
                break
    return " ".join(out)


def described(folder, kind):
    d = os.path.join(folder, ".claude", kind)
    rows = []
    if not os.path.isdir(d):
        return rows
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name, "SKILL.md") if kind == "skills" else os.path.join(d, name)
        if p.endswith(".md") and os.path.isfile(p):
            rows.append((os.path.relpath(p, ROOT) + " (description)", len(desc(p))))
    return rows


def f(rel):
    p = os.path.join(ROOT, *rel.split("/"))
    if not os.path.isfile(p):
        return (rel + " (missing)", 0)
    return (rel, len(read(p)))


lanes = json.loads(read(os.path.join(ROOT, "board", "lanes.json")))["lanes"]
cos = next(l for l in lanes if l.get("id") == "cos")
cf = cos["folder"]

sessions = {}
rows = [f("CLAUDE.md"), ("start hook echo line", len(HOOK_ECHO))]
rows += [f(f"{cf}/{n}") for n in ("role.md", "lessons.md", "decisions.md", "mistakes-log.md")]
rows += described(ROOT, "skills") + described(ROOT, "agents")
sessions[cos.get("name") or "chief of staff"] = rows

for lane in lanes:
    folder = lane.get("folder", "")
    lf = os.path.join(ROOT, *folder.split("/"))
    if not folder.startswith("lanes/") or not os.path.isdir(lf):
        continue
    rows = [f("CLAUDE.md"), f(f"{folder}/CLAUDE.md")]
    claude = os.path.join(lf, "CLAUDE.md")
    if os.path.isfile(claude):
        for imp in re.findall(r"^@(\S+)", read(claude), re.M):
            rows.append(f(f"{folder}/{imp}"))
    rows += described(ROOT, "skills") + described(ROOT, "agents")
    rows += described(lf, "skills") + described(lf, "agents")
    sessions[lane.get("name") or folder] = rows

for name, rows in sessions.items():
    rows.sort(key=lambda r: -r[1])
    tot = sum(r[1] for r in rows)
    print(f"\n## {name}: {tot} chars, ~{tot // 4} tokens")
    print("| File | Chars | ~Tokens |\n|---|---:|---:|")
    for r, c in rows:
        print(f"| {r} | {c} | {c // 4} |")
    print(f"| **Total** | **{tot}** | **{tot // 4}** |")
