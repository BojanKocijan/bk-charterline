# Intent — Thinking modes: six ways to work through a question (#314)

Issue: [#314](https://github.com/BojanKocijan/bk-charterline/issues/314) · Gate tier: Significant (a new feature per Law 37; the change itself is one skill file, severity Low)
Approved-by: BojanKocijan, 2026-12-10, chat (the open questions go to the spec with Claude's proposals)

## Problem

When someone asks Claude for help with a decision, a goal or a plan, Claude answers the question as it was asked. The answer is then only as good as the question:

- it can solve the problem the user named instead of the one they actually have;
- it can give advice or motivation where the user needs a routine they can repeat;
- it can list steps without saying what matters most or what to stop doing.

The owner saw six prompt patterns in an uncover.ai Instagram post on prompting ("The way you prompt ChatGPT can…", early December 2026) and wants Claude to work this way **without the user pasting a prompt or naming a mode**: "Claude should decide on its own which mode to use" (owner, 2026-12-10).

## Outcome

A skill, `skills/thinking-modes/SKILL.md`, that Claude loads when a request asks it to think through a problem, a goal, a field, a habit or a strategy. It tells Claude which of six modes fits the request and how to work in it:

| Mode | When it fits | What Claude does |
|---|---|---|
| **Thinking partner** | The request is vague, or the real problem isn't clear | Says what the user seems to be trying to solve, asks the three questions that would change the answer most, then answers |
| **Reverse engineer** | A concrete result to reach | Starts from the result and works backward: the steps, skills, tools, decisions and milestones, and the shortest path |
| **Expert simulator** | The user shows how they do something now | Reviews it as a top practitioner would: what beginners get wrong, what experienced people do differently, how to think about it at an advanced level |
| **Opportunity hunter** | Where the openings are in a field, skill or business | Overlooked opportunities, why each exists, who would pay for it, how to act on it |
| **System builder** | A goal to reach again and again | A repeatable system instead of motivation: daily actions, triggers, checkpoints, feedback loops, a measure of progress |
| **Strategic advisor** | A situation and a goal | The biggest levers, the highest-impact actions, what to stop doing, the next three moves |

- **Claude picks the mode itself** and names it in one line ("Mode: strategic advisor"), so the user can ask for another. A user can still ask for a mode by name.
- **Our own words.** The skill describes the modes in its own wording and credits the uncover.ai post as the source of the idea; it doesn't reproduce the post.
- **We'll know it worked when:**
  - for each mode, a request that names no mode gets that mode (examples in the spec);
  - a coding task, a quick factual question, or work another skill or persona owns doesn't load it;
  - `tests/test_skill_headers.py` passes and the README counts 21 skills.

## Who is affected

- **Everyone using BK Charterline**, through the global install and the plugin. Every session lists the skill's name and description, so the description is kept short.
- **Other skills and personas.** Design critique, UX research, the Analyst and Incident personas, and Law 24's thinking step before code keep their work. A mode never takes over a coding task or a request another skill already covers.
- **A user's own instructions** on how Claude should answer judgment calls (for example a fixed answer format) keep their place. A mode decides what the answer is about, not the user's chosen format.

## Constraints

- One new skill file, plus the skill count in `README.md`. No law, hook, knowledge file or manifest change.
- The description is plain text without `": "` (`tests/test_skill_headers.py`, #239).
- The plugin layout stays valid (Law 27): `skills/<name>/SKILL.md` with `name` and `description`.
- A small PR under Law 31.
- The post's wording isn't copied: the repository is public under GPL-3.0, and the text belongs to uncover.ai.

## Open questions

- [ ] Does Claude say which mode it picked (one line, proposed), or apply it silently? — owner: BojanKocijan
- [ ] When a request fits two modes (a goal that needs both a path and a system), does Claude pick the better fit and mention the other in a line (proposed), or combine them? — owner: BojanKocijan
- [ ] Thinking partner asks three questions before answering. When nobody is there to answer (an unattended or scheduled session), does Claude answer on its best reading and state its assumptions (proposed)? — owner: BojanKocijan
- [ ] Name: `thinking-modes` (proposed)? — owner: BojanKocijan
