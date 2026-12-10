# Intent — Halve the rules every session loads (#318)

Issue: [#318](https://github.com/BojanKocijan/bk-charterline/issues/318) · Gate tier: Significant (it changes the rules every session loads) · Branch: `feat/halve-session-rules`
Follows: [#271](../issue-271/plan.md), [#272](../issue-272/plan.md)
Approved-by: BojanKocijan, 2026-12-10, chat

## Problem

Every Claude Code session under BK Charterline loads `CLAUDE.md` and `CLAUDE_LAWS.md` before the first message. `python3 scripts/laws_cost.py` today:

| File | Bytes | Tokens (estimate) |
|---|---|---|
| `CLAUDE.md` | 13,033 | 5,379 |
| `CLAUDE_LAWS.md` | 46,777 | 16,875 |
| **Total** | | **22,254** |

v3.8.0 (#271, #272) brought it from 26,803 to 21,809; it has grown since. Much of what loads is detail that matters only for one kind of work (the PR-ready template, the tool registry, worktree ports, the secret patterns the hook already checks), or tells a current Claude model to do what it already does (think about edge cases, don't over-build, verify before claiming).

## Outcome

- The two files load **under 12,000 tokens** together, about half of today, measured with `laws_cost.py`.
- **No protection is lost.** Every rule that stops a costly mistake still loads in every session, in a short binding paragraph.
- Every moved sentence is still binding where it moves to, and loads when its scope fires (Law 4).
- Law numbers don't change (`tests/test_laws_structure.py` checks 1–38 and 5a), the hook doesn't change, and no skill changes what it does.

## The method

The same as #271: each law keeps its **number, bold title and one short binding paragraph**: what Claude must or must never do. The rest moves **word for word** to the file named in the pointer. Only the new binding paragraphs are reworded. A sentence stays in the law when breaking it is costly and it can apply before its file is loaded.

Each law goes in one of four buckets:

| Bucket | Meaning | What happens |
|---|---|---|
| **Keep** | A protection every session needs | Unchanged, or trimmed where it repeats itself |
| **Move** | Binding, but only for one kind of work | Short binding paragraph; detail moves to an on-demand file |
| **Hook** | The Law 32 hook enforces it mechanically | Claude's behavior stays; the list of what the hook checks moves to `GUARDRAILS.md` |
| **Claude does it** | Ordinary good practice a current model follows unasked | One line, so the intent stays on record |

## The audit

Tokens are estimates (bytes ÷ 2.77). "After" is a target for the plan, not a promise.

| Law | Now | Bucket | What stays in the law | Where the rest goes | After |
|---|---|---|---|---|---|
| 1 Reply language | 559 | Move | `english-only` / `any`; ask once when unset; the question itself | Missing or broken `projects.yaml` handling → `knowledge/PROJECT_SCAFFOLD.md` | 300 |
| 2 Announcement | 557 | Keep | The format, wait for an explicit go-ahead | (trims its repeated paragraph) | 500 |
| 3 Rules repo first | 78 | Claude does it | "Covered by Law 4." | — | 25 |
| 4 Knowledge on demand | 267 | Keep | | | 200 |
| 5 Pull, branch, issue | 733 | Move | The three steps; one sentence each for parallel sessions and an assigned branch | Their detail → `knowledge/SKILLS.md` §6.b | 350 |
| 5a Existing PRs | 283 | Keep | | | 200 |
| 6 Ask up front | 33 | Keep | | | 33 |
| 7 Never merge | 876 | Move | Never merge, in any form or phrasing; the merge order; never say green for CI that didn't run | The PR-ready summary template → `knowledge/HUMAN_IN_THE_LOOP.md` §7a | 450 |
| 8 No file deletion | 69 | Keep | | | 69 |
| 9 Cleanup after merge | 947 | Claude does it | In the reply that sees the merge: delete the branch, close the issue, pull, report; never delete an unmerged branch | The git commands and the dashboard refresh → `knowledge/FULLSTACK_WORKFLOW.md` | 300 |
| 10 CI and tests | 112 | Keep | | | 112 |
| 11 PROJECT_KNOWLEDGE.md | 580 | Move | Every project has both files; the laws are never imported per project | Auto-wiring and upkeep → `knowledge/PROJECT_SCAFFOLD.md` | 250 |
| 12 No inline styles | 261 | Keep (UI) | | | 261 |
| 13 Conventional Commits | 106 | Hook | The format | | 60 |
| 14 Secrets | 614 | Hook | Scan, stop, never commit a secret; a leaked one → INCIDENT_GUIDE §9 | The pattern list → `knowledge/GUARDRAILS.md` | 200 |
| 15 No real PII in mocks | 176 | Keep | | (shorter table) | 120 |
| 16 Own credentials | 122 | Keep | | | 80 |
| 17 Triage UI first | 173 | Keep (UI) | | | 173 |
| 18 Locked port | 421 | Move | The port, the footer, `strictPort` | The worktree port → `knowledge/SKILLS.md` §6.b | 250 |
| 19 Design fidelity | 115 | Keep (UI) | | | 115 |
| 20 Auto-registration | 510 | Move | Register before the preview; never overwrite a broken file | The entry format → `projects.example.yaml` (already there) | 180 |
| 21 YAGNI | 152 | Claude does it | One line | — | 40 |
| 22 Edge cases | 158 | Claude does it | One line | — | 50 |
| 23 Verify before claiming | 136 | Claude does it | One line, kept firm | — | 60 |
| 24 Reason first | 459 | Claude does it | Say why and offer a simpler way before the announcement; **one wait, Law 2's**, not two | — | 100 |
| 25 PRs at session start | 283 | Keep | | | 200 |
| 26 `dry run` | 389 | Move | No git writes while on; print the commands; never merge | The rest → its `CLAUDE.md` trigger row | 120 |
| 27 Valid plugin | 161 | Keep | | | 161 |
| 28 Update notice | 175 | Keep | | | 175 |
| 29 Agents ask first | 262 | Keep | | | 262 |
| 30 Chosen library only | 417 | Keep (UI) | | (light trim) | 350 |
| 31 Small PRs | 234 | Keep | | | 234 |
| 32 Hook | 773 | Hook | What Claude does on a block; only your click approves | The list of what the hook blocks and asks → `knowledge/GUARDRAILS.md` (already there) | 300 |
| 33 `SESSION_NOTE.md` | 372 | Claude does it | Offer the note, read it at start, delete it when done | — | 150 |
| 34 Screenshots | 733 | Move | A UI PR shows the changed screens; ask first unless the project says otherwise | "Changed pages only" detail → `knowledge/SKILLS.md` §3 | 300 |
| 35 Deploy steps, SQL | 269 | Keep | | | 269 |
| 36 Pattern catalogue | 751 | Move | Read it on demand, name a match, ask before applying | The rest → `knowledge/PATTERNS.example.md` | 150 |
| 37 Human gates | 1,491 | Move | The three tiers; only you approve an artifact; review by risk, with the independent review on Significant work; the cap | Plan-mode, delegable work and digest detail → `knowledge/HUMAN_IN_THE_LOOP.md` | 700 |
| 38 AI tool tiers | 1,599 | Hook | The four tiers; only your click approves; without the hook Claude asks in chat; a tier never removes another rule | Registry, lookup, hosting CLIs and known limits → `knowledge/GUARDRAILS.md` §2 | 500 |
| 39 Demo data | 351 | Keep | | (light trim) | 280 |
| **Laws total** | **16,875** | | | | **~8,700** |

**`CLAUDE.md` (5,379 → about 2,800).** The *Knowledge* table and the *Trigger phrases* table say much the same thing twice: a phrase, and the file or skill to read. They become one table. A trigger whose skill already describes itself (its description loads in every session) keeps only the phrase, a link and the safeguards `tests/test_trigger_skills.py` checks. The session-start section loses the fallback detail the hook block already gives.

**Total: about 11,500 tokens**, down about 10,700.

## What #313 adds

[#313](https://github.com/BojanKocijan/bk-charterline/issues/313) (an outside review, checked 2026-12-10) adds three points that belong here:

- **The count leaves out a third cost.** Every skill's and agent's description also loads in every session: 14,568 bytes, about 4,900 tokens, that `laws_cost.py` doesn't count. Today's real total is about 27,000. The plan adds them to the count, so the budget sees them.
- **Wrapper skills come in pairs.** `project-scaffold` and `scaffold-react-project` both only point to `PROJECT_SCAFFOLD.md`; `ux-research-guide` and `ux-research-deck` both point to `UX_RESEARCH_GUIDE.md`. Merging each pair saves a description in every session. Merging means removing a skill folder, which needs your yes (Law 8).
- **Law 5 has two steps numbered 3.** Fixed while it's shortened.

## What doesn't change

- The hook (`.claude/hooks/`), so `update rules` asks for no hook approval.
- Never merge (Law 7), the independent review on Significant work (Law 37), the SQL discipline (Law 35), secrets (Law 14), demo data (Law 39), no file deletion (Law 8).
- The UI laws: 12, 17, 19, 30, and 34's rule.
- Law numbers, the skills and the personas.

## Who is affected

Everyone who runs BK Charterline: each session starts about 10,000 tokens lighter. The knowledge files that receive moved text grow and cost more when they load, but only in sessions that need them.

## Constraints

- Each PR stays under 400 lines and 10 files (Law 31). Moved text counts twice, so the work splits into a stack: Laws 1–20, Laws 21–39, then `CLAUDE.md`.
- `tests/test_laws_structure.py`, `tests/test_trigger_skills.py` and `tests/test_old_name.py` must pass.
- Significant: an independent reviewer that didn't write the change checks that no binding sentence was lost, only moved.
- Released as v3.9.0: nothing is removed from the rules, only moved.

## Open questions

- [ ] Target: about half (under 12,000), or a smaller first step (under 15,000, only the **Move** and **Hook** buckets)? — owner: BojanKocijan
- [ ] The **Claude does it** bucket (Laws 3, 9's commands, 21–24, 33): one line each as above, or keep them as they are? — owner: BojanKocijan
- [ ] Law 24 says to wait for a yes before the announcement, and Law 2 waits again after it. One wait, Law 2's? — owner: BojanKocijan
- [ ] Merge the two pairs of wrapper skills above into one skill each (removes `scaffold-react-project` and `ux-research-deck`; their triggers move to the kept skill)? — owner: BojanKocijan
- [ ] Law 36: do you use `knowledge/PATTERNS.md` on your computer? If not, it can shrink to one line. — owner: BojanKocijan
