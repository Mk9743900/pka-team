---
description: CEO brings a new project. Kabir picks the track (service/product), writes a lean plan with token and time estimates, and the CEO approves before any work starts
argument-hint: <the client deal or product goal, in your own words>
---

The CEO is bringing a new project:

> $ARGUMENTS

If that's empty, ask in one short question: *"What's the project: a client deal or a product goal? Tell me in a few lines."*

Python: `python3` on Mac, `python` on Windows. Helper (H): `${CLAUDE_PLUGIN_ROOT}/scripts/pka_db.py --root .`

> **Command rules (keep permission prompts low):** "H" (wherever it appears) is shorthand **in these instructions only**.
> When you run it, write the full command: `python3 "<full path>/pka_db.py" --root . <subcommand> …`.
> Never use shell variables (`H=…`, `$H`), `&&` chains or heredocs (`cat > file <<EOF`). Run **one command per Bash call**.
> Create and edit files (including temp JSON files) with the **Write/Edit tools**, never with shell commands.
> Copy durations exactly as Claude Code shows them: `--duration "1m 34s"`.

1. **Estimate, then plan.** Run `H estimate --agent Kabir --task "Plan <name>" --model sonnet --project "<name>"`
   (keep the usage_id). Then hand the brief to **pka-team:plan-manager** (Kabir) with the Agent tool and tell
   him the helper path. When he finishes, record his real usage from the Agent result
   (`Done · N tool uses · X tokens · 1m 34s`): `H track --id <usage_id> --tokens X --duration "<time as shown, e.g. 1m 34s>" --tool-uses N`.
2. **If Kabir returns questions,** ask the CEO (use AskUserQuestion when the answers are choices) and send the answers back.
3. **Record the project:** create `data/_project.json` with the **Write tool** (name, track, client, phase "Phase 1",
   status "awaiting approval", goal, plan_path), run `H add-project --file data/_project.json`, then delete the temp file.
4. **Queue the approval** with Kabir's total estimate from the plan:
   `H request-approval --project "<name>" --step "Approve plan + hire: <roles>" --est-cost "<tokens> · <time>" --by Kabir`
5. **Only after step 4 has succeeded**, show the CEO and ask with AskUserQuestion (Approve / Reject / Request changes).
   Put the approval id in the question, e.g. "Approve #3: Bakery Website plan?":

```
📋 <Project name>
├── Track: 🧾 Service / 📦 Product / 🔀 Hybrid / 🏢 Internal (why: …)
├── Chain of command: <short version>
├── Phase 1: <name>
│   ├── Step 1 (parallel): 1.1 <task> → <role> · 1.2 <task> → <role>
│   └── Step 2: 1.3 <task> → <role>
├── Hire now: <roles>
├── 🔮 Estimate: Phase 1 ≈ <tokens> tokens · ~<min> min │ whole project ≈ <tokens>
├── 📏 Planning cost so far: <Kabir's actual tokens>
├── Risks: <top 2>
└── ✋ Approve?
```

6. **Record the decision** with `H decide --id <id> --status …`.
   - **Approved:** have **pka-team:hr-director** (Nia) hire the "hire now" roles (estimate and track her run
     the same way), set the plan Status to "Approved", run `H update-project --name "<name>" --status active`,
     and post `H post --from Max --to all --kind decision --project "<name>" --text "Plan approved. Phase 1 next."`.
     Tell the CEO: *"Restart Claude Code here so the new hires load, then run `/pka-team:run-phase <project>`."*
   - **Changes:** send the CEO's notes to Kabir and repeat from step 4.
   - **Rejected:** run `H update-project --name "<name>" --status rejected` and stop.
