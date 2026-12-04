---
description: CEO briefing covering pending approvals, project progress and new team messages, all on one screen
argument-hint: [project name, optional]
---

Give the CEO a short briefing. Project filter: **$ARGUMENTS** (all projects if empty).

Python: `python3` on Mac, `python` on Windows. Helper: `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py --root .`
Run these 3 commands only (they're cheap), with no file reading:

1. `approvals --status pending` (add `--project` if a filter was given)
2. `list --table projects --limit 20`
3. `messages --to CEO --unread --short`

Show the briefing in exactly this shape, keeping it under 25 lines:

```
📊 CEO briefing: <date>
├── ✋ Waiting for you (<n>)
│   ├── #<id> <project>: <step> (est: <cost>)
│   └── …
├── 📁 Projects
│   ├── 🧾 <name>: <phase>, <status>
│   └── 📦 <name>: <phase>, <status>
└── 💬 New messages for you (<n>)
    └── <from>: <text>
```

If there are pending approvals, finish by asking: *"Want to decide them now? Run /pka-team:approvals."*
