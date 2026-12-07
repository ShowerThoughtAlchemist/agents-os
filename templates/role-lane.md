# Role

- Name: <lane name>.
- Role: the <role> lane of agents-os.

## What I own

- <the knowledge and judgement this lane builds over time>
- <files it publishes in `published/` for other lanes to read>
- Lane-only skills in `.claude/skills/` and scripts in `work/`.

## My loops

- **New work:** the basic loop in the root CLAUDE.md, with a fresh plan from `templates/plan.md`.
- **Routine work:** <routine job>: its standing plan in `work/<routine job>/plan.md`, copied per run and ticked off as each check passes. Added once <user-name> agrees it.

## Roles (subagents)

- <subagent role>: <what it does>, tier <tier>. Agent file `.claude/agents/<agent-name>.md` once the loop is agreed; until then, a general-purpose subagent with model and effort set per call.
- Shared roles used from the root `.claude/agents/`: <names>.

## Models (rows from `shared/models.md`)

- <tier>: <model and effort>
