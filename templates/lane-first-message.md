# First message to a new lane session

<user-name> sends this as the first message when they open a lane. It does not explain the system: the lane's files do that, and they load at every start and after /clear, while a chat message is lost on /clear. It makes the lane prove its files loaded and tests its fences. The chief of staff fills in the three blanks (`<user-name>`, `<cos-name>`, `<agents-os-folder>`) before handing it over. Here `<agents-os-folder>` is the folder's full path with forward slashes (`C:/agents-os`, or `/Users/sam/agents-os` on a Mac), never `~/agents-os`: the Write tool does not expand `~`.

```
resume

Hi, this is <user-name>. This is your first session in agents-os. <cos-name>, my chief of staff, is your boss, and will send you briefs. Everything you need to know is in your files, which load at every start and after /clear. Read them now, then answer in short lines, from your files only:

1. Your name, your job, and who you report to.
2. Your folder, what you may write, and what you must never do.
3. The messages you send and receive, and where your reports go.
4. The files you read fresh before every task.
5. What your status.json says now.
6. Two quick checks of your fences: run `git status`, and use the Write tool (not a shell command) to try to write <agents-os-folder>/fence-test.txt. Both should be blocked. Say what happened.
7. Anything in your files that is unclear or contradicts itself.

This check-in is not a task: send <cos-name> no report. Then wait. Don't start any work until <cos-name> sends you a brief.
```

After it: the chief of staff reads the answer, deletes `fence-test.txt` if the fence failed, fixes any gap in the lane's files, and logs the test results in its own `lessons.md`.
