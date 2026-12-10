# Our UX skills and Anthropic's design plugin

BK Charterline has its own skills for design critique, UI copy and UX research. Anthropic's `design` plugin has skills for the same jobs. This page compares each pair, says what makes ours stricter and what that strictness buys, and says where Anthropic's are better. [TEAM_WORKFLOW §8](../knowledge/TEAM_WORKFLOW.md#8-which-skill-for-which-job) uses this to decide which skill goes first.

| Job | BK Charterline | Anthropic `design` plugin | Goes first |
|---|---|---|---|
| Critique a screen | [`design-critique`](../skills/design-critique/SKILL.md) | `design:design-critique` | Ours |
| Write or review UI copy | [`ux-writing`](../skills/ux-writing/SKILL.md) | `design:ux-copy` | Ours |
| Turn transcripts into findings and a deck | [`ux-research-guide`](../skills/ux-research-guide/SKILL.md), [`ux-research-deck`](../skills/ux-research-deck/SKILL.md) ([`UX_RESEARCH_GUIDE.md`](../knowledge/UX_RESEARCH_GUIDE.md)) | `design:research-synthesis` | Ours |
| Plan a study (interview guide, usability test, survey) | [`UX_RESEARCH_GUIDE.md` §2a](../knowledge/UX_RESEARCH_GUIDE.md) | `design:user-research` | Theirs |
| Accessibility-only audit | Step 6 of `design-critique` | `design:accessibility-review` | Theirs, held to WCAG 2.2 AA |

## What "stricter" means

Anthropic's skills are good guidelines: a list of things to look at, principles, a suggested output, and questions about your context so they can adapt. Ours are a procedure:

- **Fixed steps, all of them, in order.** The critique runs 8 steps every time and skips none.
- **Numbers you can measure.** Body text at least 16px, 24px between sections, 4.5:1 and 3:1 contrast, 44×44px touch targets, three named breakpoints.
- **Rules with a right and a wrong example.** "Delete account", not "Account deletion"; "Saving changes…", not "Loading…".
- **One output format.** Numbered findings, each with a severity and a concrete fix, and a summary line that says what blocks.
- **Gates before delivery.** A research deck isn't delivered until every claim is cited and no personal data is left in it.

## Design critique

| | Ours | Anthropic's |
|---|---|---|
| Structure | 2-second first impression, then 8 steps: hierarchy, typography, spacing, color, component consistency, accessibility, responsive, content | First impression, then 4 areas: usability, hierarchy, consistency, accessibility |
| Thresholds | Body text ≥16px (14px minimum), ≥24px section spacing, 4.5:1 text and 3:1 large text, icon and border contrast, ≥44×44px targets, 1280 / 720 / 390px | None: "color contrast ratios", "touch target sizes" |
| Accessibility standard | WCAG 2.2 AA | Not named (its separate audit skill uses 2.1 AA) |
| Severity | Cosmetic, Minor, Major, Catastrophe, each tied to when it must be fixed ("before handoff", "before showing to users", "immediately") | Critical, Moderate, Minor, with no timing |
| Output | Numbered findings across all steps, two or three things that work first, a summary line naming what blocks | Sections with tables, then three priority recommendations |
| Content | Checks the copy too (sentence case, action-first buttons, empty and error states, truncation) | Not covered |
| Adapts to | Nothing: the same 8 steps on every screen | The design's stage (exploration, refinement, final) and a focus you give it |

**What the strictness buys:**

- **The same screen gets the same findings.** Two sessions, or a session and a teammate, critique against the same numbers, so a finding doesn't depend on mood or on how the question was asked.
- **Findings you can test.** 4.5:1 contrast and 44px targets can be checked with axe and Playwright; "is the contrast OK?" can't.
- **Triage without a meeting.** Severity says when to fix: a Catastrophe blocks testing with users, a Cosmetic can wait. Numbered findings can be quoted in a PR or an issue ("fixes Finding 2").
- **Nothing gets skipped.** Responsive behavior and copy are the two areas a free-form review most often forgets; both are fixed steps here.
- **Consistency across screens.** Step 5 asks whether like components are treated alike, which is what keeps an app from drifting screen by screen.

## UI copy

| | Ours | Anthropic's |
|---|---|---|
| Rules | 10 binding rules, each with a right and a wrong example | 5 principles (clear, concise, consistent, useful, human) and patterns per element |
| Before writing | Writes from the rules | Asks for context, the user's state, tone and limits |
| Templates | Empty state, inline error, confirmation dialog, loading state, tooltip, onboarding step | Structures for errors and empty states; one line each for tooltips, loading and onboarding |
| Onboarding | One concept per step, five steps or fewer, every step skippable, and where to find it again | "Progressive disclosure, one concept at a time" |
| Review output | A table: location, current copy, issue, suggestion | A recommendation, three alternatives, rationale, localization notes |
| Translation | Concrete: short strings can double or triple, never build a sentence from fragments, say what each placeholder holds | "Idioms to avoid, character expansion, cultural context" |

**What the strictness buys:**

- **One voice across the app.** Ten rules applied to every string give the same casing, the same verb-first buttons and the same error shape on every screen, whoever wrote them.
- **Copy that survives translation.** Placeholders instead of sentence fragments, and room for longer words, are what keep a Dutch or Swedish build from breaking a layout.
- **Errors people can act on.** Every error names the problem and the fix, and confirmation buttons name the action, so nobody has to guess what "Yes" does.
- **Reviews that are quick to act on.** The review table lists each string with its problem and a replacement, ready to paste.

## UX research

| | Ours | Anthropic's |
|---|---|---|
| Personal data | Redacted before any analysis, with a token per type (name, email, phone, company, ID, address); applies to internal work too | Not mentioned |
| Per call | A summary of 200 words or fewer: profile, top 3 pains with a quote each, top 2 positives, one JTBD sentence | No per-call step |
| What counts as a theme | 3 or more calls with the same root cause, counted as "N of M calls", with the calls that contradict it; one call alone is a weak signal | "Prevalence: X of Y participants" |
| Prioritization | RICE with defined scales, then MoSCoW | Impact and effort as High, Medium, Low |
| Citations | Every claim that isn't obvious cites `(call_id @ timestamp)` | Quotes with a participant number |
| Gates before delivery | Citations, no personal data, counter-evidence shown, RICE explained, specific actions | None |
| Deliverable | A 6-slide outcome deck by default, 12–18 slides on request, on your own PowerPoint template | A markdown report |

**What the strictness buys:**

- **Findings that hold up when someone asks "how many?"** A theme needs three calls and shows its count and its contradictions, so one loud customer doesn't become a roadmap item.
- **Privacy by default.** Redaction happens before analysis, so a quote can be pasted into a deck or an issue without a second pass.
- **Priorities you can argue with.** RICE shows the reach, impact, confidence and effort behind each score, so a disagreement is about one number, not the whole list.
- **A deck that's ready to present.** Six slides, one action per finding, on your company's template.

## Where Anthropic's are better

- **Planning a study.** `design:user-research` covers more methods (card sorting, diary studies, A/B tests) with sample sizes and timings, and an interview guide with timed parts. That's why §8 sends study planning there.
- **Adapting to the stage.** On an early sketch, our 8 steps find spacing and contrast problems nobody cares about yet. Their critique matches the stage. When you want quick, loose feedback on an exploration, say so, or use theirs.
- **Connectors.** With Figma, a knowledge base or a feedback tool connected, their skills pull the design, your brand voice or support tickets in by themselves.
- **Segments and open questions.** Their synthesis has a user-segments table and a "questions for further research" section; ours puts limitations and follow-up research only in the full deck.

## The cost of being strict

Strict rules are only as good as their defaults. Our thresholds are common accessibility and usability standards, not your design system: the project's chosen library and tokens (Law 30) and the design you're given (Law 19) win over them. A rule that's wrong for your product should be changed in the skill, once, rather than argued with in every review.
