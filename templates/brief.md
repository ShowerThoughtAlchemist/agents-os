# Brief: <title>

- From: <sender>
- To: <lane>
- Goal: <one sentence>
- Done when: <what done looks like>
- Tasks:
  1. <task>. Check: <one check that passes or fails>
  2. <task>. Check: <one check that passes or fails>
- Tier: <role / weight from the lane's list in its role.md, for example `make / flagship`, `check / exact`, `pull`>
- Review level: lane | chief of staff | <user-name> (see `shared/risk.md`)
- Read first: lessons.md, mistakes-log.md, decisions.md, <skill>
- Inputs: <exact paths the lane may read: `briefs/inputs/...` or a `published/` folder, never another lane's working files. Include what the task's own tools need (a script's data, config and test fixtures), not only the files named in the tasks.>
- Worker reads only: <the paths a worker subagent may read; name them in its prompt>
- Output format: <what, and where it goes>
- Spend: none | <tool, expected amount>
- Checkpoints: write `status.json` at every task: brief path, step, state, time.
- Mode: subagents
- Next: back to <sender> | on to <lane> | to the chief of staff
- Round: 1 of 3
- Report path: <lane folder>/reports/YYYY-MM-DD-<slug>.md
