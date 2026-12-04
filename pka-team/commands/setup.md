---
description: Turn the current (empty) folder into your CEO office and Personal Knowledge Assistant, with folders, database, company manual and starter team
---

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.


Set up a Personal Knowledge Assistant in the **current working directory**.

The plugin's files are in: `${CLAUDE_PLUGIN_ROOT}`

Do these steps in order and tell the CEO what you're doing in one short line per step:

1. **Check the folder.** If it already has a `CLAUDE.md` or `data/pka.db`, don't overwrite anything.
   Say the PKA already exists, and only add whatever is missing.
2. **Find Python.** Run `python3 --version`. If that fails, run `python --version` (Windows).
   Remember which one works and use it from here on (as a plain word in each command, not a shell variable). If neither works, stop and tell the CEO
   to install Python from python.org (on Windows, tick "Add python.exe to PATH").
3. **Create folders and the database:**
   `<python> "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . init`
4. **Copy the templates** (skip any file that already exists):
   - `${CLAUDE_PLUGIN_ROOT}/templates/CLAUDE.md` → `./CLAUDE.md`
   - `${CLAUDE_PLUGIN_ROOT}/templates/ROSTER.md` → `./team/ROSTER.md`
   - `${CLAUDE_PLUGIN_ROOT}/templates/company/org-chart.md` → `./company/org-chart.md`
   - `${CLAUDE_PLUGIN_ROOT}/templates/company/ceo-profile.md` → `./company/ceo-profile.md`
   - `${CLAUDE_PLUGIN_ROOT}/templates/AGENTS.md` → `./AGENTS.md` (lets Codex / Antigravity / Gemini run this office too)
   In the copied CLAUDE.md, replace every `<plugin>` with the real value of `${CLAUDE_PLUGIN_ROOT}`
   and `python3` with whichever Python command works on this machine.
5. **Add the starter team.** Copy every file in `${CLAUDE_PLUGIN_ROOT}/templates/agents/` into
   `./.claude/agents/`, skipping any that already exist.
6. **Quiet the permission prompts for the helper (safe, scoped):** create or merge `./.claude/settings.json`
   with the **Write/Edit tool**, so it contains these allow rules (keep any rules that are already there):
   ```json
   { "permissions": { "allow": [
       "Bash(python3 *pka-team*/scripts/pka_db.py *)",
       "Bash(python *pka-team*\\scripts\\pka_db.py *)",
       "Bash(python *pka-team*/scripts/pka_db.py *)"
   ] } }
   ```
   They only allow the plugin's own database helper, nothing else.
7. **Upgrade an older PKA:** if `./CLAUDE.md` exists but has no `## Command rules` section, copy that section
   (and the updated "✋ 1. CEO approval desk" paragraph) from `${CLAUDE_PLUGIN_ROOT}/templates/CLAUDE.md` into it,
   with `<plugin>` replaced by `${CLAUDE_PLUGIN_ROOT}`. Leave the CEO's own edits untouched.
8. **Build the first dashboard:**
   `<python> "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . dashboard`
9. **Finish** by showing the CEO this tree and the next steps:

```
✅ Your CEO office is ready
├── 🏢 company/       ← org chart + your CEO profile (fill this in!)
├── 📁 projects/      ← one folder per project, each with its plan
├── 📥 inbox/         ← drop files here, then run /pka-team:inbox
├── 📚 library/       ← sorted files appear here
├── 🗄️ data/pka.db    ← your database
├── 👥 team/          ← Kabir (plans), Max (runs), Nia, Ivy, Ravi, Dev, Wren
├── 📦 handover/      ← project handover packages
└── 🖥️ dashboard.html ← approvals, channel, tokens, projects, all in your browser
```

Next steps:
1. **Fill in `company/ceo-profile.md`** (company name, services, products, stack). Kabir plans better with it.
2. **Restart Claude Code in this folder** so the starter team loads.
3. Start your first project: `/pka-team:new-project <describe the client deal or product goal>`
4. Daily: `/pka-team:status` for your briefing, `/pka-team:approvals` to decide, `/pka-team:tokens` for costs.
