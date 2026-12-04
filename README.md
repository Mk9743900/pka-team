# pka-team: your CEO office in a folder

A Claude Code plugin that turns an empty folder into a **Personal Knowledge Assistant**:

- 👑 You are the **CEO**. You bring projects.
- 🧭 **Kabir (Plan Manager)** decides whether it's a 🧾 **service** (client) or 📦 **product** project,
  writes the plan and decides which roles are needed.
- 🧑‍💼 **Max (Manager)** runs the plan, has **Nia (HR)** hire agents phase by phase, hands out tasks
  and reports back to you at every phase gate.
- 📥 **Ivy (Inbox clerk)** sorts any file you drop in `inbox/` into `library/` and indexes it in SQLite.
- ✋ **CEO approval desk:** every step, hire and handover waits for your approval.
- 💬 **Team channel:** agents post short updates, questions, blockers and hand-offs to each other.
- 🪙 **Token & time tracker:** every agent run is estimated before it starts and measured after it ends,
  and the estimates learn from each agent's history.
- 📦 **Handover:** zip any project so another company, or Codex / Antigravity / Gemini, can continue it.
- ⚡ **Lean by design:** cheap models for routine work, parallel steps, short messages, one revision round at most.
- 🖥️ A `dashboard.html` you open in a browser shows everything.

It works on **macOS and Windows**. The only thing it needs is **Python 3** (nothing to `pip install`).

---

## 1. Install (one time per computer)

**Easiest:** run the setup script. It checks Git, Python and Claude Code, then installs the plugin.
See **[SETUP.md](SETUP.md)** for step-by-step Mac 🍎 and Windows 🪟 instructions.

**Manual:** inside Claude Code, type:
```
/plugin marketplace add Mk9743900/pka-team
/plugin install pka-team@pka-marketplace
```
Then restart Claude Code. Type `/pka-team:` and you should see the commands.

---

## Updating

Run the setup script again, or in a normal Terminal:
```
claude plugin marketplace update pka-marketplace
claude plugin update pka-team@pka-marketplace
```
Then restart Claude Code in your PKA folder and run `/pka-team:setup` once. It only adds what's new and never
overwrites your files.

---

## 2. Create your CEO office

```
mkdir PKA        (any name you like)
cd PKA
claude
/pka-team:setup
```
Then fill in `company/ceo-profile.md` and **restart Claude Code in that folder**.

---

## 3. Daily use

| You type | What happens |
|----------|--------------|
| `/pka-team:new-project <client deal or product goal>` | Kabir picks the track, writes the plan → you approve → Nia hires Phase 1 roles |
| `/pka-team:run-phase <project>` | Max runs the next phase down the chain and reports at the gate |
| `/pka-team:status` | CEO briefing: pending approvals, project progress, new messages |
| `/pka-team:approvals` | Approve / reject / request changes on waiting steps |
| `/pka-team:tokens` | Tokens and time per agent and project, plus estimate accuracy |
| `/pka-team:handover <project>` | Package a project for another company or AI tool |
| `/pka-team:delegate <task>` | Small multi-part task, split across the team |
| `/pka-team:hire <role>` | Hire any agent (catalog roles: PM, BA, Architect, Tech Lead, QA, DevOps…) |
| `/pka-team:inbox` | Sort and index files in `inbox/` (10 at a time) |
| `/pka-team:find <words>` | Search documents, contacts, projects, journal |
| `/pka-team:team` | Show your org chart |
| `/pka-team:dashboard` | Rebuild and open the dashboard |

You can also just talk normally ("Max, plan the new client app for XYZ"). The rulebook in
`CLAUDE.md` tells Max what to do.

---

## 4. Using it on both Mac and Windows

Put the **PKA folder** in a synced place (Google Drive, OneDrive or Dropbox), install the plugin on
both machines, and open Claude Code in that folder on either one.
⚠️ Don't run Claude Code on both machines at the same time on the same folder, because the database
file can get corrupted if both write at once.

---

## 5. Good to know

- **Agents are plain text files** in `.claude/agents/`. Open one and edit it like a job description.
- **New hires need a restart** of Claude Code (or `/agents`) before they can be used.
- **Token numbers:** agents can't measure themselves while they run. Max copies the real numbers that
  Claude Code shows when each agent finishes (`Done · N tool uses · X tokens · Ys`) into the tracker.
- **Switching AI tools:** `AGENTS.md` in your PKA folder lets Codex, Antigravity or Gemini run the same office.
  The database helper is plain Python, so it works with any tool.
- **Only Max can call agents** (a Claude Code rule). The chain of command in each plan tells Max
  the order of hand-offs and reviews.
- **Usage:** hiring per phase and sorting the inbox in batches keeps your Claude usage low.
- Your data never leaves the folder unless you ask for something that needs the web.
