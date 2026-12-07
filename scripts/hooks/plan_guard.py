"""plan_guard.py: Claude Code PreToolUse hook for lane sessions.

Blocks a subagent call (the Agent tool) while the lane is running a brief
with no plan file. Wire it with the matcher "Agent". Python 3, standard
library only, one file.

Usage: python -I plan_guard.py <lane-folder>
If the argument is missing, the CLAUDE_PROJECT_DIR env var is used. If that is
missing too, everything is allowed.

Rule: read <lane-folder>/status.json. If state is "running" and brief is set,
block unless plan is set and names a file that exists. A relative plan path
may be relative to the lane folder or to the repo root (the folder above
"lanes"); an absolute path is used as is.

This hook must never block because of its own failure: a missing, unreadable
or invalid status.json allows the call, and so does any unexpected error.

Hook contract (https://code.claude.com/docs/en/hooks):
- block: reason on stderr, exit 2. Claude sees stderr as the denial reason.
- allow: exit 0, print nothing.
"""

import json
import os
import re
import sys

REASON = ("Write the plan first (templates/plan.md, or your standing plan), "
          "and set plan in status.json.")

SUBAGENT_TOOLS = {"agent", "task"}


def lane_folder():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if not arg.strip():
        arg = os.environ.get("CLAUDE_PROJECT_DIR", "")
    return arg.strip() or None


def read_status(folder):
    try:
        with open(os.path.join(folder, "status.json"), "rb") as f:
            data = json.loads(f.read().decode("utf-8-sig"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def text(value):
    return value.strip() if isinstance(value, str) else ""


def repo_root(folder):
    """The folder above lanes\\ in the lane folder's path, or None."""
    parts = re.split(r"[\\/]+", os.path.normpath(folder))
    for k in range(len(parts) - 1, 0, -1):
        if parts[k].lower() == "lanes":
            return os.sep.join(parts[:k]) + os.sep
    return None


def plan_exists(folder, plan):
    """True if plan names a file: absolute, or relative to the lane folder,
    the repo root (above lanes\\) or CLAUDE_PROJECT_DIR."""
    m = re.match(r"^/(?:cygdrive/|mnt/)?([A-Za-z])(/.*)?$", plan)
    if m:  # Git Bash form /c/x
        plan = m.group(1) + ":" + (m.group(2) or "/")
    if os.path.isabs(plan):
        return os.path.isfile(plan)
    bases = [folder, repo_root(folder), os.environ.get("CLAUDE_PROJECT_DIR", "").strip()]
    return any(b and os.path.isfile(os.path.join(b, plan)) for b in bases)


def main():
    raw = sys.stdin.buffer.read()
    try:
        obj = json.loads(raw.decode("utf-8-sig"))
    except ValueError:
        return 0
    if not isinstance(obj, dict):
        return 0
    tool = obj.get("tool_name")
    if isinstance(tool, str) and tool.lower() not in SUBAGENT_TOOLS:
        return 0  # wired to a wider matcher by mistake: stay out of the way
    folder = lane_folder()
    if folder is None:
        return 0
    status = read_status(folder)
    if status is None:
        return 0
    if text(status.get("state")).lower() != "running" or not text(status.get("brief")):
        return 0
    plan = text(status.get("plan"))
    if plan and plan_exists(folder, plan):
        return 0
    sys.stderr.write(REASON + "\n")
    return 2


if __name__ == "__main__":
    try:
        code = main()
    except Exception:  # never block on our own failure
        code = 0
    sys.exit(code)
