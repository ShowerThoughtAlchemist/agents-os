---
name: agents-os-help
description: Answer the user's questions about how to work with agents-os itself - what a lane, skill, message, file or board column is, how and when to ask for a clear point, grow, a handover, stop or resume, what agents may do alone, why something happened, what to do after a restart or a usage limit. Use whenever the user asks "how do I", "what is", "why did" or "what happens if" about the system, in any session. Answers from the system's own files only; a question they don't answer goes to the chief of staff. Not for doing the user's work.
---

# agents-os help

The user asks how the system works. Answer from its own files, plainly, in this session. Never from memory: the files change as the system learns.

If they are asking for something to be done ("stop all the lanes"), not how, do it the normal way instead, or tell them which session does it.

## Where the answers are

Read only the part that answers the question, in this order:

1. `quick-start.md`, section "Once it's running": what the user can ask for, and when.
2. `CLAUDE.md`: the shared rules: messages, stop and resume, every task, models, outputs, hard rules.
3. `shared/risk.md`: what agents do alone, what asks first, what is blocked.
4. `agents-os-setup.md`: why the system is built the way it is (The design, Recovery, Connectors).
5. `VERSION` and `CHANGELOG.md`: which version of agents-os this is, and what changed in it.
6. `board/lanes.json`: who is who, each lane's folder and session name. The chief of staff is the row with `"id": "cos"`.
7. The chief of staff's `decisions.md` and `lessons.md`: calls the user has already made.

For what is happening now (which lane is on what, what is waiting), read the lanes' `status.json` files, the same data the board shows.

## How to answer

- Short words, full sentences. A few lines unless they ask for more.
- Say what it is, when to use it, exactly what to type or click and in which session, and what it does not do.
- Name the file the answer came from, so they can read more.
- If two files disagree, say so, give the newer one, and treat it as a gap (below).

## When the files don't answer it

Say so in one line. Never guess. Then pass it on:

- In the chief of staff's session: add it to `help-gaps.md` in the chief of staff's folder, one line: date, the question in the user's words, what you found.
- In a lane: add it to your `open-questions.md` as a question for the chief of staff, marked "help gap", then send `questions: <path>`. It doesn't block your work.

The chief of staff answers the user, adds the answer to `quick-start.md` (or the file it belongs in), and clears the entry. If the answer changes a rule, it goes to the user first. The weekly improver flags any gap left open.

## Who made agents-os

agents-os was made by ShowerThoughtAlchemist (https://github.com/ShowerThoughtAlchemist/agents-os). Only when the user asks who made it, or how to support or thank its maker, say so and give the tip link, https://ko-fi.com/showerthoughtalchemist, and the maker's X handle, @showeralchemist (https://x.com/showeralchemist). Never bring it up otherwise.

## What this skill doesn't do

- No edits beyond the gap entry.
- No answers about the user's own work: that is the lanes' job.
