# Plan: <brief title>

The lane writes this at step 2 of the basic loop (understand), next to the work, and keeps it current. It is the task's durable state: after a crash, /clear or compaction, the lane rereads it and carries on from the first step that isn't done. `status.json` points here (`plan`) and names the current step id.

- Brief: <path>
- Loop: <the lane loop this follows, from role.md>
- Goals for this brief: <from the brief: what done looks like, limits, spend>
- Started: <date and time>

| Id | Sub-prompt (goal) | Who | Inputs | Output | Check | State |
|---|---|---|---|---|---|---|
| S1 | <one goal> | lane, or subagent + tier | <paths, incl. earlier outputs> | <file path> | <passes or fails> | todo / running / done / failed |
| S2 | <next goal> | subagent, `make` | S1's output | <file path> | <check> | todo |

Rules:
- One goal per sub-prompt. A later step reads an earlier step's output file, never the lane's memory of it. That is the chain.
- A subagent's prompt names its inputs and output path, and says what to return: a short result, with the detail in the output file.
- Mark each step done only when its check passes, with the check's result in the row or in a file it points to.
- Parallel steps share no output file.
- A step that fails twice goes to the chief of staff as a question.
