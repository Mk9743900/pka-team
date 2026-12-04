---
description: Hire a new specialist agent for your team. Describe the role, e.g. "a QA engineer" or "a YouTube scriptwriter"
argument-hint: <describe the role you need>
---

The CEO wants to hire a new team member: **$ARGUMENTS**

If `$ARGUMENTS` is empty, ask the CEO what role they need in one short question, then continue.

**Approval + tokens (always):** H = `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root .` (`python` on Windows).
Before running agents: `H estimate` for each agent run → `H request-approval --step "<what>" --est-cost "≈<tokens> · ~<min> min"`
→ ask the CEO with AskUserQuestion → `H decide`. Run only if it's approved.
After each agent run: `H track --id <usage_id> --tokens X --minutes Ys --tool-uses N`, using the numbers from the Agent result line.

Hand this job to the **pka-team:hr-director** agent (Nia) using the Agent tool. Give her:
- the role description above
- the instruction to check `team/ROSTER.md`, `.claude/agents/` and the role catalog in
  `company/org-chart.md` first, so she doesn't hire a duplicate and so catalog roles match the hierarchy

When she's done, show the CEO:

```
👤 New hire: <Name> (<role>)
├── Tier:      <tier from the org chart>
├── Reports to: <lead role>
├── File:      .claude/agents/<file>.md
├── Tools:     <tools>
├── Model:     <haiku|sonnet>
└── Use for:   <one line>
```

Then remind them: **restart Claude Code in this folder** (or run `/agents`) to make the new member available.
Finally, log the hire:
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . log --agent "Nia" --task "Hired <Name> (<role>)"`
(use `python` on Windows).
