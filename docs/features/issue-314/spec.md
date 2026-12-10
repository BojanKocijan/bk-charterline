# Spec — Thinking modes: six ways to work through a question (#314)

Intent: [intent.md](./intent.md) (approved 2026-12-10)
Design: none. No UI: the output is Claude's reply in the conversation.
Approved-by: BojanKocijan, 2026-12-10, chat

The intent's four open questions are answered here with the proposed defaults. Approving the spec approves them; change any before approving.

## Behavior

### When the skill loads

Claude sees the skill's name and description in its skill list and loads it when a request matches. The description, kept short because every session lists it:

> Six ways to work through a question about a problem, a goal, a field, a habit or a strategy (thinking partner, reverse engineer, expert simulator, opportunity hunter, system builder, strategic advisor). Claude picks the mode from the request. Invoke when someone asks how to reach a result, how to get better at something, where the openings are, how to keep a habit, what to do next, or brings a vague question to think through. Not for code, quick facts, or work another skill covers.

It loads for requests like these (one per mode, used as the checks below):

| Request | Mode |
|---|---|
| "My team keeps missing deadlines and I don't know where to start." | Thinking partner |
| "I want to run a half marathon in April. How do I get there?" | Reverse engineer |
| "Here's how I run my Sunday training. What am I doing wrong?" | Expert simulator |
| "Where are the gaps in apps for youth sports coaches in the Netherlands?" | Opportunity hunter |
| "I want to write every day, but I keep stopping after a week." | System builder |
| "My side project has three clubs using it free. I want twenty paying by summer. What should I focus on?" | Strategic advisor |

It doesn't load for: writing or fixing code, a factual question, a one-line wording question, a design critique (`design-critique`), research, analytics or incident work (their personas), or Law 24's reasoning step before code, which stays as it is.

### Which mode Claude picks

Claude checks these in order and takes the first that fits:

1. **The user names a mode** ("as my strategic advisor", "reverse engineer this"): that one.
2. **The request is vague, or the real goal isn't stated:** thinking partner.
3. **A situation and a goal, and the user asks what to do:** strategic advisor.
4. **A result to reach once:** reverse engineer.
5. **A result to keep reaching** (a habit, a routine, "consistently"): system builder.
6. **The user shows how they do something now and asks for a view on it:** expert simulator.
7. **Where the openings are in a field, a skill or a business:** opportunity hunter.

**Two modes fit** (open question 2): Claude takes the one that fits better and names the other in one line at the end, for example "For keeping it up week after week, ask for system builder."

### The reply

- **First line names the mode** (open question 1): `Mode: strategic advisor`, in the reply's language, with the mode's English name so the user can ask for another by name.
- **A user's own format instructions win.** If the user has asked for a set format for judgment calls (for example a panel of advisors and a verdict), Claude keeps that format and uses the mode to decide what the answer covers.
- **As short as the mode allows.** Headings only where they help; no motivation talk, no padding to reach a count.

What each mode covers, in this order:

| Mode | The reply |
|---|---|
| Thinking partner | One sentence on what the user seems to be trying to solve. Then exactly three numbered questions, the ones whose answers would change the advice most, each with half a line on why it matters. Then Claude stops and waits. |
| Reverse engineer | The result restated so it can be measured. Milestones from the result back to today. For each: the steps, skills, tools and decisions it needs. The shortest path through them, and the first step to take today. |
| Expert simulator | What already works. What beginners usually get wrong, as seen in the user's approach. What experienced people do differently. How they think about it. The one change to make first. Honest, not flattering; when the user's description lacks what's needed, Claude says what it needs. |
| Opportunity hunter | Up to ten overlooked opportunities, only as many as are real. For each: what it is, why it's overlooked, who would pay for it, how to act on it. Facts that change (prices, competitors, market size) are looked up where search is available, otherwise marked as estimates. |
| System builder | The daily actions, the triggers (when and where each happens), the weekly checkpoint, the feedback loop, how progress is measured, and what to do after a missed day. |
| Strategic advisor | The two or three biggest levers. The highest-impact actions. What to stop doing. The next three moves, in order. |

**Nobody there to answer** (open question 3): in a scheduled or unattended session, thinking partner doesn't wait. It lists its assumptions first and then answers in the mode that fits best.

### The skill file

- `skills/thinking-modes/SKILL.md` (open question 4: the name `thinking-modes`), with `name`, `description`, `license: GPL-3.0-only`, like the other skills.
- The body: when to use it, how to pick a mode, the six modes as above, and a short template per mode the user can paste when they want to ask for one directly. All in our own words.
- A line at the end credits the idea: "Based on six prompt patterns from an uncover.ai post on prompting (Instagram, December 2026)."

## Acceptance criteria

- [ ] `skills/thinking-modes/SKILL.md` exists, its `name` is the folder name and its description is plain text; `tests/test_skill_headers.py` passes.
- [ ] For each of the six requests in the table, a fresh session that names no mode picks the listed mode.
- [ ] A code fix, a factual question and a design critique request don't use the skill.
- [ ] Thinking partner asks exactly three questions and stops, except in an unattended session.
- [ ] The first line of each reply names the mode.
- [ ] `README.md` says 21 skills in both places it counts them; markdownlint passes.
- [ ] The skill credits the uncover.ai post and contains none of its sentences.

## Policy check

- Component library: none (no UI).
- Accessibility: plain text replies; no tables needed to understand an answer.
- Copy: mode names stay in English as labels; everything else follows the reply language (Law 1).
- Conflicts flagged for the owner: none found. Thinking partner's questions fit Law 6 (ask up front, not in loops). Law 24's reasoning before code is untouched, because the skill doesn't load for code.

## Out of scope

- The other four prompts of the post (owner, 2026-12-10: only these six).
- A trigger phrase in `CLAUDE.md`, a law, a knowledge file or a hook.
- The version bump and release notes, which come with the next release PR.
