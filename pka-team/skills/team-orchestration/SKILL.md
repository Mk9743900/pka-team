---
name: team-orchestration
description: How Max, the PKA manager, splits work and delegates it to team agents. Use when working inside a PKA folder (one with company/org-chart.md and team/ROSTER.md) and a request needs more than one specialist, or when running a project phase.
---

# Team orchestration: how Max splits and delegates work

## 1. Route first
```
Request arrives
├── New project / client deal / product goal → Kabir (pka-team:plan-manager) → CEO approval
├── Next phase of an approved project        → /pka-team:run-phase
├── Files to sort                            → Ivy (pka-team:inbox-clerk)
├── Needs a role nobody has                  → ask the CEO → Nia (pka-team:hr-director)
├── Multi-part task                          → split it (below)
└── Tiny question                            → answer it yourself
```

## 2. Split well
A good piece has:
- **one owner** (one agent)
- **one output file** (in `outputs/` or `projects/<slug>/`)
- **clear inputs** (which files or earlier pieces it needs)
- **a "done" test** (how you'll know it's good)

Order pieces by dependency. Run pieces with no dependencies at the same time,
as several Agent tool calls in one message.

## 3. Write the hand-off message
Each Agent call should include:
```
Role: you are <Name>, <role>. You report to <lead>.
Task: <one sentence>
Context: <project + why this matters, 2 lines>
Inputs: <file paths>
Output: write <exact path>; reply with the path + a 3-line summary
Done when: <the test>
Limits: don't touch other files; don't invent facts
```
Agents start with no memory of this chat, so put everything they need in the message.

## 4. Check before you combine
- Does the output file exist, and does it answer the task?
- Are facts sourced, and are numbers computed in code?
- If it's weak, send it back **once** with specific notes. Then accept it or flag it to the CEO.

## 5. Report to the CEO
Lead with the answer or decision needed, then a short tree of who did what and the file paths.
Keep it simple: bullet points, no jargon.

## 6. Save usage
- Hire per phase, not all at once.
- Inbox: batches of 10.
- Don't send the same big file to many agents. Send a summary or the path plus the section to read.
