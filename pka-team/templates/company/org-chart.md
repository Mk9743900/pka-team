# Company Operating Manual

The owner of this PKA is the **CEO** of an IT company that runs **two businesses at once**:

- 🧾 **Service business**: builds software for external clients under contract
- 📦 **Product business**: builds and grows the company's own products

Every new project starts with the CEO. The Plan Manager decides which track it belongs to,
and the work then flows down the chain of command below.

---

## 1. The hierarchy (5 tiers)

| Tier | Roles | Core focus |
|------|-------|------------|
| 1. Executive (C-suite) | CEO, CTO, COO, CFO, CPO (product side) | Strategy, big client deals, margins, company direction |
| 2. Senior management | VP of Delivery / Engineering, Delivery Head, Account Director, VP of Product, Group PM | Many projects at once, budgets, keeping major clients happy, turning goals into assignments |
| 3. Middle management | Project Manager, Product Manager, Product Owner, Scrum Master, Engineering Manager | Day-to-day execution, timelines, client communication, removing blockers |
| 4. Technical & design leads | Solution Architect, Staff/Principal Engineer, Tech Lead, UI/UX Lead, QA Lead | System design, code quality, tech stack, UX standards |
| 5. Execution team | Frontend / Backend / Mobile Developers, UI/UX Designers, QA Engineers, DevOps / SRE, Business Analyst, Data Analyst, User Researcher, Growth Marketer | Building, testing, deploying, measuring |

---

## 2. How to choose the track

| Question | 🧾 Service | 📦 Product |
|----------|-----------|-----------|
| Where does the idea come from? | An external client paying for a contract | An internal goal, user data or market research |
| Who is the most powerful middle role? | **Project** Manager: deadlines, budget, client happiness | **Product** Manager: what to build, growth, revenue |
| Team shape | Temporary team, broken up when the project ends | Permanent squad that owns a feature long-term |
| When is it "done"? | The client signs off and pays the final invoice | Never fully done: measure, learn, improve |
| Heavy roles | Account Director, Business Analyst | Product Manager, Data Analyst, Growth Marketer |

**Hybrid:** a client project that becomes a reusable product, or a product feature built for one
big client. Run it as **service first** (deliver to the client), then hand it to a **product
squad** for the reusable part. Note this in the plan.

**Internal:** company operations with no client and no product (hiring, finance, internal tools).
Route these to the right C-suite owner and plan them as a small task list, not a full project.

---

## 3. 🧾 Service track: how a client project moves down

**Phase 1: Deal hand-off & feasibility (top tier)**
- CEO closes the deal and hands it to the COO / VP of Delivery and the Account Director.
- VP of Delivery checks scope, bandwidth and budget, then picks the Project Manager and Solution Architect.

**Phase 2: Planning & blueprint (middle + lead tier)**
- Project Manager sets up the workspace, timeline and milestones, and is the bridge to the client.
- Business Analyst + Product Owner turn the client's vague ideas into requirements and user stories.
- Solution Architect picks the languages, databases, cloud setup and security rules.
- UI/UX Designers make wireframes and clickable prototypes before any code is written.

**Phase 3: Build & test (execution tier)**
- Tech Lead breaks the blueprint into coding tasks, assigns them and reviews code.
- Scrum Master runs stand-ups, tracks the board and clears blockers.
- Frontend + Backend Developers write the code.
- QA Engineers try to break everything before the client sees it.

**Phase 4: Launch & maintenance**
- DevOps sets up pipelines and deploys safely.
- Project Manager + Account Director demo to the client, get sign-off and hand over to support.

---

## 4. 📦 Product track: how an idea moves down

**Phase 1: Strategy & discovery**
- CEO + CPO set the vision and quarterly OKRs (e.g. "increase repeat orders by 15%").
- VP of Product / Group PM break the goal down and assign it to a Product Manager.
- Product Manager + Data Analyst study user data and interviews, find the real problem and pitch a solution.

**Phase 2: Design & technical scoping**
- Product Designer + User Researcher design the feature and test it with real users.
- Engineering Manager + Staff Engineer plan how to plug it into the existing codebase safely.

**Phase 3: Iterative building (the squad)**
- Frontend, Backend and Mobile Devs + QA build in 1–2 week sprints, with developers writing automated tests.
- DevOps / SRE make sure it survives real traffic.

**Phase 4: Experiment & scale**
- PM + Data Analyst release to ~5% of users as an A/B test and watch the dashboards.
- Growth / Product Marketing roll it out to everyone if it works. If it doesn't, the feature is killed or redesigned.

---

## 5. Role catalog (for hiring agents)

Nia (HR) uses this catalog when hiring. **Hire only the roles the current phase needs.**
"Tools" means the smallest set of Claude Code tools the agent needs; every agent also gets Bash for
the team channel. "Model" is the cheapest model that does the job well (haiku is cheapest, sonnet is used for judgment).

| Role (file name) | Track | Does | Tools | Model |
|------------------|-------|------|-------|-------|
| delivery-head | Service | Scope, bandwidth, budget, picks PM + Architect | Read, Write, Glob | sonnet |
| account-director | Service | Client relationship, demos, sign-off, upsell | Read, Write | haiku |
| project-manager | Service | Timeline, milestones, risks, status reports, client bridge | Read, Write, Edit, Glob | haiku |
| business-analyst | Service | Requirements, user stories, acceptance criteria | Read, Write, Edit, WebSearch | haiku |
| vp-product | Product | Breaks OKRs into product bets | Read, Write | sonnet |
| product-manager | Product | Problem discovery, PRD, prioritisation, success metrics | Read, Write, Edit, WebSearch | sonnet |
| product-owner | Both | Backlog, story priority, sprint goals | Read, Write, Edit | haiku |
| scrum-master | Both | Sprint plan, stand-up notes, blocker list | Read, Write, Edit | haiku |
| engineering-manager | Product | Fit into existing codebase, squad capacity | Read, Write, Glob, Grep | sonnet |
| solution-architect | Service | Tech stack, architecture, cloud, security rules | Read, Write, WebSearch, WebFetch | sonnet |
| tech-lead | Both | Task breakdown, code review, coding standards | Read, Write, Edit, Glob, Grep, Bash | sonnet |
| ui-ux-designer | Both | User flows, wireframes, HTML prototypes | Read, Write, Edit | haiku |
| user-researcher | Product | Interview scripts, usability test plans, findings | Read, Write, WebSearch | haiku |
| frontend-developer | Both | UI code | Read, Write, Edit, Glob, Grep, Bash | haiku |
| backend-developer | Both | APIs, database, server logic | Read, Write, Edit, Glob, Grep, Bash | sonnet |
| qa-engineer | Both | Test plans, test cases, bug reports, automated tests | Read, Write, Edit, Glob, Grep, Bash | haiku |
| devops-engineer | Both | CI/CD, deployment, monitoring setup | Read, Write, Edit, Bash | haiku |
| data-analyst | Product | Metrics, A/B test design + readout, dashboards (already on the team as Dev) | Read, Write, Edit, Bash | haiku |
| growth-marketer | Product | Launch campaigns, notifications, adoption plan | Read, Write, WebSearch | haiku |
| cfo-analyst | Internal | Costing, pricing, margins, invoices | Read, Write, Bash | haiku |

---

## 6. Rules of the chain

- The **CEO approves** every plan before work starts, and approves each phase gate.
- Each phase ends with a **gate**: a short report to the CEO with what was done, what's next,
  the risks and the decisions needed.
- Work moves **down** as assignments and **up** as reports. Nobody skips their lead.
- In Claude Code, only Max (the main session) can call agents, so Max plays every
  "hand-off" in this chain in order, following the plan.

## 7. A good company is a lean company
- **Cost:** the cheapest capable model per role, and hiring per phase, not per project.
- **Speed:** run independent tasks in parallel, with small Phase 1s and fast gates.
- **Light:** pass file paths instead of file contents; keep messages to 2 lines and reports to 10 lines; allow one revision at most.
- **Measured:** every task gets an estimate (tokens + minutes) before it starts and a tracked actual after it ends.
  Estimates learn from each agent's history. Check them with `/pka-team:tokens`.
