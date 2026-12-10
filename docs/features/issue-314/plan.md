# Plan — Thinking modes: six ways to work through a question (#314)

Spec: [spec.md](./spec.md)   ·   Gate tier: Significant   ·   Branch: feat/thinking-modes-skill   ·   Issue: #314
Work pile: judgment-heavy (see HUMAN_IN_THE_LOOP §6.3): the wording of each mode and the order Claude picks them in are the whole feature, so it's written in this session, not handed to a background agent.
Plan page: https://claude.ai/artifact/EAWxPHgUFZ9kuoYJtRKhzs
Approved-by: BojanKocijan, 2026-12-10, chat

## How the skill works (from the spec)

A request reaches Claude. When it matches the skill's description and isn't code, a quick fact or another skill's work, Claude loads the skill and takes the first of these checks that fits:

1. The user names a mode: that one.
2. The request is vague, or the real goal isn't stated: **thinking partner** (three questions, then wait).
3. The user says where they are now and where they want to be, and asks what to do: **strategic advisor**.
4. A result to reach once: **reverse engineer**.
5. A result to keep reaching: **system builder**.
6. The user shows how they do something now: **expert simulator**.
7. Where the openings are: **opportunity hunter**.

The reply starts with `Mode: <name>`, follows the user's own format when they set one, and names a second mode in one line when two fit.

## Files to change

| File | Change |
|---|---|
| `skills/thinking-modes/SKILL.md` | New. The header (`name: thinking-modes`, the spec's description, `license: GPL-3.0-only`), then: when to use it and when not; how to pick a mode (the spec's seven checks in order, and the two-modes-fit rule); the reply rules (first line `Mode: <name>`, the user's own format wins, as short as the mode allows); the six modes, each with what the reply covers; the unattended rule; a short template per mode the user can paste; the credit line. In our own words, about 120 lines. |
| `tests/test_thinking_modes.py` | New. Checks the skill names all six modes, lists the picking checks in the spec's order, keeps the `Mode:` first line, keeps thinking partner at exactly three questions with the unattended exception, says it isn't for code, and keeps the credit line. |
| `README.md` | "20 reusable skill definitions" becomes 21, at lines 183 and 412. |
| `RELEASES.md` | A `## Unreleased` section with one entry for the new skill (Law 31). |
| `docs/features/issue-314/plan.md` | This plan. |

**Correction to the spec, for approval with this plan:** the spec's *Out of scope* says the release notes come with the next release PR. Law 31 asks every `feat:` PR to update the changelog, and this repo's `feat:` PRs add their entry under `## Unreleased` in `RELEASES.md` (#308 did). So this PR adds that entry; the version bump still waits for the release PR.

**Not changed:** `site/index.html` and `site/data.js` count the skills through `scripts/site_metrics.py`, which runs in its own `chore(site)` PR (docs/MAINTAINER.md). `CLAUDE.md`, the laws, the knowledge files and the hook stay as they are (spec, *Out of scope*).

## Order of work

1. **Record the plan's approval** and commit it — done when `plan.md` has the owner's `Approved-by:` line.
2. **Write `skills/thinking-modes/SKILL.md`** — done when `python3 -m unittest tests.test_skill_headers` passes and each of the spec's six requests reaches its mode by the picking checks, read top to bottom. The third check says "where they are now", so "I want to run a half marathon in April" (no current state) goes on to reverse engineer.
3. **Write `tests/test_thinking_modes.py`** — done when it passes, and fails when a mode's name or the credit line is taken out of the skill (tried once by hand, then put back).
4. **Update `README.md` and `RELEASES.md`** — done when both README lines say 21 and markdownlint-cli2 finds 0 issues in every changed Markdown file.
5. **Review** — the built-in `/code-review main...HEAD` where this surface has it (the PR says so when it doesn't), then an independent review by a fresh subagent that gets only `spec.md`, `plan.md` and the diff (`engineering:code-review`). Each finding is fixed or answered in the PR's Decision log.
6. **Open the PR** with the Intake block, the Decision log and `Closes #314`; run Anthropic's code-review plugin on it if it's installed, otherwise say in the PR that it didn't run.

## Proof

- **Tests to add or change:** `tests/test_thinking_modes.py` (new). No existing test is edited.
- **Commands that must pass:** `python3 -m unittest discover tests`, and `npx -y markdownlint-cli2@0.18.1` on `skills/thinking-modes/SKILL.md`, `README.md`, `RELEASES.md` and `docs/features/issue-314/*.md`.
- **Mode picking:** the PR's Decision log has a table of the spec's six requests and three that shouldn't load it (a code fix, a factual question, a design critique), each with the check that fires and the result. The independent reviewer checks that table against the skill.
- **After the next release** (skills load from the installed release, so a fresh session can't use it before): the owner tries one request in a fresh session and sees `Mode: <name>` on the first line.
- **Credit and wording:** the skill ends with the credit line; the owner, who has the post, confirms no sentence is copied from it.
- **Visual evidence:** none: no UI change.

## Risks

- **The skill loads too often** and takes over ordinary answers → the description names what it's not for (code, quick facts, work another skill covers); if it still loads too often, narrowing the description is a one-line change.
- **It clashes with a user's own answer format** (for example the owner's five advisors and a verdict) → the reply rule says the user's format wins and the mode only decides what the answer covers.
- **Two modes fit the same request** (half marathon: reverse engineer or system builder) → the picking checks run in a fixed order, and the reply names the other mode in one line.
- **Thinking partner stalls an unattended session** → in a scheduled or unattended session it states its assumptions and answers in the mode that fits best.
- **Wording too close to the post** → written from the spec in our own words, credited, and checked by the owner.

## Ruled out

- **One skill per mode (six skills):** six more entries in every session's skill list, and the user would have to pick; the spec has Claude pick.
- **A trigger phrase in `CLAUDE.md` or a new law:** every session would load it, and the spec keeps both out of scope.
- **A persona in `agents/`:** personas are roles in the build pipeline, not ways of answering a question.
- **The post's other four prompts:** the owner asked for these six only (2026-12-10).
