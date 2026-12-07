"""Check every file:line quote in an improver report against the files (read-only).

Usage: python -I quotes.py <report.md> [lane-folder]
A bare file name (SKILL.md:20, lessons.md:7) is looked for at the repo root first, then, if a lane
folder is given (lanes/<name>-<role>), in that folder, its .claude/skills/*/, .claude/agents/ and
work/*/ folders.

Finds each <file:line> says "<quote>" (also file:line-line, with or without backticks) and each
Edit: "<old>" to "<new>" (the old text is looked for in the first file the finding names).
A quote passes when it appears, whitespace collapsed, on the named line or lines. NEAR: it is
within 3 lines of them. FAIL: not there. UNCHECKED: a finding (- P1. ...) with no quote in that form,
to check by hand. Exit code 1 if anything fails or is unchecked. Paths may start with ~. The repo
root is found from this file's own place (scripts/lint/).
"""
import glob
import os
import re
import sys

# The repo root is two folders above this file (scripts/lint/). AGENTS_OS_ROOT overrides it.
ROOT = os.environ.get("AGENTS_OS_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.basename(ROOT.rstrip("\\/"))
LANE = sys.argv[2] if len(sys.argv) > 2 else ""
REF = re.compile(r"`?((?:[A-Za-z]:[\\/]|~)?[\w./\\-]*?[\w.-]+\.(?:md|json|py|txt|csv|html|ya?ml)):(\d+)(?:-(\d+))?`?"
                 r"\s+says\s+\"(.+?)\"(?=[\s.,;:)]|$)")
EDIT = re.compile(r"Edit:\s+\"(.+?)\"\s+to\s+\"")
FINDING = re.compile(r"^\s*-\s+P\d+\.", re.M)


def norm(s):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


def path_of(p):
    p = p.strip()
    if p.startswith("~"):
        p = os.path.expanduser(p)
    p = p.replace("\\", "/")
    if re.match(r"^[A-Za-z]:/", p):
        return p
    for prefix in (f"c/{BASE}/", f"/c/{BASE}/"):
        if p.startswith(prefix):
            p = p[len(prefix):]
    first = os.path.join(ROOT, p)
    if os.path.isfile(first) or not LANE:
        return first
    lane = os.path.join(ROOT, LANE)
    dirs = [lane] + glob.glob(os.path.join(lane, ".claude", "skills", "*"))
    dirs += [os.path.join(lane, ".claude", "agents")] + glob.glob(os.path.join(lane, "work", "*"))
    for d in dirs:
        if os.path.isfile(os.path.join(d, p)):
            return os.path.join(d, p)
    return first


cache = {}


def lines_of(p):
    if p not in cache:
        try:
            with open(p, encoding="utf-8-sig") as fh:
                cache[p] = fh.read().split("\n")
        except Exception:
            cache[p] = None
    return cache[p]


def main():
    if len(sys.argv) < 2:
        print("Usage: python -I quotes.py <report.md> [lane-folder]")
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8-sig") as fh:
        text = fh.read()
    # curly quotes around a quote would hide it from REF: read them as straight ones
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    # split into findings, so an Edit's old text is checked against that finding's file
    starts = [m.start() for m in FINDING.finditer(text)] or [0]
    blocks = [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]
    if starts[0] > 0:
        blocks.insert(0, text[:starts[0]])
    n = fails = unchecked = 0
    for block in blocks:
        first_file = None
        if FINDING.match(block) and not REF.search(block):
            # a finding with no quote this script can read must be checked by hand
            print(f"UNCHECKED {norm(block)[:80]}")
            unchecked += 1
        for m in REF.finditer(block):
            rel, a, b, quote = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
            p = path_of(rel)
            first_file = first_file or p
            n += 1
            ls = lines_of(p)
            q = norm(quote.rstrip(".").replace("...", "\u2026"))
            parts = [norm(x) for x in q.split("\u2026") if norm(x)]
            if ls is None:
                print(f"FAIL {rel}:{a} file not found")
                fails += 1
                continue

            def found(lo, hi):
                seg = norm(" ".join(ls[max(lo - 1, 0):hi]))
                return all(x in seg for x in parts)

            if found(a, b):
                print(f"PASS {rel}:{a}{'-' + str(b) if b != a else ''}")
            elif found(a - 3, b + 3):
                print(f"NEAR {rel}:{a} quote is within 3 lines, not on the named line")
            else:
                print(f"FAIL {rel}:{a} \"{quote[:80]}\"")
                fails += 1
        for m in EDIT.finditer(block):
            old = m.group(1)
            if old.strip() in ("", "(new)", "none", "(none)") or first_file is None:
                continue
            n += 1
            ls = lines_of(first_file)
            seg = norm(" ".join(ls or []))
            parts = [norm(x) for x in norm(old).replace("...", "\u2026").split("\u2026") if norm(x)]
            try:
                where = os.path.relpath(first_file, ROOT)
            except ValueError:  # another drive on Windows
                where = first_file
            if ls is not None and all(x in seg for x in parts):
                print(f"PASS edit old text in {where}")
            else:
                print(f"FAIL edit old text not in {where}: \"{old[:80]}\"")
                fails += 1
    print(f"{n} checked, {fails} failed, {unchecked} unchecked")
    sys.exit(1 if fails or unchecked else 0)


if __name__ == "__main__":
    main()
