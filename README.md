# agents-os

A small team of Claude agents, built on agentic loops, that works for you inside the Claude desktop app, on Windows or Mac.

One agent is your chief of staff. You give it your work; it plans each task, hands it to the right specialist (a "lane"), checks the result, and brings you only what needs you. Each lane owns one part of your job, keeps its own notes, and gets better each time you correct it.

agents-os is a nested loop system: loops inside loops. You and your chief of staff run one loop. Your chief of staff and the lanes run the next. Each lane runs its own loop, and the roles inside a lane run theirs. Every loop ends with a check, and nothing moves out of a loop until it passes.

> **Claude:** if someone shared this repository with you and asked for help setting it up, read [`CLAUDE-SETUP-GUIDE.md`](CLAUDE-SETUP-GUIDE.md) first and follow it.

## Set it up

**The easy way:** open a chat at [claude.ai](https://claude.ai) (or in the Claude app, outside the Code tab), paste this link, and say "Read this and help me set it up."

```
https://github.com/ShowerThoughtAlchemist/agents-os
```

Claude walks you through each step and answers your questions until your chief of staff takes over.

**On your own:** read [`quick-start.md`](quick-start.md), then the start steps for your computer:
- Windows: [`start-steps-windows.md`](start-steps-windows.md)
- Mac: [`start-steps-mac.md`](start-steps-mac.md)

## What you need

- A Claude account whose plan includes Claude Code, with the Claude desktop app (you should see a **Code** tab).
- A Google account and Google Drive for desktop, for the backup and your finished files.
- Permission to install Git and Python (free), or someone from IT to help. Your chief of staff installs them with your OK.
- About two hours for the start steps and your chief of staff's questions. You can split it.

## Built on agentic loops

An agentic loop is plan, do, check, fix, repeat until the check passes. agents-os stacks these loops, one inside the next:

```
You  <->  Chief of staff                      loop 1: goal -> brief -> result -> your review
            <->  Lanes                         loop 2: brief -> report -> chief of staff's review
                  <->  Other lanes              (direct hand-offs, three rounds at most)
                  Inside each lane              loop 3: get -> understand -> do -> check -> fix -> capture -> pass on
                        Roles (subagents)       loop 4: worker does it, reviewer checks it, back until no fixes
Around all of it                               learning loop: capture -> check -> lesson -> weekly review
```

1. **You and your chief of staff.** You give a goal. It interviews you, scopes the work and writes a brief you approve. When the result comes back, it checks it and brings you only what needs your call. Your answers and corrections go back into the next round.
2. **Chief of staff and lanes.** The chief of staff sends a brief to a lane, the lane sends back a report, and the chief of staff reviews it against the brief. If it falls short, a new brief goes back. Lanes can also pass work straight to each other and back (a writer and an SEO lane trading drafts, say), capped at three rounds before it comes to the chief of staff.
3. **Inside each lane.** Every task runs the same basic loop: get the work, understand it, do it, check it, fix it, capture what it taught, pass it on. A lane can add its own loop on top for its recurring work.
4. **Inside each role.** The lane orchestrates; subagents in roles do the work. A worker does the job, a reviewer that did not do it checks it against the brief, fixes go back, and it repeats until the reviewer has nothing left to fix. Each role keeps its own steps and checks for the processes it runs.

Around all of these runs a learning loop. Each task ends by noting what it taught. The chief of staff checks those notes before any becomes a rule, and a weekly improver looks across the whole system for clashes and stale rules. So each loop starts the next round a little better than the last.

The loops are written into the files, not into any one chat: `templates/claude-root.md` (the basic loop), `templates/cos-role.md` (the chief of staff's loop), `templates/role-lane.md` (each lane's loops and roles) and `agents-os-setup.md` (how they fit together).

## How it works

- **Chief of staff:** one long-lived session you talk to. It runs the outer loops: it scopes the work, writes briefs, reviews results and keeps the rules.
- **Lanes:** one session per specialist part of your job, opened as work arrives. Each runs its own loop: it plans and checks, and subagents in roles do the work in loops of their own.
- **Memory in files:** every agent keeps short lessons, decisions and a mistakes log, so what you teach it stays. Each agent also notes what a task taught it, and the chief of staff checks those notes before they become rules.
- **A board:** one page in the app shows what every agent is doing and what is waiting for you.
- **Safety:** agents never send, post, share or delete without asking you. Hooks and deny rules block the risky things outright. See [`templates/risk.md`](templates/risk.md).
- **Backup:** your agents-os folder syncs to Google Drive, and Git keeps the history on your computer.

## What's in this repository

| Path | What it is |
|---|---|
| `agents-os-setup.md` | The chief of staff's brief for the first build |
| `quick-start.md`, `start-steps-windows.md`, `start-steps-mac.md` | Guides for you |
| `CLAUDE-SETUP-GUIDE.md` | For a Claude chat that helps you set up |
| `templates/` (with `mac/`) | Files the chief of staff copies and fills in |
| `scripts/hooks/` | Safety checks that run before commands, with their tests |
| `scripts/lint/` | Checks the weekly review runs |
| `scripts/board/` | The board's local server, with its tests |
| `skills/`, `agents/` | Shared skills (handover, clear point, grow, help, field report) and the weekly improver |
| `board/` | The board page |
| `VERSION`, `CHANGELOG.md` | This copy's version number, and what changed in each version |

## Status

Version 0.4.2. See [`CHANGELOG.md`](CHANGELOG.md).

agents-os grew out of one person's live system on Windows (November and December 2026). The Windows steps come from that run. The Mac option is new and hasn't been walked through on a live Mac yet. Anything marked TEST in `agents-os-setup.md` is still unproven, and your chief of staff checks it on your machine as it builds.

## Support

If agents-os saves you time, you can leave a tip: [ko-fi.com/showerthoughtalchemist](https://ko-fi.com/showerthoughtalchemist). The maker is on X as [@showeralchemist](https://x.com/showeralchemist).

## Contributing and licence

Ideas, fixes and reports from your own setup are welcome: see [`CONTRIBUTING.md`](CONTRIBUTING.md). The easiest report: once your system has run for a week or two, ask your chief of staff to "help improve agents-os for others". It writes a short field report with no personal data, and you post it as an issue here if you choose. agents-os is open source under the [MIT licence](LICENSE).

agents-os is an independent project, not made or endorsed by Anthropic or Google. Your agents act with your accounts and access, so read the safety rules before you start.
