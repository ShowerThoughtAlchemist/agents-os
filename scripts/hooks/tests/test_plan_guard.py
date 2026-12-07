"""Tests for plan_guard.py. Standard library only.

Each test builds a lane folder in a temp dir, writes status.json, runs the
hook as a subprocess with sample PreToolUse JSON for the Agent tool, and
checks the exit code and the stderr reason.

Run: python -m unittest discover -s <this folder> -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "plan_guard.py")
REASON = ("Write the plan first (templates/plan.md, or your standing plan), "
          "and set plan in status.json.")


def payload(lane, tool="Agent"):
    return {
        "session_id": "abc123",
        "transcript_path": "C:\\Users\\user\\.claude\\projects\\x\\abc123.jsonl",
        "cwd": lane,
        "permission_mode": "default",
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": {
            "prompt": "Do the work in the brief.",
            "description": "worker",
            "subagent_type": "general-purpose",
            "model": "opus",
        },
        "tool_use_id": "toolu_01ABC",
    }


def status(brief="", plan="", state="idle"):
    return {
        "lane": "sample-lane",
        "name": "Sample - Lane",
        "brief": brief,
        "plan": plan,
        "step": "",
        "state": state,
        "time": "2026-12-01T12:00:00.0000000+00:00",
        "report": "",
        "script": "",
    }


BRIEF = "briefs/2026-12-01-example.md"


class PlanGuard(unittest.TestCase):
    def setUp(self):
        self.lane = tempfile.mkdtemp(prefix="plan-guard-")
        os.makedirs(os.path.join(self.lane, "work"))

    def tearDown(self):
        shutil.rmtree(self.lane, ignore_errors=True)

    def write_status(self, obj=None, raw=None):
        data = raw if raw is not None else json.dumps(obj, indent=2).encode("utf-8")
        with open(os.path.join(self.lane, "status.json"), "wb") as f:
            f.write(data)

    def write_plan(self, rel="work/plan.md"):
        path = os.path.join(self.lane, rel)
        with open(path, "w", encoding="utf-8") as f:
            f.write("# Plan\n")
        return path

    def run_hook(self, data=None, arg="lane", env_dir=None):
        if data is None:
            data = payload(self.lane)
        if not isinstance(data, bytes):
            data = json.dumps(data).encode("utf-8")
        env = dict(os.environ)
        env.pop("CLAUDE_PROJECT_DIR", None)
        if env_dir is not None:
            env["CLAUDE_PROJECT_DIR"] = env_dir
        args = [sys.executable, "-I", SCRIPT]
        if arg == "lane":
            args.append(self.lane)
        elif arg is not None:
            args.append(arg)
        return subprocess.run(args, input=data, capture_output=True,
                              timeout=30, env=env)

    def assertAllowed(self, p):
        self.assertEqual((p.returncode, p.stderr, p.stdout), (0, b"", b""))

    def assertBlocked(self, p):
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stderr.decode("utf-8").strip(), REASON)
        self.assertEqual(p.stdout, b"")

    # --- allowed ---

    def test_missing_status_allows(self):
        self.assertAllowed(self.run_hook())

    def test_bad_json_allows(self):
        self.write_status(raw=b'{"state": "running", "brief": ')
        self.assertAllowed(self.run_hook())

    def test_status_not_object_allows(self):
        self.write_status(raw=b'["running"]')
        self.assertAllowed(self.run_hook())

    def test_idle_allows(self):
        self.write_status(status(state="idle"))
        self.assertAllowed(self.run_hook())

    def test_done_with_brief_and_no_plan_allows(self):
        self.write_status(status(brief=BRIEF, state="done"))
        self.assertAllowed(self.run_hook())

    def test_running_without_brief_allows(self):
        self.write_status(status(brief="", state="running"))
        self.assertAllowed(self.run_hook())

    def test_running_with_plan_present_allows(self):
        self.write_plan()
        self.write_status(status(brief=BRIEF, plan="work/plan.md", state="running"))
        self.assertAllowed(self.run_hook())

    @unittest.skipUnless(os.name == "nt", "Windows backslash paths")
    def test_running_with_backslash_relative_plan_allows(self):
        self.write_plan()
        self.write_status(status(brief=BRIEF, plan="work\\plan.md", state="running"))
        self.assertAllowed(self.run_hook())

    def test_absolute_plan_path_allows(self):
        path = self.write_plan()
        self.write_status(status(brief=BRIEF, plan=path, state="running"))
        self.assertAllowed(self.run_hook())

    def test_bom_and_crlf_status_with_plan_allows(self):
        self.write_plan()
        text = json.dumps(status(brief=BRIEF, plan="work/plan.md", state="running"),
                          indent=2).replace("\n", "\r\n")
        self.write_status(raw=b"\xef\xbb\xbf" + text.encode("utf-8"))
        self.assertAllowed(self.run_hook())

    def test_no_lane_folder_allows(self):
        self.write_status(status(brief=BRIEF, state="running"))
        self.assertAllowed(self.run_hook(arg=None))

    def test_other_tool_allows(self):
        self.write_status(status(brief=BRIEF, state="running"))
        self.assertAllowed(self.run_hook(payload(self.lane, tool="Bash")))

    def test_stdin_not_json_allows(self):
        self.write_status(status(brief=BRIEF, state="running"))
        self.assertAllowed(self.run_hook(b"not json"))

    # --- blocked ---

    def test_running_with_empty_plan_blocks(self):
        self.write_status(status(brief=BRIEF, plan="", state="running"))
        self.assertBlocked(self.run_hook())

    def test_running_with_plan_missing_blocks(self):
        self.write_status(status(brief=BRIEF, plan="work/plan.md", state="running"))
        self.assertBlocked(self.run_hook())

    def test_running_with_plan_key_absent_blocks(self):
        obj = status(brief=BRIEF, state="running")
        del obj["plan"]
        self.write_status(obj)
        self.assertBlocked(self.run_hook())

    def test_plan_is_a_folder_blocks(self):
        self.write_status(status(brief=BRIEF, plan="work", state="running"))
        self.assertBlocked(self.run_hook())

    def test_bom_and_crlf_status_without_plan_blocks(self):
        text = json.dumps(status(brief=BRIEF, plan="", state="running"),
                          indent=2).replace("\n", "\r\n")
        self.write_status(raw=b"\xef\xbb\xbf" + text.encode("utf-8"))
        self.assertBlocked(self.run_hook())

    def test_task_tool_name_blocks_too(self):
        self.write_status(status(brief=BRIEF, state="running"))
        self.assertBlocked(self.run_hook(payload(self.lane, tool="Task")))

    def test_env_fallback_blocks(self):
        self.write_status(status(brief=BRIEF, state="running"))
        self.assertBlocked(self.run_hook(arg=None, env_dir=self.lane))


class PlanGuardRepoRelative(PlanGuard):
    """Round 2, S2: plan may be relative to the repo root (above lanes\\)."""

    def setUp(self):
        self.repo = tempfile.mkdtemp(prefix="plan-guard-repo-")
        self.lane = os.path.join(self.repo, "lanes", "sample-lane")
        os.makedirs(os.path.join(self.lane, "work"))

    def tearDown(self):
        shutil.rmtree(self.repo, ignore_errors=True)

    def test_repo_relative_plan_allows(self):
        self.write_plan()
        self.write_status(status(brief=BRIEF, plan="lanes/sample-lane/work/plan.md",
                                 state="running"))
        self.assertAllowed(self.run_hook())

    @unittest.skipUnless(os.name == "nt", "Windows backslash paths")
    def test_repo_relative_backslash_plan_allows(self):
        self.write_plan()
        self.write_status(status(brief=BRIEF, plan="lanes\\sample-lane\\work\\plan.md",
                                 state="running"))
        self.assertAllowed(self.run_hook())

    def test_repo_relative_plan_missing_blocks(self):
        self.write_status(status(brief=BRIEF, plan="lanes/sample-lane/work/plan.md",
                                 state="running"))
        self.assertBlocked(self.run_hook())

    def test_lane_folder_with_trailing_slash(self):
        self.write_plan()
        self.write_status(status(brief=BRIEF, plan="lanes/sample-lane/work/plan.md",
                                 state="running"))
        self.assertAllowed(self.run_hook(arg=self.lane + "\\"))

    def test_project_dir_relative_plan_allows(self):
        # A lane folder outside any lanes\ folder; the plan is found from
        # CLAUDE_PROJECT_DIR instead.
        other = tempfile.mkdtemp(prefix="plan-guard-proj-")
        try:
            os.makedirs(os.path.join(other, "plans"))
            with open(os.path.join(other, "plans", "p.md"), "w") as f:
                f.write("# Plan\n")
            lone = tempfile.mkdtemp(prefix="plan-guard-lone-")
            try:
                with open(os.path.join(lone, "status.json"), "w") as f:
                    json.dump(status(brief=BRIEF, plan="plans/p.md", state="running"), f)
                self.assertAllowed(self.run_hook(payload(lone), arg=lone, env_dir=other))
                self.assertBlocked(self.run_hook(payload(lone), arg=lone))
            finally:
                shutil.rmtree(lone, ignore_errors=True)
        finally:
            shutil.rmtree(other, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
