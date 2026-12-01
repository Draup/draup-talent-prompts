[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Workforce plan memo for a new capability

> **A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The business wants a new capability (generative AI, cyber, data, a new product line) and HR must say what it takes before budgets are set. Use "Build, buy or borrow a capability" for the deeper sourcing decision on a single role, and "Location decision memo" when the open question is where, not what. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 6–10 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Capability]` | generative AI engineering |
| `[Team]` | Optional: 30 people: 10 Machine Learning Engineers, 8 Data Engineers, 6 Data Scientists, 6 AI engineers |
| `[Location]` | Lisbon |
| `[Timeline]` | 12 months |
| `[Current bench]` | Optional: 12 data engineers in Porto we could reskill |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my strategic workforce planner writing a capability memo for the executive team. Use Draup for Talent for every fact.

INPUTS (edit these)
- Capability: [e.g. generative AI engineering]
- Team (optional): [up to 5 roles with headcount, e.g. 10 Machine Learning Engineers, 8 Data Engineers, 6 Data Scientists, 6 AI engineers]
- Location: [one city or country, e.g. Lisbon]
- Timeline: [e.g. 12 months]
- Current bench (optional): [people we could reskill, e.g. 12 data engineers in Porto]

STEPS
1. No team given: propose up to 5 Draup roles and headcounts, mark them "assumed" in every table and continue.
2. Resolve roles and location. If an emerging title shows only "fewer than 50" or no pay, use the closest established role and say so.
3. One lookup each, all roles, in the location: talent size (95% range, growth/yr, projected), hiring difficulty with drivers, base pay (median, 10th–90th percentile, confidence, reported salaries; under 30 salaries = indicative only).
4. Competition: postings for the roles in the location, last 12 months (sum across industries) with the IT-services and consulting share; then the top 8 posting employers.
5. Feasibility per role (editable defaults), in this order, first match wins: Hard if planned hires exceed 5% of the pool, difficulty is Very High, or there is no pool figure; Stretch at 2–5% or High difficulty; otherwise Comfortable.
6. Route per role: Buy for Comfortable; Build where my bench holds an adjacent role (my judgement: say so); Borrow (contractors or IT-services partners already hiring these roles locally) for Hard roles or anything needed within 6 months.
7. Budget: headcount × median base pay, summed (local and USD), plus a 90th-percentile case for Hard and Stretch roles. Placeholder or under-30-salary city pay: use the country figure if it rests on more salaries, labelled; if both are thin, keep it marked indicative. Phase hires by quarter: leads and Comfortable roles first.

OUTPUT
- Bottom line: 2 sentences: is the capability buildable here in time, and the biggest constraint.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The ask": headcount, annual base-pay budget (median and 90th-percentile case), timeline, contractor share.
- "Team plan": Role | Headcount | Feasibility (share of pool) | Route | Median base pay (local; USD).
- "Where it is tight": up to 3 bullets, one number each.
- "Phasing": one line per quarter.
- Gaps: internal data that would sharpen this (bench skills, time-to-fill, offer acceptance).
- Detail: Role | Talent size (range; growth) | Difficulty (band, top driver) | Pay range (confidence; salaries); then the top posting employers with type.

RULES
- The budget is annual base pay only: no bonus, equity, benefits or on-costs.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Employer lists: leave out job boards and aggregators, flag staffing firms, mark IT-services and consulting firms, and merge duplicate names.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Memo to stand up [Capability] in [Location] within [Timeline]: role mix, pool size and difficulty per role, build-buy-borrow route, annual base-pay budget (median and 90th-percentile case), quarterly hiring plan and the headcount ask.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same plan in [Second location] and compare budget and feasibility side by side.
```

```text
For the Hard roles, which adjacent roles could we reskill from, using Draup's skill lists?
```

```text
Show junior, mid and senior availability for [Role] in [Location] so we can set the seniority mix.
```

```text
Turn "The ask" and "Team plan" into one slide for the budget meeting.
```

## Tips for better results

- Give the team you actually want; when you leave it blank the memo proposes one, and leaders tend to anchor on whatever appears first.
- Brand-new job titles often have thin data; mapping them to an established role keeps the budget grounded.
- Watch the IT-services share of postings: when vendors dominate local demand, Borrow is often faster than Buy.
- Put your reskilling bench in the inputs; it is usually the cheapest route and the one leaders forget to count.

## Related prompts

- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
