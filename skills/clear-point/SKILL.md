---
name: clear-point
description: Get this session ready for the user to clear it while it stays on the same task - bring every memory file up to date first, then write the restart prompt to `handoffs/clear-point-YYYY-MM-DD.md` and give it in one code block. Use when the user asks for a clear point, a fresh session or a new chat on the same task, or when the chief of staff sends `clear-point: <path>`. Never clears the context itself. Not for moving work to another session or lane (that is agent-handover).
---

# Clear point

After a clear, this session keeps its folder and its task but loses the chat. The files carry what can be filed. The prompt carries the rest and says exactly what to read. You never clear the context: the user does.

## Who starts it

- The user asks, or the chief of staff sends `clear-point: <path>` (the path is where the file goes).
- A lane may suggest one when the app warns that its context is nearly full. Put it to the chief of staff as a question (`open-questions.md`, then `questions: <path>`), finish the step you are on, set `state` to `waiting`, and wait. Don't run it unasked.

## First and alone

Once a clear point is asked for, it is the only thing you do. Start nothing new: no checks, no subagent, no reading beyond what the files need, no lane started or resumed (their replies use up context). Anything you notice goes into the prompt's To Do list. A job already running keeps running: name it in the prompt.

If the user has also asked for grow, run it first, then carry on here.

## Steps

1. Checkpoint `status.json`: `step` to `clear point`, time from the clock.
2. Files first. Bring every memory file up to date with the work so far:
   - `mistakes-log.md`: every mistake named in this chat;
   - `lessons.md`, `decisions.md`, `notes.md`: sorted and written by the grow skill's "Where each item goes" and "Writing rules" (read those two sections; don't run grow's steps);
   - the task's plan file: each step's state, with its check result;
   - `open-questions.md`: what is still open;
   - the chief of staff also: its `backlog.json`, `log.md` and `status.json`, and a commit by named paths.

   A lane's proposals for files outside its folder go in the prompt under "For the chief of staff", and in its next report. The chief of staff puts its own on the board.
3. Read back each file you changed. Say nothing is logged or done until you have.
4. Write the prompt (below) to the path the chief of staff gave, or else to `handoffs/clear-point-YYYY-MM-DD.md` in your folder, adding `-2`, `-3` if the name is taken. The path must be in your own `handoffs/`; if it isn't, ask the chief of staff.
5. Checkpoint `status.json`: keep the brief, `step` to `clear point: <path>; next: <next step>`, `state` to `waiting`, time from the clock.
6. Give the whole prompt in one code block. If the chief of staff asked for it, also send it `clear-point: <path>`.
7. Stop. After the user clears the session, they paste the prompt, or the chief of staff sends `resume: <path>`.

## The prompt

Write it for this session after the clear: same folder and files, no memory of this chat. Short words. Leave out empty sections. Aim for under 70 lines.

1. **Opening:** "Carry on as <name>, <role> (session folder <path>, session name <name>), from this clear point. Written <day, date, time, time zone>. Run on <model and effort>."
2. **Read first:** what the start load doesn't bring, by path: `status.json`, the open brief, the plan, the mistakes log if it isn't loaded. For each file the work needs, say which version is the latest, which files are the sources, and which parts to read only if something comes up.
3. **Done since the last clear point:** one line each, with its id (path, revision or commit).
4. **State now:** each piece of work in flight: what, since when, waiting on whom, where its output lands. Any running job with its process ID and log path.
5. **To Do:** the next steps in order, with any decision already made on each. A lane carries on from the first step not done. The chief of staff asks the user first: the list, or something more urgent.
6. **For the chief of staff** (a lane only): proposals for files outside the lane's folder.
7. **Don't reopen:** settled points the next session might be tempted to revisit, each with the file that holds it.
8. **Rules for this work:** only those this task needs that the files don't already hold.

## Writing rules

- Only what the chat, a file or a check supports. Mark anything not checked. Never guess.
- Where a file and the chat disagree, the file wins; say so.
- Exact names, numbers and absolute dates. Paths from the repo root.
- Point to files; don't copy them. The prompt holds only what the files can't.
- Nothing secret.
