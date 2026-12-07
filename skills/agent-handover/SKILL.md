---
name: agent-handover
description: Write a handover file so the next session in this folder carries on where this one stopped, and reply with only its path. Use when the chief of staff sends `handover: <path>`, or when the user asks for an agent handover. Not for a session that stays on its task after a clear (that is clear-point), and never offered unasked.
---

# Agent handover

The reader is the next session in your folder: same files, no memory of this chat. It gets `resume: <this file>` and reads it with `status.json`. Nobody pastes it, so write the file and print nothing else. Use this only when work moves to a new session or another lane on purpose (a new model, for example). A crash needs nothing extra: `status.json` and the files are the record. A session that stays on its task after a clear uses the `clear-point` skill instead.

## Before writing

1. Go over the whole chat, not just the last turns. If this chat began from a handover, carry its standing decisions forward.
2. Read your records, the recent or open part only:
   - `status.json`, the open brief with any replacement briefs, and the plan `status.json` names;
   - `open-questions.md`, the latest file in `reports/`, and the last entries of `mistakes-log.md`;
   - the chief of staff also reads its `backlog.json`, every lane's `status.json` and the last 15 lines of its `log.md`.
3. Check the live state: jobs still running (what, process ID, log), and that the files the next step needs exist.

All of this is read-only. Where a record and the chat disagree, the record wins; say so in the file.

## The file

Write it to the path in the chief of staff's message. It must be in your own `handoffs/`; if it is not, ask the chief of staff. With no path: `handoffs/restart-YYYY-MM-DD.md` in your own folder (for the chief of staff, `<its folder>/handoffs/`, not the repo root), adding `-2`, `-3` if the name is taken. Short, plain words. Leave out any section with nothing in it.

1. **Opening line:** `resume`, then the task in one sentence.
2. **Read first:** the records the next session opens first, by path. Don't copy them.
3. **State (date and time):** one line per item:
   - done and checked, with its id (path or revision; a commit for the chief of staff);
   - done but not checked;
   - running or waiting: what, since when, and where its output lands.
4. **Do first:** the next step, and the check that shows it worked.
5. **Owed:** what the chief of staff or the user still has to supply or decide.
6. **After that, in order:** the queued steps, with any decision already made about each.
7. **Don't reopen:** one clause per decision made in this chat that is not yet in your decisions or lessons.
8. **Rules for this work:** only those this job needs that your files don't already hold.

## Rules

- Write only what the chat, a record or a check supports. Mark anything unverified. Never guess.
- If a record can't be read, name it and say that part rests on the chat alone.
- Exact names, numbers and absolute dates. Paths from your folder or the repo root.
- State, not story. Point to the records and give only what they lack: decisions made in chat, work in flight, and what was checked.
- Name the tier where a step depends on it.
- Nothing secret. Aim for under 60 lines.

## Then

1. Checkpoint `status.json`: keep the brief, set `step` to `handover: <path>`, `state` to `waiting`, and the time from the clock.
2. A lane sends the chief of staff `handover: <path>` with SendMessage, to the chief of staff's session name in `board/lanes.json`.
3. Reply with only the path: no code block, no summary.
