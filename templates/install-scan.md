# Brief: scan <tool> before we install it

- From: <cos-name>
- To: the `scanner` subagent of the chief of staff (`.claude/agents/scanner.md`, tools Read, Grep, Glob and Write only: no connectors, no shell, no web), since it reads outside prompts
- Goal: decide whether and how we install <tool>.
- Objective: <what <user-name> wants the tool for, and what agents-os needs from it>
- Source: <where it comes from, who publishes it, version>
- Done when: the report gives one verdict (use as is, take only the parts we need, scope it, or reject), the reason, and the exact install steps if any.
- Tasks:
  1. Read the code and every prompt the tool carries (skills, tool descriptions, docs it loads). Check: each file is listed as read.
  2. Look for hidden instructions, data sent to unknown hosts, secrets read from disk, code fetched at run time without a pinned version, and access wider than the objective needs. Check: each risk found has file, line and severity.
  3. Map the tool's parts to the objective. Check: each part is marked needed or not needed.
  4. Propose the smallest safe install: a pinned version, only the parts we need, narrow scopes. Check: the steps name the version and every file or setting touched.
- Tier: `make` for reading code and prompts; `check / outward` for the verdict.
- Review level: <user-name> (installs can't always be undone).
- Spend: none.
- Next: to the chief of staff, who installs only after <user-name>'s OK.
- Report path: `<cos-folder>/work/scans/YYYY-MM-DD-scan-<tool>.md`
