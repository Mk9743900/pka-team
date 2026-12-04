---
description: Process files dropped in inbox/. Ivy reads them, sorts them into library/<category>/ and indexes them in the database
argument-hint: [batch size, default 10]
---

Process the inbox. Batch size: **$ARGUMENTS** (use 10 if empty or not a number).

1. Count the files waiting in `inbox/` (ignore `_failed/` and hidden files).
   If there are none, tell the CEO the inbox is empty and stop.
2. If more than the batch size are waiting, say so: *"N files waiting, so I'll do the first <batch> now
   to save your Claude usage. Run /pka-team:inbox again for the next batch."*
**Approval + tokens (always):** H = `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root .` (`python` on Windows).

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.
Before running agents: `H estimate` for each agent run → `H request-approval --step "<what>" --est-cost "≈<tokens> · ~<min> min"`
→ ask the CEO with AskUserQuestion → `H decide`. Run only if it's approved.
After each agent run: `H track --id <usage_id> --tokens X --duration "<time as shown, e.g. 1m 34s>" --tool-uses N`, using the numbers from the Agent result line.

3. Hand the job to the **pka-team:inbox-clerk** agent (Ivy) using the Agent tool. Tell her:
   - the scripts path: `${CLAUDE_PLUGIN_ROOT}/scripts`
   - the batch size
   - which Python command works here (`python3` on Mac, `python` on Windows; test with `--version`)
   For big batches (more than 15), split them across 2–3 Ivy agents running in parallel, each with
   its own list of file names and its own temp file (`data/_batch1.json`, `data/_batch2.json`, …).
4. Show the CEO Ivy's tree summary, then refresh the dashboard:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . dashboard`
