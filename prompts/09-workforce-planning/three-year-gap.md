[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Three-year talent gap for critical roles

> **For up to 8 role-location lines of a multi-year plan, each line's planned hires against today's talent pool and against the new talent Draup projects the pool will add each year, with hiring difficulty, a Red/Amber/Green gap rating and one lever per stretched line.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You build a two- or three-year strategic workforce plan (for example sizing the cyber and data talent gap for 2027–2029) and need to know which lines outrun the market over the whole horizon, not just next year. Use "Stress-test our hiring plan" for a 12-month plan with budgets, "Best, base and worst hiring cases" to test volumes for one location, and "Turn a headcount target into hires" first if you only have headcount targets. | Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Plan lines]` | Data Engineer \| London \| 25 \| 30 \| 35; Cyber Security Analyst \| Krakow \| 20 \| 20 \| 20 |
| `[Plan years]` | 2027–2029 |
| `[Context]` | Optional: hires include backfill; Krakow is our lower-cost hub |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Plan lines: [Role | Location | hires per year, e.g. "Data Engineer | London | 25 | 30 | 35; Cyber Security Analyst | Krakow | 20 | 20 | 20"]
- Plan years: [e.g. 2027–2029]
- Context (optional): [e.g. "hires include backfill; Krakow is our lower-cost hub"]

STEPS
1. Resolve roles and locations to Draup's names (nearest role for a common title; say so). First pass: 4 roles in up to 2 locations; offer the rest.
2. Per location, one lookup for all its roles: talent size (95% range, projected growth per year); then one lookup per location for hiring difficulty with drivers.
3. Per role, one postings lookup across the plan locations. Draup gives average monthly postings over the last 12 months: × 12. Postings per 100 people = yearly postings ÷ talent size × 100.
4. Project each pool: end of plan year n = today's size × (1 + growth)^n. Net new supply in year n = end of year n − end of year n−1. No growth figure: "projection unknown"; hold the size flat, skip the new-supply test.
5. Per line: 3-year share of pool = all plan hires ÷ today's size; share of new supply = each year's hires ÷ that year's net new supply (show the highest); postings per 100 people vs the average of the other plan lines in the same country (skip this test, and say so, when a country has only one line).
6. Rate each line (editable defaults; first match wins):
   - Red: 3-year share of pool over 15%, share of new supply over 100% in any year, or Very High difficulty.
   - Amber: 3-year share of pool over 6%, share of new supply over 50%, High difficulty, or postings per 100 people at least 1.25× the same-country average.
   - Green: the rest; "Green (partly checked)" if a measure is missing. For a 2-year plan use 4% and 10%.
7. Per Amber or Red line, the first lever that fits, with its number: phase hires later (only when the share of new supply set the rating); move to the other location (Green there); build via reskilling or graduates (pool growing 5%+ a year); borrow via contractors or a partner (difficulty drives it).

OUTPUT
- Bottom line: 2 sentences: Red/Amber/Green counts and the line most likely to break the plan.
- Recommended next step: one action (who, what, by when) and its number.
- "Three-year gap check": Line | Plan hires, 3 years | 3-year share of pool | Peak share of new supply | Difficulty (0–10, band) · Rating. Red first.
- "Levers": Line | Lever | Number behind it.
- Gaps: growth is a modelled forecast for the whole pool, not people open to a move; check your time-to-fill, internal fill rate and attrition by role.
- Detail: per line: size (95% range), growth/yr (projected), pool and net new supply per plan year, yearly postings.

RULES
- Hires include backfill; if Context says net growth, say the gap is understated.
- Growth is a yearly average for the next 3 years: never past growth or a 3-year total; years beyond it are "outside Draup's forecast".
- A pool under 300, a 95% range wider than ±20% of the estimate, or a size Draup shows only as a band such as "< 50" (editable defaults) is "thin data": say so and never rate it Green on pool tests alone. For a banded size, skip the share calculations, write "pool under 50", rate the line Red if it plans 5 or more hires a year, and suggest the country or the nearest broader role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every role and place came back in each answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Postings (last 12 months) are demand, not hires.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For my plan [Plan lines] (role | location | hires per year) over [Plan years]: each line's 3-year share of the talent pool, share of projected new supply per year and hiring difficulty; rate Red/Amber/Green with one lever each.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the gap check with the Red lines moved to the other plan location and show what changes colour.
```

```text
Re-run the check using the lower end of each pool's 95% range as a stress case.
```

```text
For the Red lines, find the two easiest cities in the same country for each role.
```

```text
Turn the gap check into a one-slide summary for the workforce planning committee, with the levers.
```

## Tips for better results

- Run it once with total hires and once with growth-only hires: the difference shows how much of your gap is replacement.
- Small pools that grow fast often favour a graduate or reskilling route over buying in year 1.
- Keep the same role names and locations every year so you can compare this year's check with last year's.

## Related prompts

- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Best, base and worst hiring cases](../../prompts/09-workforce-planning/plan-scenarios.md): For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- [Track our critical pools quarter on quarter](../../prompts/01-talent-supply/quarterly-tracker.md): A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
