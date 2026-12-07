"""Tests for cd_guard.py. Standard library only.

Each test runs the hook as a subprocess with sample PreToolUse JSON on stdin
and the start folder as its argument, and checks the exit code and the
stderr reason.

Run: python -m unittest discover -s <this folder> -v
"""

import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "cd_guard.py")
REASON = "Don't cd into a subfolder; use absolute paths."
ROOT = "C:\\agents-os"
LANE = "C:\\agents-os\\lanes\\sample-lane"


def payload(command, tool="Bash", cwd=ROOT):
    return {
        "session_id": "abc123",
        "transcript_path": "C:\\Users\\user\\.claude\\projects\\x\\abc123.jsonl",
        "cwd": cwd,
        "permission_mode": "default",
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": {"command": command, "description": "test call"},
        "tool_use_id": "toolu_01ABC",
    }


def run_hook(data, start=ROOT, env_dir=None, home=None):
    """Run the hook. start=None passes no argument. env_dir sets CLAUDE_PROJECT_DIR.
    home sets HOME (and USERPROFILE, which Windows reads) for ~ and $HOME."""
    if not isinstance(data, bytes):
        data = json.dumps(data).encode("utf-8")
    env = dict(os.environ)
    env.pop("CLAUDE_PROJECT_DIR", None)
    if env_dir is not None:
        env["CLAUDE_PROJECT_DIR"] = env_dir
    if home is not None:
        env["HOME"] = env["USERPROFILE"] = home
    args = [sys.executable, "-I", SCRIPT] + ([start] if start is not None else [])
    return subprocess.run(args, input=data, capture_output=True, timeout=30, env=env)


# (tool, command) pairs that must be blocked, start folder C:\agents-os.
BLOCK = [
    ("Bash", "cd lanes"),
    ("Bash", "cd .."),
    ("Bash", "cd ."),
    ("Bash", "cd"),
    ("Bash", "cd -"),
    ("Bash", "cd ~"),
    ("Bash", "ls && cd lanes/sample-lane"),
    ("Bash", "ls; cd /c/agents-os/lanes"),
    ("Bash", "(cd sub && make)"),
    ("Bash", "pushd sub"),
    ("Bash", "popd"),
    ("Bash", "builtin cd /tmp"),
    ("Bash", 'eval "cd /tmp"'),
    ("Bash", 'cd "$CLAUDE_PROJECT_DIR"'),
    ("Bash", "cd C:\\agents-os"),  # bash strips the backslash: C:agents-os
    ("Bash", "cd C:/agents-os C:/x"),
    ("Bash", "cd /c/agents-os/lanes/../.."),
    ("Bash", "CD lanes"),
    ("PowerShell", "cd lanes"),
    ("PowerShell", "chdir C:\\agents-os\\lanes"),
    ("PowerShell", "Set-Location C:\\agents-os\\lanes"),
    ("PowerShell", "SET-LOCATION -Path C:\\Windows"),
    ("PowerShell", "Set-Location -LiteralPath:C:\\x"),
    ("PowerShell", "sl .."),
    ("PowerShell", "Push-Location C:\\x"),
    ("PowerShell", "Pop-Location"),
    ("PowerShell", "cd.."),
    ("PowerShell", "cd\\"),
    ("PowerShell", "Get-ChildItem; Set-Location C:\\agents-os\\briefs"),
    ("PowerShell", "Get-ChildItem -Directory | ForEach-Object { Set-Location $_ }"),
    ("PowerShell", "iex 'cd C:\\x'"),
    ("PowerShell", "Microsoft.PowerShell.Management\\Set-Location C:\\x"),
    ("PowerShell", "Set-Location"),
    ("PowerShell", "cd C:agents-os"),
    # Round 2, B1: PowerShell assignment.
    ("PowerShell", "$null = Set-Location C:\\x"),
    ("PowerShell", "$null = Push-Location C:\\x"),
    ("PowerShell", "$x = cd sub"),
    ("PowerShell", "$r=Set-Location lanes"),
    # Round 2, S1: an apostrophe in a comment must not hide the next line.
    ("Bash", "# Lane's folder\ncd lanes"),
    ("PowerShell", "# the user's ask\nSet-Location C:\\agents-os\\lanes"),
    ("PowerShell", "<# the user's note #> cd lanes"),
    # Round 2, nits.
    ("PowerShell", "Invoke-Expression -Command 'cd C:\\x'"),
    ("Bash", "echo $((1<<2))\ncd sub"),
    ("PowerShell", "ls;\u00a0cd lanes"),
    ("Bash", "2>/dev/null cd sub"),
]

# (tool, command) pairs that must pass, start folder C:\agents-os.
PASS = [
    ("Bash", "cd /c/agents-os"),
    ("Bash", "cd /c/agents-os/"),
    ("Bash", "cd C:/agents-os"),
    ("Bash", "cd C:/agents-os/"),
    ("Bash", 'cd "C:\\agents-os"'),
    ("Bash", "cd 'c:\\AGENTS-OS\\'"),
    ("Bash", "cd /C/Agents-OS && ls"),
    ("Bash", "cd /c/agents-os/lanes/.."),
    ("Bash", "echo cd"),
    ("Bash", "abcd --help"),
    ("Bash", "cdk deploy"),
    ("Bash", "ls /c/agents-os/cd"),
    ("Bash", "grep cd notes.txt"),
    ("Bash", 'git commit -m "cd guard; cd lanes is banned"'),
    ("Bash", 'bash -c "cd sub && ls"'),
    ("Bash", "cat > x.sh <<'EOF'\ncd sub\nEOF"),
    ("Bash", "cd /c/agents-os 2>/dev/null"),
    ("PowerShell", "cd C:\\agents-os"),
    ("PowerShell", "cd C:\\agents-os\\"),
    ("PowerShell", "Set-Location -Path C:\\agents-os"),
    ("PowerShell", "Set-Location -LiteralPath 'C:\\agents-os\\'"),
    ("PowerShell", "Set-Location -Path:\"C:\\agents-os\""),
    ("PowerShell", "sl C:/agents-os"),
    ("PowerShell", "Write-Output \"cd sub\""),
    ("PowerShell", "Get-ChildItem C:\\agents-os\\lanes"),
    ("PowerShell", "Get-Help Set-Location"),
    # Round 2.
    ("PowerShell", "Set-Location -Path C:\\agents-os -ErrorAction Stop"),
    ("PowerShell", "$null = Set-Location C:\\agents-os"),
    ("PowerShell", "$x = 'cd'"),
    ("Bash", "ls # cd sub"),
    ("Bash", "ls #x"),
    ("PowerShell", "Get-ChildItem # the user's ask: no cd here"),
]


class CdGuardCases(unittest.TestCase):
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
    setattr(CdGuardCases, "test_block_%02d_%s" % (_k, _tool.lower()),
            _make(_tool, _cmd, True))
for _k, (_tool, _cmd) in enumerate(PASS, 1):
    setattr(CdGuardCases, "test_pass_%02d_%s" % (_k, _tool.lower()),
            _make(_tool, _cmd, False))


class CdGuardStartFolder(unittest.TestCase):
    def test_lane_folder_allows_its_own_folder(self):
        p = run_hook(payload("cd /c/agents-os/lanes/sample-lane", cwd=LANE), start=LANE)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_lane_folder_powershell_spelling(self):
        p = run_hook(payload("Set-Location 'c:\\agents-os\\LANES\\sample-lane\\'",
                             "PowerShell", cwd=LANE), start=LANE)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_lane_blocks_repo_root(self):
        p = run_hook(payload("cd C:/agents-os", cwd=LANE), start=LANE)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stderr.decode("utf-8").strip(), REASON)

    def test_start_folder_in_git_bash_form(self):
        p = run_hook(payload("cd C:\\agents-os", "PowerShell"), start="/c/agents-os")
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_env_fallback_allows(self):
        p = run_hook(payload("cd " + LANE, "PowerShell", cwd=LANE),
                     start=None, env_dir=LANE)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_env_fallback_blocks_other(self):
        p = run_hook(payload("cd C:\\agents-os", "PowerShell", cwd=LANE),
                     start=None, env_dir=LANE)
        self.assertEqual(p.returncode, 2)

    def test_no_start_folder_blocks_every_cd(self):
        p = run_hook(payload("cd C:\\agents-os", "PowerShell"), start=None)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stderr.decode("utf-8").strip(), REASON)

    def test_no_start_folder_still_allows_other_commands(self):
        p = run_hook(payload("ls -la"), start=None)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_cwd_field_is_ignored(self):
        # After a cd, cwd moves; the start folder argument is what counts.
        p = run_hook(payload("cd C:/agents-os/lanes", cwd="C:\\agents-os\\lanes"))
        self.assertEqual(p.returncode, 2)


class CdGuardMacPaths(unittest.TestCase):
    """Mac and Linux start folders: plain absolute paths."""
    MROOT = "/Users/sam/agents-os"

    def check(self, command, blocked, start=None):
        r = run_hook(payload(command, cwd=self.MROOT), start=start or self.MROOT)
        self.assertEqual(r.returncode, 2 if blocked else 0, (command, r.stderr))

    def test_own_folder_allows(self):
        self.check("cd /Users/sam/agents-os && ls", False)

    def test_trailing_slash_and_case_allow(self):
        self.check("cd '/Users/Sam/agents-os/'", False)

    def test_subfolder_blocks(self):
        self.check("cd /Users/sam/agents-os/lanes", True)

    def test_relative_blocks(self):
        self.check("cd lanes", True)

    def test_home_blocks(self):
        self.check("cd ~", True)

    def test_other_folder_blocks(self):
        self.check("cd /tmp", True)

    def test_dot_dot_in_path_resolves(self):
        self.check("cd /Users/sam/agents-os/lanes/..", False)

    def test_lane_start_folder(self):
        lane = "/Users/sam/agents-os/lanes/iris-seo"
        self.check("cd /Users/sam/agents-os/lanes/iris-seo", False, start=lane)
        self.check("cd /Users/sam/agents-os", True, start=lane)


class CdGuardHomeForms(unittest.TestCase):
    """~/x and $HOME/x are the start folder when they expand to it."""
    MROOT = "/Users/sam/agents-os"
    HOME = "/Users/sam"

    def check(self, command, blocked, start=None, home=HOME):
        p = run_hook(payload(command, cwd=self.MROOT), start=start or self.MROOT, home=home)
        self.assertEqual(p.returncode, 2 if blocked else 0,
                         "%r (stderr %r)" % (command, p.stderr))

    def test_tilde_own_folder_allows(self):
        self.check("cd ~/agents-os && ls", False)
        self.check("cd ~/agents-os/", False)

    def test_home_variable_own_folder_allows(self):
        self.check('cd "$HOME/agents-os"', False)
        self.check("cd $HOME/agents-os", False)
        self.check("cd ${HOME}/agents-os && ls", False)

    def test_tilde_subfolder_blocks(self):
        self.check("cd ~/agents-os/lanes", True)
        self.check('cd "$HOME/agents-os/lanes/iris-seo"', True)

    def test_tilde_other_folder_blocks(self):
        self.check("cd ~", True)
        self.check("cd ~/Documents", True)
        self.check("cd $HOME", True)

    def test_another_users_home_blocks(self):
        self.check("cd ~sam/agents-os", True)
        self.check("cd ~/agents-os", True, home="/Users/alex")

    def test_quoted_tilde_is_a_folder_name(self):
        self.check('cd "~/agents-os"', True)
        self.check("cd '~/agents-os'", True)

    def test_command_that_sets_home_blocks(self):
        self.check("export HOME=/tmp; cd ~/agents-os", True)
        self.check("HOME=/tmp; cd $HOME/agents-os", True)

    def test_other_variables_still_block(self):
        self.check("cd $HOMEBREW/agents-os", True)
        self.check("cd $OLDPWD", True)

    def test_lane_start_folder(self):
        lane = "/Users/sam/agents-os/lanes/iris-seo"
        self.check("cd ~/agents-os/lanes/iris-seo", False, start=lane)
        self.check("cd ~/agents-os", True, start=lane)

    def test_zsh_noglob_cd_blocks(self):
        self.check("noglob cd /tmp", True)
        self.check("caffeinate -i cd /tmp", True)


class CdGuardInput(unittest.TestCase):
    def test_not_json_allows(self):
        p = run_hook(b"{not json")
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_no_command_allows(self):
        data = payload("cd lanes")
        data["tool_input"] = {"description": "no command"}
        p = run_hook(data)
        self.assertEqual((p.returncode, p.stderr), (0, b""))

    def test_bom_input_still_blocks(self):
        data = b"\xef\xbb\xbf" + json.dumps(payload("cd lanes")).encode("utf-8")
        p = run_hook(data)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
