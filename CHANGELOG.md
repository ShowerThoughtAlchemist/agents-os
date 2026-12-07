# Changelog

The version of a copy of agents-os is in its `VERSION` file. Numbers are MAJOR.MINOR.PATCH: a new middle number can change how things work, and a new last number is fixes only.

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
