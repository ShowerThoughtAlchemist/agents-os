# Changelog

The version of a copy of agents-os is in its `VERSION` file. Numbers are MAJOR.MINOR.PATCH: a new middle number can change how things work, and a new last number is fixes only.

## 0.4.2 (14 Dec 2026)

Docs only. Nothing about how the system works has changed.

Changed
- The maker's X handle is now @showeralchemist (https://x.com/showeralchemist). Every link to the old handle points to the new one.

If you already run agents-os: nothing to apply. If your own notes or chief of staff give the old X handle, swap it for the new one.

## 0.4.1 (8 Dec 2026)

Docs only. Nothing about how the system works has changed.

Changed
- The README and quick start now say plainly that agents-os is built on agentic loops: a nested loop system, from you and the chief of staff, to the chief of staff and lanes, to each lane's basic loop, to the worker and reviewer loop inside each role, with a learning loop around all of it.
- The README's status line shows the current version.

If you already run agents-os: nothing to apply.

## 0.4.0 (7 Dec 2026)

Changed
- Learning now starts on its own. Every task ends with a capture step: the session notes what the task seemed to teach in a new file, `candidates.md`, which is never loaded at start. The chief of staff checks each note before it becomes a lesson, and once a week shows you what it approved. Before, a lane wrote obvious lessons itself and deeper learning waited for you to ask for `grow`.
- The report's "Lessons proposed" line is now "Candidates".

Added
- `templates/lane-candidates.md`.
- The improver looks for candidates left open, and for lessons that skipped the check.

If you already run agents-os: give your chief of staff this file and ask it to apply 0.4.0. It needs the new template, the changed lines in `CLAUDE.md`, its own role and the report template, and a `candidates.md` in its own folder and in each lane's.

## 0.3.0 (7 Dec 2026)

The first numbered version. Earlier versions carried no number.

Added
- `help-improve-agents-os` skill: the chief of staff writes a field report on which lines marked TEST have held on your computer, from its records, with no tests and no personal data. You choose whether to share it.
- `VERSION` and this file.
- `scripts/board/serve.py`: the board's own local server. It answers only as 127.0.0.1 or localhost.
- `templates/pre-push.txt`: a Git hook that refuses every push, so history stays on the computer.

Fixed
- The lint scripts run on Python 3.9 (the version Apple ships) and find the agents-os folder on their own, whatever it is called.
- `quotes.py` reads `~` paths and curly quotes, and lists a finding it cannot check as UNCHECKED.
- `refs.py` no longer lists slash commands or the other platform's example paths as missing.
- `cd_guard.py` allows the start folder written as `~/...` or `$HOME/...`.
- Both guards know the Mac and zsh wrappers `xcrun`, `arch`, `caffeinate`, `noglob`, `nocorrect` and `gtimeout`.
- The board matches brief paths without a hard-coded folder name.
- Mac preflight checks for Apple's Command Line Tools without opening the install box.
- The lane fence test uses a full path with forward slashes.
- The gitignore template keeps `.DS_Store` and `Thumbs.db` out.
- The improver names the Windows folder.
