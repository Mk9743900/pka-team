---
description: CEO approval desk. Approve, reject or request changes on every pending step
argument-hint: [project name, optional]
---

Open the CEO approval desk. Project filter: **$ARGUMENTS** (all if empty).

Python: `python3` on Mac, `python` on Windows. Helper: `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py --root .`

1. Run `approvals --status pending` (with `--project` if a filter was given).
   If nothing is pending, say "Nothing waiting for you ✅" and stop.
2. Present the pending items with **AskUserQuestion**, up to 4 per round, one question each:
   - question: `#<id> <project>: <step>` plus `details` and `est_cost` in one line
   - options: **Approve** · **Reject** · **Request changes**
   If there are more than 4, do further rounds.
3. For each answer, run `decide --id <id> --status approved|rejected|changes`.
   For "Request changes", ask the CEO what to change (one short question), then save it with `--note`.
4. Tell the team: for each decision, run
   `post --from CEO --to Max --kind decision --project "<project>" --text "#<id> <status>: <note>"`
5. Show the result as a tree (✅ approved / ❌ rejected / ✏️ changes). If any approved step belongs to
   a running project, offer to continue: *"Continue with /pka-team:run-phase <project>?"*
