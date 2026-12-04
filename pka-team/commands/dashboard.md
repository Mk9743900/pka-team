---
description: Rebuild dashboard.html, your own browser view of projects, documents, team and activity
---

1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . dashboard` (use `python` on Windows).
2. Run `pka_db.py --root . stats` and show the CEO a short summary tree
   (documents, service vs product projects, team size, files waiting in the inbox).
3. Tell them how to open the dashboard:
   - Mac: `open dashboard.html`
   - Windows: `start dashboard.html`
   Offer to run that command for them.
