---
description: Package a project so another company, team or AI tool (Codex, Antigravity, Gemini…) can take it over
argument-hint: <project name or slug> [to whom]
---

Hand over the project: **$ARGUMENTS**

If that's empty, list the folders in `projects/` and ask which one, and who it's going to.

Python: `python3` on Mac, `python` on Windows. Helper: `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py`.

1. **Ask the CEO to approve** the handover itself (it's a big decision):
   `request-approval --project "<name>" --step "Hand over <project> to <who>" --by Max`
   Ask with AskUserQuestion (Approve / Reject). Record the answer with `decide`. Stop if rejected.
2. **Collect the state cheaply**, without re-reading every output file:
   - `projects/<slug>/plan.md` (ticked vs open tasks)
   - `messages --project "<name>" --short --limit 40`
   - `approvals --project "<name>" --status all`
   - the list of file names in `projects/<slug>/`
3. **Write `projects/<slug>/HANDOVER.md`** from `${CLAUDE_PLUGIN_ROOT}/templates/HANDOVER.md`.
   Fill every section from what you collected. Keep it to about 1–2 pages. Never put passwords,
   API keys or ID/account numbers in it.
4. **Make sure `AGENTS.md` exists** in the PKA root (copy `${CLAUDE_PLUGIN_ROOT}/templates/AGENTS.md` if missing).
5. **Build the package:**
   `<python> "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . export-project --slug <slug> --name "<name>"`
6. **Update the records:**
   - `update-project --name "<name>" --status "handed over" --notes "To <who> on <date>"`
   - `post --from Max --to all --kind decision --project "<name>" --text "Project handed over to <who>. Stop work."`
7. **Tell the CEO:**

```
📦 Handover ready: <project>
├── Package: handover/<slug>-handover-<date>.zip
├── Contains: plan, HANDOVER.md, AGENTS.md, roles, history, outputs, helper script
├── To continue in Codex / Antigravity / Gemini:
│   unzip → open the folder → "Read AGENTS.md, HANDOVER.md, plan.md and continue from Next step"
└── ⚠️ Credentials are NOT included. Share them separately.
```
