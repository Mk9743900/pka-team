---
description: Run the next phase of an approved project step by step. The CEO approves each step, agents report on the team channel, and the phase ends at a CEO gate
argument-hint: <project name or slug>
---

Run the next phase of the project: **$ARGUMENTS**

If that's empty, list the projects in `projects/` with their status and ask the CEO which one.

Python: `python3` on Mac, `python` on Windows. Helper (H): `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py --root .`

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.
Follow the **lean rules** in CLAUDE.md the whole time.

## 0. Prepare
1. Read `projects/<slug>/plan.md` (only the plan, not the output files). Find the first phase not marked done.
   If the plan isn't approved, stop and point the CEO to `/pka-team:new-project`.
2. Read your mail: `H messages --to Max --unread --short --project "<name>"`.
   Handle any blockers or CEO decisions first.
3. Check that every task owner in this phase exists in `.claude/agents/`. If anyone is missing, request
   approval to hire them, have **pka-team:hr-director** hire them after approval, tell the CEO to restart
   Claude Code, and stop.

## 1. Group the phase into steps
A **step** is a set of tasks that can run at the same time (they have no unfinished dependencies).
Step 1 holds all tasks with no dependencies, step 2 the tasks that depend only on step 1, and so on.

## 2. For each step: approve → run → review → report
**a. Estimate**, once per task in the step (each agent's model is in its file's frontmatter):
```
H estimate --agent "<Name>" --task "<id title>" --model <haiku|sonnet> --project "<name>" --inputs <input file paths>
```
Keep each `usage_id`. Add the estimates up for the step.

**b. Ask for approval** (the CEO approves every step):
```
H request-approval --project "<name>" --step "<Phase X> step <n>: <task ids + titles>" --details "<owners → outputs>" --est-cost "≈<sum> tokens · ~<max minutes> min"
```
Only after that row exists, ask the CEO with **AskUserQuestion** (Approve / Reject / Request changes), quoting its id (#N),
record it with `H decide --id <id> --status …`, and only continue if it's approved.
If the CEO isn't answering, stop here. The request stays in the queue for `/pka-team:approvals`.

**c. Run** each task with the Agent tool, all tasks of the step **in one message (parallel)**.
Each hand-off message contains only the task row, the plan path, the **paths** of its input files, the output
path, and this line: *"When done, post a ≤2-line handoff to Max on the team channel and reply in ≤10 lines."*

**d. Review:** if the task's lead role is hired (e.g. Tech Lead for developers, PM for BA), have the lead
review **only the output file** and post a `review` message. Allow one revision at most, then accept it or flag it.

**e. Track** every agent run (task and review runs) from the Agent tool result line
`Done (N tool uses · X tokens · 1m 34s)`:
`H track --id <usage_id> --tokens X --duration "<time as shown, e.g. 1m 34s>" --tool-uses N`
(for review or revision runs that had no estimate: `H track --agent "<Name>" --task "review <id>" --tokens X --duration "<time as shown, e.g. 1m 34s>" --project "<name>"`).

**f. Record:** tick the tasks in plan.md, and run `H log --agent "<Name>" --task "<id title>" --project "<name>"` for each.

## 3. Phase gate
When all steps are done:
- `H update-project --name "<name>" --phase "<next phase>" --status "awaiting gate"`
- `H request-approval --project "<name>" --step "GATE: finish <phase>, start <next phase>" --details "<hires needed>"`
- `H post --from Max --to CEO --kind update --project "<name>" --text "<phase> done. Gate waiting."`
- Show the CEO:

```
🚦 Gate: <Project>, <Phase> done
├── ✅ Done: <task → output file>
├── 💬 Issues raised on the channel: <blockers/questions, or "none">
├── 🪙 Tokens: used <actual> vs estimated <est> (accuracy <x>%) · time <min> min
│   └── top spender: <agent> <tokens>   (from `H usage-report --project "<name>"`)
├── ➡️ Next phase: <name> (hire: <roles>)
└── ✋ Approve the gate? (/pka-team:approvals)
```

Stop. Never start the next phase without an approved gate. Finally, refresh the dashboard: `H dashboard`.
