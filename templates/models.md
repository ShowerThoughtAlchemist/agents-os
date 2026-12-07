# Models by role

Set by <user-name> on <date>. A starting point: <cos-name> revises it from the lanes' mistake logs. The rules every lane follows are in the root CLAUDE.md (Models).

Steps, lowest to highest: Sonnet high, Opus medium, Opus high, Opus xhigh. Each step up uses more usage.

## Sessions

- <cos-name>: Opus high. Opus xhigh for scoping a big job and for the final review of anything going to senior people or outside the company.
- Every lane session (the orchestrator): Opus medium.

## Default tiers

A tier is `role / weight`. Each lane copies the rows it uses into its `role.md`, and may add its own.

| Tier | For | Model |
|---|---|---|
| `pull` | scripted pulls, syncs, sheet updates from a script: tool work with no judgement | Sonnet high; no reviewer, read the result back |
| `make / light` | small drafts, filing, mock-ups, small scripts | Opus medium |
| `make` | normal work | Opus high |
| `make / flagship` | big strategy, hard analysis, hard code, a piece that carries the argument | Opus xhigh |
| `check` | reviewer against the brief | Opus high |
| `check / exact` | figures, dates, names, quotes, links against a source | a script, or Sonnet high if a script can't |
| `check / meaning` | what a piece says against its source; does not repeat the exact check | Opus high |
| `check / outward` | anything going outside the company or to senior people | Opus xhigh |

## Rules

- Sonnet is for tool work only. Never for facts from memory, judgement or code.
- Never Opus low, Sonnet medium, or any model at max for work.
- After two failed reviews, run the work again one step up.
