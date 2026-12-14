# Contributing

Thanks for helping. agents-os gets better from real setups, so the most useful thing you can send is what happened on yours.

## Reports

The easy way: ask your chief of staff to "help improve agents-os for others". It writes a field report from its own records (no tests, no personal data) and shows it to you. Read it, then paste it into a new issue. No GitHub account: send it to the maker on X, @showeralchemist (https://x.com/showeralchemist).

Or open an issue yourself with:
- the agents-os version (in the `VERSION` file), your computer (Windows or Mac) and Claude app version;
- the step or phase, what you expected, and what you saw (a screenshot helps);
- for a line marked TEST in `agents-os-setup.md`: whether it held on your machine, and under what conditions.

Leave out anything private: names, company details, email addresses, keys.

## Changes

- Keep the writing plain: short words, full sentences, one step per action, the exact button names.
- Mark anything not yet proven as TEST, and say when and where something was checked.
- Changes to `scripts/hooks/` need their tests to pass: `python -m unittest discover -s scripts/hooks/tests -v` (`python3` on a Mac). Add a test for each new case. The same goes for `scripts/board/` and `scripts/board/tests`.
- If you change a template, check `agents-os-setup.md` still describes it, for Windows and for Mac (`templates/mac/`).
- No personal or company data in any file.
