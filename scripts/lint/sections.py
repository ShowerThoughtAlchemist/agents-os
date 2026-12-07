"""Characters per section (# or ## heading) and per line range, for sizing proposed cuts (read-only).

Usage: python -I sections.py <file> [start-end ...]   (line ranges are 1-based, inclusive)
"""
import re
import sys

path = sys.argv[1]
with open(path, encoding="utf-8-sig") as fh:
    lines = fh.read().split("\n")

if len(sys.argv) == 2:
    starts = [i for i, l in enumerate(lines) if re.match(r"^##? ", l)] + [len(lines)]
    for a, b in zip(starts, starts[1:]):
        chunk = "\n".join(lines[a:b]) + "\n"
        print(f"{a + 1:>4}-{b:<4} {len(chunk):>6} {lines[a][:70]}")
else:
    for r in sys.argv[2:]:
        a, b = (int(x) for x in r.split("-")) if "-" in r else (int(r), int(r))
        chunk = "\n".join(lines[a - 1:b]) + "\n"
        print(f"{r:>9} {len(chunk):>6}")
