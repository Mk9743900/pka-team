---
description: Token and time report showing what each agent and project used, how good the estimates were, and what's still planned
argument-hint: [project name, optional]
---

Token and time report. Project filter: **$ARGUMENTS** (all if empty).

Python: `python3` on Mac, `python` on Windows. Helper (H): `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py --root .`

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.
Run only these two commands (add `--project "<name>"` if a filter was given):
1. `H usage-report --by agent`
2. `H usage-report --by project`

Show it in this shape, under 20 lines:

```
🪙 Tokens & time: <filter or "all projects">
├── Total used: <tokens> tokens · <minutes> min
├── Still planned (estimated): <tokens> · <minutes> min
├── By agent
│   ├── <agent>: <tokens> · <tasks> tasks · estimate accuracy <x>%
│   └── …
└── By project
    └── <project>: <tokens> · <minutes> min
```

Then give **one** money-saving tip, based on the numbers, for example: the agent using the most tokens per task
could use a cheaper model or smaller inputs, or an estimate accuracy under 60% means more history is needed.
