---
description: Rebuild dashboard.html, your own browser view of projects, documents, team and activity
---

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.


1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . dashboard` (use `python` on Windows).
2. Run `pka_db.py --root . stats` and show the CEO a short summary tree
   (documents, service vs product projects, team size, files waiting in the inbox).
3. Tell them how to open the dashboard:
   - Mac: `open dashboard.html`
   - Windows: `start dashboard.html`
   Offer to run that command for them.
