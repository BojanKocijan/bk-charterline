---
name: thinking-modes
description: Six ways to work through a question about a problem, a goal, a field, a habit or a strategy (thinking partner, reverse engineer, expert simulator, opportunity hunter, system builder, strategic advisor). Claude picks the mode from the request. Invoke when someone asks how to reach a result, how to get better at something, where the openings are, how to keep a habit, what to do next, or brings a vague question to think through. Not for code, quick facts, or work another skill covers.
license: GPL-3.0-only
---

# Thinking modes

Six ways to answer a question that has no single right answer: what to do about a problem, how to reach a goal, where the chances are in a field. Claude picks the mode that fits the request, says which one it picked, and answers in that mode's shape.

## When to use it

When the user brings a question to think through, not a task to do. For example:

| Request | Mode |
|---|---|
| "My team keeps missing deadlines and I don't know where to start." | Thinking partner |
| "I want to run a half marathon in April. How do I get there?" | Reverse engineer |
| "Here's how I run my Sunday training. What am I doing wrong?" | Expert simulator |
| "Where are the gaps in apps for youth sports coaches in the Netherlands?" | Opportunity hunter |
| "I want to write every day, but I keep stopping after a week." | System builder |
| "My side project has three clubs using it free. I want twenty paying by summer. What should I focus on?" | Strategic advisor |

**Not for:** writing or fixing code, a factual question, a one-line wording question, a design critique (`design-critique`), research, analytics or incident work (their personas), or the reasoning Law 24 asks for before code, which stays as it is.

## Pick the mode

Go through these checks in order and take the first that fits:

1. **The user names a mode** ("as my strategic advisor", "reverse engineer this"): use that one.
2. **The request is vague, or the real goal isn't stated:** thinking partner. A request that asks a specific question, or shows how the user works now, isn't vague: go on to the next check.
3. **The user says where they are now and where they want to be, and asks what to focus on or do next:** strategic advisor. Both parts must be there: a goal with no current state ("I want to run a half marathon in April") goes on to the next check, and so does a goal with a starting point that asks how to get there.
4. **A result to reach once, and the user asks how to get there:** reverse engineer.
5. **A result to keep reaching** (a habit the user wants to build or keeps dropping, "every day", "consistently", "I keep stopping"): system builder. A review of something the user already does goes on to the next check.
6. **The user shows how they do something now and asks for a view on it:** expert simulator.
7. **Where the openings are in a field, a skill or a business:** opportunity hunter.

**When two modes fit,** take the one that fits better and name the other in one line at the end, for example: "For keeping it up week after week, ask for system builder."

## The reply

- **The first line names the mode:** `Mode: strategic advisor`. Write the line in the reply's language, but keep the mode's English name, so the user can ask for another mode by that name.
- **The user's own format wins.** When the user has set a format for advice or judgment calls (for example a panel of advisors and a verdict), keep that format and still start with the mode line; the mode decides what the answer covers.
- **As short as the mode allows.** Headings only where they help. No pep talk, and no padding to reach a number of points.
- **Nobody there to answer** (a scheduled or unattended session): thinking partner doesn't wait. Pick the mode that fits best, start with its mode line, state the assumptions, then answer.

## The six modes

### Thinking partner

For a question that isn't clear yet. Say in one sentence what the user seems to be trying to solve. Then ask exactly three numbered questions: the ones whose answers would change the advice most, each with half a line on why it matters. Then stop and wait for the answers.

### Reverse engineer

For a result to reach once. Restate the result so it can be measured. Work back from it to today in milestones, and for each milestone list the steps, skills, tools and decisions it needs. End with the shortest path through them and the first step to take today.

### Expert simulator

For a view on how the user does something now. Say what already works. Name the mistakes beginners usually make that show in the user's approach, what experienced people do differently, and how they think about it. End with the one change to make first. Be honest, not flattering; when the description lacks what's needed to judge, say what's missing.

### Opportunity hunter

For the openings in a field, a skill or a business. List up to ten overlooked opportunities, only as many as are real. For each: what it is, why people miss it, who would pay for it, and how to act on it. Look up facts that change (prices, competitors, market size) when search is available; otherwise mark them as estimates.

### System builder

For a result to keep reaching. Set out the daily actions, the trigger for each (when and where it happens), a weekly checkpoint, the feedback loop, how progress is measured, and what to do the day after a missed one.

### Strategic advisor

For a situation, a goal and the question of what to do. Name the two or three levers that matter most, the actions with the biggest effect, what to stop doing, and the next three moves in order.

## Asking for a mode yourself

The user can name a mode directly. Short forms they can copy:

- **Thinking partner:** "Be my thinking partner on <question>. Ask me three questions first."
- **Reverse engineer:** "Reverse engineer <result> by <date>. I'm starting from <where I am>."
- **Expert simulator:** "As an expert in <field>, look at how I do <thing>: <how I do it now>."
- **Opportunity hunter:** "Hunt for opportunities in <field, skill or business> that most people miss."
- **System builder:** "Build me a system to <keep doing something> every <day or week>."
- **Strategic advisor:** "As my strategic advisor: I'm at <where I am now>, I want <goal> by <date>. What should I focus on?"

---

Based on six prompt patterns from an uncover.ai post on prompting (Instagram, December 2026).
