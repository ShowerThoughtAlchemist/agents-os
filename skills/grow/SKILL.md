---
name: grow
description: Capture what this session learned on the task it just finished into your own files (lessons, decisions, mistakes log, notes, status), and list proposals for the chief of staff for anything outside your folder. Use only when the user asks for it (in the session, or through the chief of staff's brief), when a task has something to learn from. Never run it on your own. Writes no prompt. Not for getting ready for a clear (that is clear-point) or for moving work to another session (agent-handover).
---

# Grow

Only this session knows what happened in it. Grow puts that into your files before it is lost, so the next task starts better. It is light: the task just finished, nothing older. The weekly improver does the deep cleanup.

## When

Only when the user asks for it, because a task has something to learn from: in your session, or through the chief of staff, who sends a short brief naming the task. Never on your own.

Without grow, the usual rules still hold: log a mistake when you name it, put the user's preferences and tool facts straight into lessons, and run capture at the end of the task (CLAUDE.md, Every task). Capture is light and runs on its own. Grow is the deep pass, with the user there to ask.

Getting ready for a clear is the clear-point skill, not grow.

## Steps

1. Checkpoint `status.json`: `step` to `grow`, time from the clock.
2. Go over the whole task in this chat, not only the last turns. List what is worth keeping:
   - corrections from the user or the chief of staff, and the reason given;
   - choices the user made between options;
   - mistakes: anything redone, caught by a check or a reviewer, or flagged by the user or the chief of staff;
   - how a tool, source, site or format behaved, where your files don't already say it;
   - a rule or skill that was wrong, unclear or missing;
   - what worked well and should be done the same way next time.
3. Read `notes.md` and `candidates.md`, and any of your lessons, decisions or mistakes log that changed since you read them at the start of the task, so nothing goes in twice. Don't reread the rest.
4. Sort each item into one place (table below) and write it.
5. Read back each file you changed and check every entry is there.
6. Add a Grow section (format below) at the end of the task's report. If the task has no report, write it to `reports/YYYY-MM-DD-grow-<topic>.md`. A lane then sends the chief of staff `report: <path>`.
7. Tell the user in a few lines what changed.

## Where each item goes

| Item | File | How |
|---|---|---|
| The user's preference, or a tool fact that changes how you work | `lessons.md` | one line, dated, with its source: (user, 5 Jan) |
| A choice the user made between options | `decisions.md` | the shape in `templates/decision.md`. No reason given: write "Why: not given" and flag it in the Grow section |
| A mistake | `mistakes-log.md` | it should be there already (CLAUDE.md: log it when you name it). If not, add it now marked "late entry". If it repeats an earlier entry, say so in both and add or sharpen the lesson |
| Detail on a source, platform, format or tool (reference, not a rule) | `notes.md` | under its topic heading |
| Where the work stands | `status.json` | grow leaves `step` at `grow`; the basic loop then sets done and the report path |
| Something you only worked out: the user did not say it and no check proved it | `candidates.md` | one line, as the file's header says. If it is already there, raise its count |
| Anything outside your folder: CLAUDE.md, a shared skill, a template, `shared/`, another lane, the chief of staff's files | the report's Grow section | a proposal for the chief of staff, with the file and the exact text you suggest. Never edit it yourself |

The chief of staff sorts the same way into its own folder. It owns the shared files: it applies a change the user has already decided, and takes anything new to the user as a question.

## Writing rules

- Only what this task showed. Nothing from memory, nothing guessed. Mark anything not checked.
- One entry, one place. If an entry already says it, sharpen that entry; don't add a near-copy.
- If the task proved an entry wrong, change it in place and add the date of the change.
- A lesson is a rule for next time, not the story of this time. The story stays in the report.
- Short words, full sentences. Lessons stay small and dense; detail goes to notes.
- Nothing secret: no keys, passwords or account numbers.
- No cleanup of old entries beyond what this task proved: that is the improver's job. Note what you saw for it in the Grow section.

## The Grow section

```
## Grow
- lessons.md: <entry, in a few words> (new | changed)
- decisions.md: <title>
- mistakes-log.md: <date and title> (late entry | repeat of <date>)
- notes.md: <heading>
- For the chief of staff: <proposal: the file and the exact text>
- For the improver: <anything older that looks stale or clashes>
```

Leave out lines with nothing in them. If nothing was worth keeping, write "Grow: nothing to add", and why, in a few words.

## What grow doesn't do

- No prompt, no clear, no handover.
- No edits outside your folder.
- No subagent: only this session has the chat.
