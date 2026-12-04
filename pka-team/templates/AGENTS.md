# AGENTS.md: operating instructions for any AI coding agent

This folder is a CEO office run by AI agents. It was built for Claude Code, but **nothing here is
locked to one tool**. Codex, Antigravity, Gemini CLI, Cursor or any other agent can run it with
this file. (Codex reads `AGENTS.md` automatically. If your tool looks for another name, such as
`GEMINI.md`, copy this file to that name.)

## Who is who
- The **owner is the CEO** of an IT company with a service business and a product business.
  Read `company/ceo-profile.md` and `company/org-chart.md` first.
- **Team roles** are plain Markdown job descriptions in `.claude/agents/*.md`, plus the role
  catalog in `company/org-chart.md`. If your tool has no subagents, **act as each role in turn**:
  read that role's file, do its task, write its output file, then switch to the next role.
- `team/ROSTER.md` lists who is hired.

## Where things are
| Path | What |
|------|------|
| `projects/<slug>/plan.md` | each project's plan: track, chain of command, phases, tasks, owners |
| `projects/<slug>/HANDOVER.md` | current state of a project, if it was handed over |
| `data/pka.db` | SQLite: items, contacts, projects, journal, log, messages, approvals |
| `scripts/pka_db.py` or the plugin's copy | helper CLI for the database (Python 3, standard library only) |
| `library/` · `inbox/` · `outputs/` | sorted files · new files · finished work |

## Rules every agent follows
1. **The CEO approves every step.** Before starting a step, record it:
   `python pka_db.py --root . request-approval --project "<name>" --step "<what>" --est-cost "<runs/model>"`
   Then stop and wait until the CEO approves it (`decide --id N --status approved`).
2. **Talk on the team channel**, not in long files:
   `post --from <Role> --to <Role|Max|CEO|all> --kind update|question|blocker|handoff|review|decision --text "<≤2 lines>" --project "<name>"`
   Read only your own new mail: `messages --to <Role> --unread --short`
3. **Be lean:** pass file paths instead of pasting whole files, keep reports under 10 lines,
   allow one revision round at most, and use the cheapest capable model.
4. Never delete the CEO's files. Never invent facts. Keep company data in this folder.
