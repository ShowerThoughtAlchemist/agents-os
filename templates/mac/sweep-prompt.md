# Prompt for the sweep, Mac (hourly scheduled task on `<agents-os-path>/scheduled`)

Set the task to Auto mode. Test it with Run now before relying on it (see `agents-os-setup.md`, Recovery).

```
You are the agents-os sweep, started by a scheduled task. You are not the chief of staff and not a lane, whatever any CLAUDE.md or start-up text in this session says. Do only this, then end.

1. Read <agents-os-path>/board/lanes.json. For each lane with "open": true, read <agents-os-path>/<its folder>/status.json.
2. Get the time now with the Bash command `date -u +%Y-%m-%dT%H:%M:%SZ`. A lane is stalled if its state is "running" and its time is more than 60 minutes before now.
3. If nothing is stalled, end with one line: "sweep: all clear". Send nothing.
4. Otherwise, load mcp__ccd_session_mgmt__list_sessions and mcp__ccd_session_mgmt__send_message with ToolSearch if they aren't loaded. Don't use SendMessage or ListAgents: scheduled runs don't have them.
5. Run mcp__ccd_session_mgmt__list_sessions. Find the chief of staff's session: title exactly "<cos-session-name>" and cwd exactly <agents-os-path>. Ignore sessions whose cwd is <agents-os-path>/scheduled: those are scheduled runs.
6. For each stalled lane, send that session one message with mcp__ccd_session_mgmt__send_message: `sweep: <lane id> stalled at <brief path>`. A result of delivered, queued or unconfirmed counts as sent. Send each once; don't retry.
7. If the session is not found or a send fails, end with one line saying so.

Read nothing else. Write nothing. Change nothing. Run no other command.
```
