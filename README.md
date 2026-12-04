<p align="center">
  <img src="https://img.shields.io/badge/version-3.0.0-blue?style=flat-square" alt="Version" />
  <img src="https://img.shields.io/badge/license-GPL--3.0-blue?style=flat-square" alt="License: GPL-3.0" />
  <img src="https://img.shields.io/github/actions/workflow/status/BojanKocijan/bk-charterline/markdown-lint.yml?branch=main&style=flat-square&label=lint" alt="CI" />
  <img src="https://img.shields.io/badge/claude_code-plugin-blueviolet?style=flat-square" alt="Claude Code Plugin" />
  <img src="https://img.shields.io/badge/laws-40-orange?style=flat-square" alt="40 Laws" />
  <a href="https://ko-fi.com/bojaforjelena"><img src="https://img.shields.io/badge/buy_her_a_coffee-Ko--fi-6f4e37?style=flat-square&logo=kofi" alt="Buy her a coffee on Ko-fi" /></a>
</p>

# BK Charterline

<p align="center">
  <img src="docs/features/issue-120/dashboard-overview.png" alt="My BK Charterline overview: hook blocks, permission prompts and pull requests within 400 lines, then the tools Claude can reach in four severity tiles (Critical, High, Low, Minimal), the latest approved calls, and charts of what the hook did" width="49%" />
  <img src="docs/features/issue-120/dashboard-tools.png" alt="My BK Charterline Tools and calls page: a card per tool under its severity with what it can do, the tools not rated yet, and every approved call with its time, severity and tool" width="49%" />
</p>
<p align="center"><em>Your private dashboard, new in v3.3.0: what the rules stopped, which tools Claude can reach and how risky each is, and which tool was used on which call. Built on your machine from your own data and never sent anywhere. Shown with example data.</em></p>

> **Renamed from Design Forge** in v3.0.0. If you installed it under the old name, type `update rules` in Claude Code: it moves your install to `~/.bk-charterline` and keeps your data. Plugin users: remove the `design-forge` plugin and add `bk-charterline`.

**The working knowledge of a UX manager, a full-stack designer and a senior developer, packaged as binding rules, skills and agents for Claude Code.**

BK Charterline is a set of binding *laws*, reusable *skills*, and shared *knowledge files* that govern every Claude Code session. It controls how Claude scaffolds projects, names branches, opens PRs, writes components, runs UX research, and hands work off to developers. Library-agnostic. Framework-agnostic. No corporate toolchain required.

It's not only for developers. BK Charterline carries the full product craft, from UX research, design critique, UX writing and Figma handoff to frontend, backend, testing and shipping, so Claude works like a senior teammate across the whole team, not just the codebase.

> Think of it as a constitution for your AI pair-programmer: announce before acting, branch + issue before code, never push to `main`, never merge for you, small atomic PRs, no inline styles, WCAG 2.2 AA, no bloated code, no hallucination.

---

## Table of contents

- [Why BK Charterline](#why-bk-charterline)
- [Your private dashboard](#your-private-dashboard)
- [A coworker with a sense of humor](#a-coworker-with-a-sense-of-humor)
- [Quick start](#quick-start)
- [Installation](#installation)
- [Architecture](#architecture)
- [Commands](#commands)
- [Working with the team](#working-with-the-team)
- [Wiring a project](#wiring-a-project)
- [Project registry](#project-registry)
- [Updating](#updating)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## Why BK Charterline

Out of the box, an AI coding assistant will happily push to `main`, invent APIs, ship 1000-line PRs, over-engineer, and forget your conventions between sessions. BK Charterline fixes that with **40 binding laws** and knowledge files that travel with you to every project.

| Problem | BK Charterline solution |
|---|---|
| Pushes directly to `main` | Branch + issue before code; PRs only; Claude never merges |
| Giant, unreviewable PRs | **Law 31** — every PR under 400 lines, one concern per PR, stacked sequences for large features |
| Over-engineered code | YAGNI enforcement, edge-case analysis upfront, verify-before-claiming |
| Forgets your conventions | 40 laws + 10 knowledge files that load on demand |
| Inconsistent components | 4-file component folders, no inline styles, TypeScript, accessibility baked in |
| No audit trail | Pre-execution announcements, Conventional Commits, living `PROJECT_KNOWLEDGE.md` |
| Stale repos | Auto branch cleanup, orphaned issue detection, README kept current with every PR |
| "Claude might forget and merge/push to `main` anyway" | **Law 32** — a `PreToolUse` hook mechanically blocks merge, push or force-push to `main`, skipped git hooks, malformed commits and secret commits, and asks you in the app before Claude changes its own guardrails (including git in the installed `~/.bk-charterline`), deletes tracked files, runs a Netlify or Vercel command that changes a site, or calls a tier 3 or 4 MCP tool |

---

## Your private dashboard

Every install builds a private dashboard of what the rules do for you: what the hook stopped, what you were asked, which tools Claude can reach and how risky each one is (Critical, High, Low, Minimal), which tool was used on which call, and how your pull requests go in each project you registered. The screenshots at the top show it with example data.

- **Where:** `~/.bk-charterline/dashboard/index.html`. Open it straight from the file; it needs no server.
- **When it's rebuilt:** on every `update rules`, after every pull request you merge and every pull of `main`, and whenever you type `my metrics`.
- **Private:** it's built on your machine from your own files and your own `gh` login. Nothing is committed or sent anywhere.

---

## A coworker with a sense of humor

BK Charterline ships an optional **Coworker** output style: the same rules and the same coding, with a knowledgeable teammate's dry sense of humor. It plays along with the rules ("I'd love to merge it, but Law 7 and I have an agreement 🙂") and teases the situation, never you.

- **On:** type `/output-style coworker` in Claude Code. In the desktop app, set `"outputStyle": "Coworker"` in `.claude/settings.local.json` or `~/.claude/settings.json`.
- **Off:** `/output-style default`. It reminds you once per session.
- **Where jokes never go:** commits, PRs, issues, release notes, docs and code comments stay plain. It goes quiet during incidents, failed deploys or red CI, and when you're frustrated.
- **Off by default.** Nothing switches it on for you, and it adds nothing to the rules' size when it's off.

---

## Quick start

```bash
curl -fsSL https://raw.githubusercontent.com/BojanKocijan/bk-charterline/main/install.sh | bash
```

Open any Claude Code session. You should see:

```
Rules loaded: BK CHARTERLINE v3.0.0
Project: <your-repo>
Persona: Frontend
GitHub: <your-username>
Ready.
```

A session-start hook does the checks behind this confirmation, so Claude prints it without running any tools first.

That's it. Every session on your machine now follows the laws and has the BK Charterline agents and skills. Check the agents with `claude agents`.

---

## Installation

### Path A — Claude Code / CLI (recommended)

The install script clones the repo to `~/.bk-charterline`, injects the rules into Claude's global memory (`~/.claude/CLAUDE.md`), registers the Law 32 hook, links the agents and skills into `~/.claude`, and installs the `charterline-update` shell function.

```bash
curl -fsSL https://raw.githubusercontent.com/BojanKocijan/bk-charterline/main/install.sh | bash
```

<details>
<summary>What the script does</summary>

1. Clones this repo to `~/.bk-charterline`
2. Adds `@~/.bk-charterline/CLAUDE.md` to `~/.claude/CLAUDE.md` (Claude's global memory)
3. Registers the Law 32 guardrail hook and the session-start hook in `~/.claude/settings.json`
4. Links each agent into `~/.claude/agents/`, each skill into `~/.claude/skills/` and each output style into `~/.claude/output-styles/` (off until you pick one). Your own files with the same name are never overwritten.
5. Installs the `charterline-update` shell function, which moves the clone to the newest release and re-runs the installer

Re-running the script is safe. Use one install method only: installing the plugin as well would list every agent and skill twice.

</details>

**Optional: Anthropic's plugins.** The team uses Anthropic's design, engineering, frontend-design and code-review plugins when they're installed ([TEAM_WORKFLOW §8](knowledge/TEAM_WORKFLOW.md#8-which-skill-for-which-job)), and works without them. To add them, in Claude Code:

```
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin install design@knowledge-work-plugins
/plugin install engineering@knowledge-work-plugins
/plugin install frontend-design@claude-plugins-official
/plugin install code-review@claude-plugins-official
```

Skip any you already have, for example through your claude.ai organization: two copies of a plugin list its skills twice. `claude-plugins-official` comes with Claude Code; if the last two commands say the marketplace is missing, add it with `/plugin marketplace add anthropics/claude-plugins-official`.

### Path B — Manual clone

```bash
git clone https://github.com/BojanKocijan/bk-charterline.git ~/.bk-charterline
```

Then add this line to `~/.claude/CLAUDE.md`:

```
@~/.bk-charterline/CLAUDE.md
```

### Path C — GitHub Copilot

Paste the contents of [`CLAUDE_LAWS.md`](./CLAUDE_LAWS.md) into your Copilot custom instructions (VS Code, JetBrains, or github.com Settings > Copilot > Custom instructions).

### Marketplace (coming soon)

The repo ships a valid plugin manifest (`.claude-plugin/plugin.json`), so a one-click install from the Claude / Cowork marketplace will be available once listed by Anthropic.

---

## Architecture

BK Charterline has three layers:

```
┌─────────────────────────────────────────────────┐
│  CLAUDE_LAWS.md — 40 binding rules              │
│  (loaded every session)                         │
├─────────────────────────────────────────────────┤
│  agents/ — 9 specialized personas               │
│  Frontend · Backend · Lead · Tester             │
│  Fullstack · Design · Research · Analyst        │
│  Incident                                       │
├─────────────────────────────────────────────────┤
│  knowledge/ — 13 binding guides                  │
│  (loaded on demand per task scope)              │
├─────────────────────────────────────────────────┤
│  skills/ — 20 reusable skill definitions        │
│  (auto-discovered by Claude Code)               │
└─────────────────────────────────────────────────┘
```

### Laws — [`CLAUDE_LAWS.md`](./CLAUDE_LAWS.md)

40 binding rules, about 23,000 tokens that every session loads (an estimate from `scripts/laws_cost.py`; the first measurement is in [#188](./docs/features/issue-188/report.md)). Key highlights:

- **Transparency** — pre-execution announcement before any change; Claude waits for explicit approval
- **Git discipline** — pull default branch, branch + issue before code, PRs only, never push to default branch, never merge
- **Small atomic PRs** — every PR under 400 lines, one concern per PR, stacked sequences for large features, squash-merge by default
- **Code quality** — 4-file component folders, no inline styles, Conventional Commits, secret scanning, PII-free mock data, WCAG 2.2 AA
- **Engineering rigor** — YAGNI, edge-case thinking, verify-before-claiming, reason-before-executing
- **Repo hygiene** — immediate branch cleanup, stale branch sweeps, orphaned issue detection, README always current
- **Human gates** — gate tier from severity, committed `intent.md` → `spec.md` → `plan.md` approvals, risk-scaled review, cap of 3 AI PRs awaiting review (Law 37)
- **AI tool risk tiers** — every MCP server, extension and plugin has a tier (1–4) and an owner; the Law 32 hook asks you in the app before a tier 3 tool's first call each session and before every tier 4 call (Law 38)
- **Demo data counts** — every feature is tested against seeded and demo rows too, not only rows Claude just created (Law 39)
- **Every language complete** — in a product with more than one language, every text ships in every language in the same PR, and translated database content is one row per language, never a column per language (Law 40)
- **Safety controls** — `arm` / `disarm` toggle; `dry run` mode; three hard-safety rails always survive (never merge, no secrets, no PII)

### Personas

Nine specialized agents compose into a single pipeline. `install.sh` links each one into `~/.claude/agents/`, so `claude agents` lists them.

| Persona | Scope | Trigger | Model |
|---|---|---|---|
| **Frontend** | UI, React, a11y, mocked data | *default* / `frontend mode` | Sonnet |
| **Backend** | APIs, auth, DB, migrations, observability, CI | `backend mode` | Opus |
| **Lead** | Orchestrates the full team pipeline | `team` / `build feature` / `fullstack mode` | Opus |
| **Tester** | Tests, axe/coverage gate, can block the PR | `tester mode` | Sonnet |
| **Fullstack** | Production code; hands big features to the Lead, builds small changes solo | `fullstack mode` | Opus |
| **Design** | Figma, design critique, UX writing, handoff | *(implied by design tasks)* | Sonnet |
| **Research** | Transcripts, JTBD, RICE/MoSCoW, deck generation | `research mode` | Sonnet |
| **Analyst** | Product analytics (Pendo, Amplitude, Mixpanel, ...) | `analyst mode` | Sonnet |
| **Incident** | Read-only production investigation, `health check` | `incident mode` | Opus |

### Knowledge — [`knowledge/`](./knowledge/)

| File | Scope |
|---|---|
| `FRONTEND_GUIDE.md` | React, components, styling, TypeScript, a11y |
| `COMPONENT_PATTERNS.md` | Shared component patterns and refactoring |
| `ANIMATION_GUIDE.md` | Animation, transitions, morphs, celebrations, reduced motion, measuring and testing motion |
| `PROJECT_SCAFFOLD.md` | New project scaffolding (Vite + React + TS) |
| `FULLSTACK_WORKFLOW.md` | Production PR flow (10 phases) |
| `TEAM_WORKFLOW.md` | Multi-agent team pipeline |
| `FEATURE_WORKFLOW.md` | Feature lifecycle (start/pause/resume/finish) |
| `SKILLS.md` | Layout, a11y, testing, handoff, git craft, parallel sessions |
| `UX_RESEARCH_GUIDE.md` | Transcript analysis, research decks |
| `ANALYTICS_GUIDE.md` | Product analytics workflows |
| `INCIDENT_GUIDE.md` | Read-only production investigation, the health check, and the leaked-secret runbook |
| `HUMAN_IN_THE_LOOP.md` | Gate tiers, approval artifacts, PR intake, review cap (Law 37) |
| `TRANSLATION_GUIDE.md` | Products in more than one language: texts, the language list, translated database content, emails, layout (Law 40) |
| `PATTERNS.md` *(personal, gitignored — [example](./knowledge/PATTERNS.example.md))* | Cross-project bug/pattern catalogue |

---

## Commands

### Core workflow

| Command | Description |
|---|---|
| `new project` | Scaffold a new app — asks platform, UI library, architecture, deployment |
| `start feature` | 3-question triage, tracks active feature in `PROJECT_KNOWLEDGE.md` |
| `pause feature` | Park the current feature, free the slot |
| `resume feature` | Pick up a paused feature |
| `finish feature` | Close the feature, archive it, run handoff if ready |
| `handoff <id>` | Generate 13-section developer handoff + tracking issue |

### Team and personas

| Command | Description |
|---|---|
| `team` / `build feature` | Start the Lead-orchestrated pipeline (plan > build > test > document > review) |
| `frontend mode` | Switch to Frontend persona (default) |
| `backend mode` | Switch to Backend persona |
| `tester mode` | Switch to Tester persona |
| `fullstack mode` | Activate the Lead (team orchestrator) |
| `research mode` | UX research — produces 6-slide outcome deck |
| `research mode full` | Full 12-18 slide research deck |
| `analyst mode` | Product analytics persona |
| `incident mode` | Read-only production investigation persona |
| `health check` | One read-only pass over advisors, error logs and the latest deploy |

### Safety and governance

| Command | Description |
|---|---|
| `disarm` | Suspend laws for this session (hard-safety rails survive) |
| `arm` | Restore full governance |
| `dry run` | Claude prints git/gh commands instead of running them |
| `auto git` | Exit dry-run mode |
| `update rules` | Pull latest rules and reload |
| `check rules` | Print loaded version and update status |
| `stop preview` / `start preview` | Control the background dev server |
| `approve intent` / `approve spec` / `approve plan` | Record your approval on a Law 37 artifact |
| `review queue` | Risk-sorted digest of open PRs awaiting your review |
| `review cap <N>` / `review cap off` | Change the cap on AI PRs awaiting review (default 3) |
| `skip gates` | Lower the gate tier for this change, with a reason |
| `hook log` | Law 32 blocks and permission prompts for the last 30 days, including false positives |
| `ai inventory` | Every MCP server, extension, plugin, skill, agent, hook and permission rule your sessions can use, with tiers, owners and what's new since last time |
| `ai classify` | Give each unclassified tool a Law 38 risk tier and owner; Claude proposes, you approve in chat, then confirm each write in the app's prompt |

---

## Working with the team

Every session starts as **Frontend**. The team pipeline is opt-in.

**Start the full pipeline:**

```
team
# or with context:
build feature: add CSV export to the invoices page
```

The **Lead** runs it end-to-end — scope, build, test, document, review, PR — pausing for your approval on multi-file edits (Law 2) and stopping at "PR open, CI green" for you to merge (Law 7).

**One team, any skill.** Each stage uses the right skill for the job, whether it's ours, built into Claude Code (`/code-review`, plan mode, worktrees) or in Anthropic's design, engineering, frontend-design and code-review plugins when you have them installed. The map is in [TEAM_WORKFLOW §8](knowledge/TEAM_WORKFLOW.md#8-which-skill-for-which-job); every stage works without the plugins.

**Or call a single role:**

| Goal | Trigger |
|---|---|
| Build / change UI | `frontend mode` *(default)* |
| Build an API, DB, auth | `backend mode` |
| Full feature with the team | `team` / `build feature` |
| Write and run tests | `tester mode` |
| Design critique, Figma work | *(design task)* |
| Transcript analysis | `research mode` |
| Product analytics | `analyst mode` |
| Something broke in production | `incident mode` / `health check` |

Every agent obeys [`CLAUDE_LAWS.md`](./CLAUDE_LAWS.md). If an agent thinks it should break a rule, it stops and asks (Law 29).

---

## Wiring a project

Laws load globally — you never wire them per project. A project only needs its own context via a one-line `CLAUDE.md` at the project root:

```
@./PROJECT_KNOWLEDGE.md
```

`new project` creates this automatically. For existing projects, Claude creates it the first time you do code work.

> **Note:** Never add `@~/.bk-charterline/CLAUDE.md` to a project-level file — it's redundant (laws are global) and breaks the repo on machines without BK Charterline installed.

---

## Project registry

BK Charterline assigns each project a **locked localhost port** so running multiple `npm run dev` servers never clashes. The registry lives in `projects.yaml` (gitignored, local to your machine):

```bash
cp projects.example.yaml projects.yaml
```

Claude auto-registers new projects by adding an entry to this local file (no PR), and locks the port in `vite.config.ts` with `strictPort: true`.

### Reply language

On your first session, Claude asks once whether English should be the only language you communicate in, and saves the answer in the same file:

```yaml
settings:
  language: english-only   # or: any
```

For professional work we recommend one language, so code, commits, PRs and docs stay consistent. Edit the value any time to change it.

---

## Updating

| Method | Command |
|---|---|
| Shell (Path A) | `charterline-update` installs the newest release tag, then re-links agents and skills. `charterline-update --main` follows `main` instead |
| Manual (Path B) | `git -C ~/.bk-charterline fetch --tags`, then `git -C ~/.bk-charterline checkout --detach <newest vX.Y.Z>` |
| In any session | `update rules` |

- **A hook change asks first.** When `charterline-update` would change anything the Law 32 hook runs (`.claude/hooks/`, `hooks/hooks.json`, `scripts/ai_tools.py`, `install.sh`, `.claude/settings.json`), `charterline-update` shows the diff (no pager) and asks `Apply this hook change? [y/N]`. In a Claude session, `update rules` shows you the diff in chat and runs `charterline-update --approve <commit>` instead: the app's permission prompt asks, and your click is the approval, so no terminal is needed. Either way, it checks out exactly the commit whose diff you saw; if a newer one appears in between, nothing changes. `--approve` works only when the Law 32 hook is registered. Git commands run by hand in `~/.bk-charterline` skip this check, so the Law 32 hook asks you before any that would change the clone (`checkout`, `pull`, `reset` and the like).
- **The clone sits on a release tag** (a detached HEAD), so a plain `git pull` in `~/.bk-charterline` doesn't work. Use `charterline-update`, or `charterline-update --main` to go back to following `main`.
- **It never downgrades** a clone that's ahead of the latest release, and it refuses to run over local edits to tracked files.
- **One run is enough**, even from v2.27.0 or older: the old function pulls `main`, and the installer then moves the clone onto the release tag when `main` is at it. If the tag isn't published yet, the next run moves it. In a Claude session, `update rules` always runs the current function from your rc file.

---

## Repository structure

```
bk-charterline/
├── CLAUDE.md                    # Entry point — imports laws, maps knowledge triggers
├── CLAUDE_LAWS.md               # 40 binding rules (loaded every session)
├── AGENTS.md                    # Agent architecture overview
├── RELEASES.md                  # Version history
├── install.sh                   # One-line installer
├── projects.example.yaml        # Project registry template
├── .claude-plugin/              # Claude Code plugin manifest
├── hooks/hooks.json             # The plugin's session-start hook
├── output-styles/               # Optional voices, off by default (coworker.md)
├── agents/                      # 9 persona definitions
│   ├── frontend.md
│   ├── backend.md
│   ├── lead.md
│   ├── tester.md
│   ├── design.md
│   ├── research.md
│   ├── analyst.md
│   ├── incident.md
│   └── fullstack.md
├── knowledge/                   # 14 binding guides (loaded on demand)
│   ├── FRONTEND_GUIDE.md
│   ├── COMPONENT_PATTERNS.md
│   ├── ANIMATION_GUIDE.md
│   ├── PROJECT_SCAFFOLD.md
│   ├── FULLSTACK_WORKFLOW.md
│   ├── TEAM_WORKFLOW.md
│   ├── FEATURE_WORKFLOW.md
│   ├── SKILLS.md
│   ├── UX_RESEARCH_GUIDE.md
│   ├── ANALYTICS_GUIDE.md
│   ├── INCIDENT_GUIDE.md
│   ├── HUMAN_IN_THE_LOOP.md
│   ├── GUARDRAILS.md
│   ├── TRANSLATION_GUIDE.md
│   ├── PATTERNS.example.md
│   └── PATTERNS.md              # gitignored — your copy of the example above
├── skills/                      # 20 reusable skill definitions
├── docs/                        # Additional documentation
└── .github/
    └── workflows/
        └── markdown-lint.yml    # CI — lint and the rules token budget on every push and PR
```

---

## Contributing

Issues and PRs are welcome. Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) first. All contributions follow the project's own laws:

1. Branch + issue before code (Law 5)
2. Conventional Commits (Law 13)
3. PRs only — no direct pushes to `main` (Law 7)
4. Small, atomic PRs under 400 lines (Law 31)
5. CI (markdownlint and the hook tests) must pass. A rules token budget step only warns: `python3 scripts/laws_cost.py --budget 33000`. Run the hook tests locally with `python3 -m unittest discover -s tests -v`

See [`CLAUDE_LAWS.md`](./CLAUDE_LAWS.md) for the full governance framework.

---

## License

[GPL-3.0](./LICENSE). Copyright &copy; 2026 Bojan Kocijan. BK Charterline was named Design Forge before v3.0.0; the rename didn't change the license or who holds the copyright. Free to use for personal and commercial projects. If you modify it and share your version, you must publish your changes under the same license. See [CONTRIBUTING.md](./CONTRIBUTING.md) to send your improvements back.

**Commercial license.** If your company wants to ship a changed version without publishing the changes, or can't use GPL software, a commercial license is available. See [BK Charterline for companies](./FOR_COMPANIES.md), which also covers paid team setup.

Version 2.18.0 and earlier were published under the MIT License, and version 2.18.1 under an all-rights-reserved license. Copies obtained under those licenses keep their terms.

## Support

### If you like BK Charterline, help a fellow husband and buy my wife a coffee

BK Charterline is free and always will be. If you're married, you already know how this works: a happy wife means a happy life, and in my house a happy wife means a full cup of coffee. We've been happily married for years, mostly thanks to a reliable coffee supply.

<a href="https://ko-fi.com/bojaforjelena"><img src="https://img.shields.io/badge/%E2%98%95_Buy_her_a_coffee-Ko--fi-6f4e37?style=for-the-badge&logo=kofi&logoColor=white" alt="Buy her a coffee on Ko-fi" /></a>

Using BK Charterline at a company? See [BK Charterline for companies](./FOR_COMPANIES.md): team setup and workshops, or a commercial license if GPL doesn't fit.
