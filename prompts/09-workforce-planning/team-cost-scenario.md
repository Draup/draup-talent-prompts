[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Team cost across three locations

> **A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're choosing where to place a new team or capability-centre pod and finance wants base-pay cost next to hiring risk. Use "Which cities can absorb our hiring?" instead when you don't have a shortlist of locations yet. | Workforce Planner & People Analytics, Total Rewards & Compensation, Location Strategy & GCC | Everyone | 4–6 min | Pay & rewards, Talent supply, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Team]` | Data Engineer x12, Business Analyst x6, Quality Assurance Engineer x8 |
| `[Locations]` | Pune, Manila, Krakow |
| `[Summary currency]` | USD |
| `[Cost loading]` | Optional: 1.3x base for benefits and employer taxes |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-cost analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Team: [roles and headcount, up to 4 roles in the first pass (offer the rest), e.g. Data Engineer x12, Business Analyst x6, Quality Assurance Engineer x8]
- Locations: [exactly 3 cities or countries, e.g. Pune, Manila, Krakow]
- Summary currency: [e.g. USD]
- Cost loading (optional): [a multiplier on base pay for benefits and employer costs, e.g. 1.3x; default: none]

STEPS
1. Resolve every role and the 3 locations; say which names were used.
2. For each location, pull base pay for all roles in one lookup: median, 10th–90th percentile, confidence and number of salaries. If a role's confidence is low, it rests on under 30 salaries, or its 10th percentile equals its 90th percentile or looks implausible, also pull the country-level figure for that role and use whichever rests on more salaries, saying which.
3. For each location, pull talent size (95% range, projected growth per year) and the hiring-difficulty score for all roles. If a pool looks implausibly small for a large city, say so and check the country's top locations for that role.
4. Calculate per role and location: payroll = headcount × median base; plan as % of pool; difficulty band. Total each location in local currency and in the summary currency using Draup's exchange rate. Add a stretch case at the 90th percentile for a senior-heavy team.
5. Recommend the cheapest location where no role is Red. If every location has a Red role, propose a split that moves the Red role elsewhere.

OUTPUT
- Bottom line: 2 sentences: the recommended location (or split), its annual base payroll and its hiring risk.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Scenario summary": Location | Annual base payroll (summary currency) | vs cheapest | Roles at risk (Red/Amber) | Verdict. Three rows.
- "Role by role": Role | each location's cell: median base (summary currency) · % of pool · difficulty band.
- Gaps: what Draup doesn't price (bonus, benefits, employer taxes, facilities, ramp-up); apply my cost loading only if I gave one, labelled.
- Detail: per location: Role | Median base, local (10th–90th percentile) | Confidence (salaries) | Talent size (95% range) | Growth/yr (projected).

RULES
- A role is Red in a location when the plan is over 5% of its pool or difficulty is 7+; Amber at 2–5% or difficulty 5–6.9; otherwise Green (editable defaults).
- Totals are base pay only; never present them as total cost of employment.
- Treat a cost gap under 10% between locations as a tie and decide on hiring risk instead (editable default).
- Don't mix city and country pay in one total without saying which roles use which.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Cost [Team] in [Locations]: annual base payroll per location (local and [Summary currency]), each role's share of the local pool and hiring difficulty, and the recommended location or split. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the scenario with [Fourth location] replacing the most expensive one.
```

```text
Show the payroll if we hire 30% juniors at Draup's modelled junior median.
```

```text
Profile the recommended location: cost of living, corporate tax, governance and the biggest local employers.
```

```text
Turn the scenario into a one-page cost memo for finance, clearly labelled base pay only.
```

## Tips for better results

- Base pay is usually the biggest single cost line but not the only one; add your own loading for benefits and employer taxes.
- Low-confidence city pay is common in smaller markets; the country figure is often the steadier planning number.
- If one role is the only Red, consider hiring just that role in a bigger hub rather than moving the whole team.

## Related prompts

- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.
- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [One-city centre business case](../../prompts/04-location-strategy/centre-business-case.md): A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
