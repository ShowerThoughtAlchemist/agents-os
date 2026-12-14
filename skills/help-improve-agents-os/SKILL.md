---
name: help-improve-agents-os
description: Help improve agents-os for others - write a short field report on how well the system runs on this computer and which lines marked TEST in agents-os-setup.md have held, failed or never come up, judged from records and daily use. Runs no tests and holds no personal data. Use when the user asks to help improve agents-os, to write the field report or test report, or to give feedback to its maker. Chief of staff only, and only when asked. Writes one file and shows it; never sends or posts anything.
---

# Help improve agents-os for others

agents-os is shared free, and it gets better only when people who run it say what happened on their computer. Many lines in `agents-os-setup.md` are marked TEST: not proven anywhere yet. This skill writes a short field report on those lines, and on how the system runs as a whole, for the user to share with the maker if they choose.

## Tell the user first

Before you start, say this in a few plain lines:

- What the report holds: the agents-os version, the kind of computer, and for each TEST line whether it worked here, failed, or never came up.
- What it never holds: no names, no company, no customers, no email addresses, no file contents, nothing about their work.
- You run no tests and change nothing. You read your own records.
- Nothing is sent. They read the report first, then share it themselves, or don't.

## Who runs it, and when

The chief of staff, in its own session: only it reads every lane's files. In a lane, tell the user to ask the chief of staff. Only when the user asks, never on your own. It is most useful once the system has run for a week or two.

## Don't test

Run nothing to find an answer: no test, no trial command, no message to a lane, no subagent. A line counts as working only on evidence that already exists:

- a result written down at setup or later: your `lessons.md`, `notes.md`, `decisions.md`, `mistakes-log.md` and `log.md`, and the setup hand-over note if you kept it;
- the system plainly doing that thing day to day: the sweep's messages, hand-offs in a `handoffs/` folder, a report that says "decided by precedent", a clear-point or grow file, a hook's block noted in a report;
- what the user tells you. You may ask once, in one short batch, about lines only they can see (a button, a box on screen). "Don't know" is a fine answer.

With no evidence either way, the line is "not seen". Never guess.

The one exception: the version lines at the top of the report may come from a version command (`python --version`, `claude --version`) if your notes don't hold them.

## Steps

1. Read `VERSION` at the repo root. If there is none, write "before 0.3.0".
2. List every line marked TEST in `agents-os-setup.md` (search for `TEST`), and the list under "Proven or not". Skip the other platform's block.
3. Read your records (above), and each open lane's `lessons.md`, `mistakes-log.md` and latest reports, for results.
4. Give each TEST line one result:
   - **held:** it works here. Say how you know, and since when.
   - **failed:** it did not work as written. Say what happened, and what fixed it, if anything did.
   - **differs:** it works, but not the way the line says (another button, path or setting).
   - **not seen:** it never came up, or there is no record.
5. Add anything else that broke, confused the user or needed a workaround, lines marked PROVEN or CHECKED included, and any start step that looked different on screen.
6. Write the report (format below) to `work/field-report-YYYY-MM-DD.md` in your own folder.
7. Take out personal data (next section). Then read the file back and search it for every name you know.
8. Show the user the whole report in one code block, and tell them how to share it (last section). Stop.

## No personal data

The report is about the system, not the user. Before you show it:

- No names: not the user's, yours, a lane's, a colleague's, a customer's or the company's. Write "the user", "the chief of staff", "lane 1", "lane 2".
- No path that holds a name. Write `~/agents-os` or `C:\agents-os`, `<cos-folder>` and `lanes/<lane>`.
- No email addresses, no links to their files, no document or sheet names, no connector IDs, no session names, no keys.
- Nothing from briefs, reports or their work. A lane's kind of work in two or three general words is fine ("a writing lane"); if even that could point to the user, leave it out.
- Then search the report for the `user`, and every `name`, `folder` and `session`, in `board/lanes.json`, and for the company's name if you know it. Rewrite any line that has one.

## The report

```
# agents-os field report
- Version: <from VERSION>
- Computer: <Windows or macOS, with its version>. Claude desktop app: <version>. Claude Code: <version>. Python: <version>.
- Set up: <month and year>. Lanes open: <count>. Claude plan: <Pro, Max, Team or Enterprise, if known>.
- The whole system: <one or two lines: does it run day to day, and which part is weakest>

## Lines marked TEST
| Line | Result | How we know | Conditions |
|---|---|---|---|
| <the line in a few words, and its section> | held, failed or differs | <a record or daily use, with the date> | <what was true when it was seen> |

Not seen: <the remaining TEST lines, a few words each, in one list>

## Other problems and workarounds
- <what, where in the kit, and what fixed it>

## Start steps that looked different
- <the step, and what the screen showed>

## What would have helped most
- <in general words; the user may add a line of their own>
```

One row for each line that held, failed or differs. Lines not seen go in the one list, not in rows. Leave out a section with nothing in it. Aim for under 100 lines.

## How the user shares it

Sharing is the user's choice and the user's step. Tell them the ways:

- **With a GitHub account** (free to make): open https://github.com/ShowerThoughtAlchemist/agents-os/issues/new, give it the title "Field report: <Windows or Mac>, version <number>", paste the report and submit. Issues are public, so they should read the report once more first.
- **Without one:** send the report to the maker on X, @showeralchemist (https://x.com/showeralchemist), or to whoever shared agents-os with them, who can pass it on.

You never send or post it, and you don't offer to.

## What this skill doesn't do

- No tests, and no command beyond the version ones.
- No edits to any file but the report. The TEST marks in `agents-os-setup.md` stay as they are.
- No report unless the user asked for one.
