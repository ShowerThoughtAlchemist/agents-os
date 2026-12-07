# Risk: review levels and trust

Only <cos-name> edits this file. <user-name> approved the rules below on <date>. They live in each folder's `.claude/settings.json`.

## Review levels

Each report names one. The card goes to For review (<cos-name>) or "For <user-name>".

| Level | Who signs off | What |
|---|---|---|
| Lane | the lane, once checks and reviewer pass | work only the system uses: notes, data pulls, internal drafts, files in the repo |
| Chief of staff | <cos-name> | anything other people will read that is not sent in <user-name>'s name: <their readers> |
| <user-name> | <user-name> | money, legal, anything sent or published in their name (every reply to a customer is), anything that can't be undone |

The first time something slips through, that kind of work moves up a level.

## Trust

One question sorts every action: if this goes wrong once, can <user-name> take it back?
- Yes: Auto mode decides.
- No: a hard block, or <user-name>'s OK.

Spend follows CLAUDE.md (Every task, Spend): known spend runs; a new spend is flagged once.

## Rules

**Blocked outright, every session**
- Reading or editing secrets files: `.env`, `.env.*`, `*.pem`, `*.key`, `~/.claude/.credentials.json`, anything in `~/.ssh/`.
- `git push`. There is no remote, and a Git hook refuses every push.
- <shopify-line>

**Blocked in lanes**
- Writing outside the lane's own folder. File tools are fenced to it.
- Any Git command.
- Trashing Drive files or Gmail messages.
- Every tool of a connector the lane does not use.

**Asks <user-name> first, one click, every session**
- Sending email: send, reply, forward.
- Creating, changing, deleting or answering calendar events, since invites reach other people.
- Sharing a Drive file.
- Trashing a Drive file or Gmail message (chief of staff only; lanes are blocked).
- Changes in <task-app> that others see, unless <user-name> approved the exact change.

**Runs on its own in Auto mode**
- Reading anything not blocked above: the repo, the web, connectors.
- Edits inside your own folder.
- Sheet edits in a review copy, Docs drafts, task-app changes from an approved plan.
- Gmail drafts.
- Known spend on paid tools.

**Limits**
- Read and edit blocks stop Claude's file tools, not a script that opens files itself. Auto mode's checker covers that gap. <sandbox-line>
- Every Read block is tested on a fake file, never a real key.

## Installs: checked by risk

Anything new (skill, plugin, MCP server, connector, package, script) is checked at its level before it is installed or used. When unsure, go up a level.

| Level | What | Check |
|---|---|---|
| None | Made by Anthropic, or by an Anthropic partner | none |
| Light | In Anthropic's directory but not from an Anthropic partner; or a company's own hosted server or connector for a service <user-name> already uses, with nothing running on this computer | <cos-name>, a few minutes: the address and sign-in are the company's own; the access asked for fits the job; the tool list is read once for odd instructions or tools beyond the job. Logged as a decision. |
| Full | From any other source (GitHub, other sites); anything that runs on this computer (packages, plugins, scripts, local MCP servers); third-party or community code, even when an Anthropic marketplace lists it; skills and prompts from outside Anthropic; anything unpinned or self-updating | A scan subagent with no connector access, briefed from `templates/install-scan.md` with the objective |

- Why prompts get a full scan: a skill is instructions an agent follows with <user-name>'s access to email, calendar and Drive. A hidden line there is the easiest way to turn an agent against them.
- Why the scan subagent has no connectors: it reads outside prompts, so it must have nothing to misuse if one of them is hostile.
- Why a hosted server gets a light check: there is no code for us to read, and the company already holds the data. The real risks are a fake address, too-wide access and odd tool text.
- Installing still waits for <user-name>'s OK. Their asking for the tool counts.
- <user-name>'s own files and skills: <cos-name> reads them in full before use. No scan.
- Only <cos-name> installs, at the narrowest scope that does the job. Lanes never install; they ask. If a developer lane is opened later, it may take over scans.
- Keys for scripts live in <credential-store>, never in a file or an environment variable.
