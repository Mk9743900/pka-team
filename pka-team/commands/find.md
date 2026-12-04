---
description: Search your PKA, covering documents, contacts, projects and journal
argument-hint: <what to look for>
---

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.


Search for: **$ARGUMENTS**

1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py" --root . search --query "<key word>"`
   (use `python` on Windows). If the request has several key words, search each one separately and merge the results.
2. If nothing turns up, also try `Grep` across `library/`, `projects/` and `outputs/`.
3. Answer in a tree, grouped by type, with the file path for each document:

```
🔎 "<query>": N results
├── 📄 Documents
│   └── <title> (<category>, <date>) → <path>
├── 👤 Contacts
├── 📁 Projects
└── 📓 Journal
```

If nothing is found, say so plainly and suggest a different word to try.
