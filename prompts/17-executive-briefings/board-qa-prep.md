[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Board Q&A prep for a talent paper

> **The 8 questions directors are most likely to ask about your talent paper, each with a one-line answer backed by a re-checked Draup number (window and unit) or a clear "internal data needed" marker, plus the 2 questions the paper should answer before it goes out.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The week before a board or committee meeting, once the paper is drafted. Use "Turn any answer into a slide" to build the slide itself, and "Answer a leader's talent question" for one question a leader has already asked. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Paper]` | paste the paper, or "the answer above" |
| `[Audience]` | board people and risk committee |
| `[Known director concerns (optional)]` | one director keeps asking about AI and job cuts |
| `[Context (optional)]` | first talent paper since the new CEO joined |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my challenger preparing me for directors' questions on a talent paper. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Paper: [paste the paper, or "the answer above"]
- Audience: [e.g. board people and risk committee; default: non-executive directors without an HR background]
- Known director concerns (optional): [e.g. "one director keeps asking about AI and job cuts"]
- Context (optional): [e.g. "first talent paper since the new CEO joined"]

STEPS
1. List the paper's claims: every number, comparison, recommendation and ask, each with its unit, window and place.
2. Draft the 8 questions directors are most likely to ask, covering: the weakest number (small base, thin data, wide range); "compared with what?"; cost; the risk if we're wrong; timing; what competitors are doing; the option we didn't recommend; my known concerns. Phrase them as a director would.
3. If Draup can answer a question, choose the one lookup that does (6 at most in total): e.g. hiring difficulty with drivers, talent size and projected growth, base pay range, postings over two equal windows, top posting employers, a company's talent flow.
4. Pull them, matching the paper's windows. Where a question re-tests a number in the paper, mark it Confirmed (same, or inside the stated range), Updated (new value) or Not re-checked (why, e.g. undated window).
5. Write a one-line answer per question: the answer, then the number (window, unit). If only internal data can answer (time-to-fill, offer acceptance, cost of vacancy, our attrition, budget), write "Internal: [what to bring]" instead of guessing.
6. Pick the 2 questions the paper should answer before it goes out, and draft one sentence to add for each.

OUTPUT
- Bottom line: 2 sentences: how well the paper will stand up to questioning and the one weak point to fix first.
- Recommended next step: the edit to make (what, where, by when) and the number that supports it.
- "Likely questions": # | Question | One-line answer (number, window) | Source (Draup or Internal). 8 rows, hardest first.
- "Fix before it goes out": 2 bullets: question → sentence to add.
- Gaps: questions only internal data can answer, and what to bring to the meeting.
- Detail: "Number check": Number in the paper | Re-checked value | Status.

RULES
- Answer only what Draup or the paper supports; never invent a figure to make an answer sound complete.
- If a re-check changes a number that drives the recommendation (e.g. a market's rating flips), say so in the Bottom line.
- Phrase questions neutrally: tough but fair, no "gotcha" framing.
- Never round in a way that changes a ranking or turns "similar" into "bigger".
- Fewer than 100 postings or 30 moves behind a figure: say the base is small.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 are a tie.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Job postings: state the window; growth compares two equal windows. Talent flow counts job moves, not people, over the 12 months ending about 3 months ago.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Prepare me for directors' questions on [Paper] for [Audience]: the 8 likeliest questions, a one-line answer each with a re-checked Draup number or an internal-data marker, and 2 fixes to make before it goes out.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft the two sentences to add to the paper and show where each goes.
```

```text
Give me a 30-second spoken answer for the hardest question, with the one number to quote.
```

```text
Which of these questions would a director with a finance background push hardest on, and what extra number would settle it?
```

```text
Turn the questions and answers into a one-page appendix for the board pack. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the final draft, not an early one; the re-checks matter most just before the paper is locked.
- Add the questions a particular director always asks; preparing for the known concern often matters more than the clever one.
- An "Updated" number a week before the meeting is a gift; it is far worse to hear it from a director.
- Keep the internal-data markers honest; bringing your own time-to-fill or attrition figure usually closes the question faster than market data.

## Related prompts

- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- [Answer a leader's talent question](../../prompts/17-executive-briefings/leader-question.md): A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.
- [Industry talent outlook for the board](../../prompts/14-industry-outlook/board-outlook.md): A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.
- [Turn a headcount target into hires](../../prompts/09-workforce-planning/headcount-to-hires.md): From today's and target headcount per role, the hires you actually need (growth plus backfill for attrition), a first Green/Amber/Red check of each line against its talent pool and hiring difficulty, the base-pay cost at market median, and plan lines ready to paste into a stress test.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_job_post_ym`, `talent_demand_top_companies_v3`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `exec-board-qa-prep`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
