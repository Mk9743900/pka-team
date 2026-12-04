---
description: Give Max a task that isn't a full project. He splits it into pieces and assigns each piece to the right team member
argument-hint: <the task>
---

The CEO's task: **$ARGUMENTS**

If that's empty, ask what the task is in one short question.

Use the **team-orchestration** skill. In short:

1. **Is this a real project** (a client deal, product feature, multi-week work)? Then say so and suggest
   `/pka-team:new-project` instead. Kabir should plan it.
2. **Split** the task into 2–5 pieces, each with one owner and one output file in `outputs/`.
3. **Pick owners** from `team/ROSTER.md` and `.claude/agents/`. If no one fits a piece, ask the CEO
   whether to hire (`/pka-team:hire`) or let Max do that piece himself.
**Approval + tokens (always):** H = `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root .` (`python` on Windows).

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.
Before running agents: `H estimate` for each agent run → `H request-approval --step "<what>" --est-cost "≈<tokens> · ~<min> min"`
→ ask the CEO with AskUserQuestion → `H decide`. Run only if it's approved.
After each agent run: `H track --id <usage_id> --tokens X --duration "<time as shown, e.g. 1m 34s>" --tool-uses N`, using the numbers from the Agent result line.

4. **Show the plan** as a tree with the estimate, and get approval:

```
Task: <task>
├── Ravi (researcher) → <piece> → outputs/<file>
├── Dev (analyst)     → <piece> → outputs/<file>
└── Max (me)          → combine + check
```

5. After approval, run independent pieces **in parallel**, check each result, and combine them into one answer.
6. Log each piece: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . log --agent "<Name>" --task "<piece>"`
   (use `python` on Windows).
7. Give the CEO the combined answer first, then the file paths.
