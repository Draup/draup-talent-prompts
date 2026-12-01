[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Ask Draup anything

> **A direct, sourced answer to any talent, pay, hiring or workforce question in your own words, with the library's data rules applied, and a pointer to the detailed prompt that goes deeper.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When no prompt in the library fits what you need, or you just want to ask a question. Use a specific prompt instead when one matches: it asks for exactly the right data and gives a fuller answer. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Pay & rewards, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My question]` | is it easier to hire data engineers in Pune or Hyderabad, and what would each cost? |
| `[Roles]` | Optional: Data Engineer |
| `[Places]` | Optional: Pune, Hyderabad |
| `[Companies]` | Optional: websites, up to 4 |
| `[Decision I'm making]` | Optional: where to open 30 new roles next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- My question: [anything about talent supply, pay, hiring difficulty, hiring demand, skills, locations, talent competitors or a company's workforce, e.g. is it easier to hire data engineers in Pune or Hyderabad, and what would each cost?]
- Roles (optional): [up to 4, e.g. Data Engineer]
- Places (optional): [up to 5 cities or countries, e.g. Pune, Hyderabad]
- Companies (optional): [websites, up to 4]
- Decision I'm making (optional): [e.g. where to open 30 new roles next quarter]

STEPS
1. Restate my question in one line and say which kinds of Draup data can answer it: talent pool size and projected growth, experience and gender mix, base pay, hiring difficulty, job postings (who is hiring, skills, trend), talent moving between companies, employer-brand scores, location cost and risk, universities, company hiring and sites, or news. If part of it can't be answered from Draup (for example time-to-fill, total compensation, internal HR data or individual candidates), say which part before you start.
2. Match every role, skill, place and company in my question to Draup's exact names and tell me the names you used. A common job title may not be a Draup role: use the nearest role and say so. Countries in full. Companies by website; check the name returned is the company I meant.
3. Plan the smallest set of lookups that answers the question: about 8 for one role and place; for a comparison, about 3 lookups per place (hiring difficulty and talent pool one place at a time; pay for all places in one lookup, plus one per place if I need the salary count), capped at 4 roles and 5 places in the first pass. Say what you left out.
4. Run the lookups. After each one, check that every role and place I asked about came back; a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with Draup's closest spelling, then write "Not in Draup".
5. Answer the question directly from what you found. Where two figures disagree, show both and say why they can differ.
6. If my question matches a more detailed prompt in the Draup Talent Prompt Library (for example a talent-pool size, a pay range, a hiring-difficulty comparison or a city shortlist), name it at the end so I can run it next.

OUTPUT
- Bottom line: 2 sentences that answer the question and say what it means for my hiring or workforce decision.
- Recommended next step: one action (who does what, by when) and the single number that justifies it.
- The evidence: one table of at most 5 columns and 10 rows, with a unit and a time window on every figure.
- What I couldn't answer: the parts of the question Draup doesn't cover.
- Gaps: what to check in your own HR data.
- Go deeper: the one library prompt that fits best, by title.

RULES
- Answer the question I asked, not a general profile of the role or place.
- Never fill a gap from memory or outside knowledge. If I ask for an opinion, label it as yours and keep it apart from the facts.
- Scores within 0.3 points are a tie: say so instead of ranking.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, Draup's confidence level and the salaries behind it. Under 30 salaries is indicative only. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Pull one place per lookup; a lookup with several places adds them together.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Job postings cover about the last 12 months. Leave out job boards, flag staffing firms, and separate IT-services employers from companies hiring for themselves.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago; drop the company's own subsidiaries.
- People data is aggregate only: never output individuals' names, profiles or contact details; gender is inferred with an unknown share; never infer ethnicity or other protected traits.
- Label every location figure city-level or country-level.
- Phone-first: Bottom line and Recommended next step first; one table up front; keep to about 400 words including the table, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Using Draup for Talent only, answer: [My question]. Bottom line first, then a next step with the number behind it, then one table with a unit and time window on every figure. Write "Not in Draup" for anything Draup doesn't cover; never fill gaps from memory.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Go one level deeper on the first row of the table.
```

```text
Turn this answer into a three-sentence note I can send to the hiring manager.
```

```text
Which prompt in the Draup Talent Prompt Library would give me a fuller version of this answer?
```

## Tips for better results

- The more specific the question, the better: name the role, the place and the decision.
- Draup has no time-to-fill, total compensation or internal HR data; the assistant will say which part it can't answer before it starts.
- If the answer is thin, run the detailed prompt it suggests under "Go deeper".

## Related prompts

- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
