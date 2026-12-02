[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent landscape of a city or country

> **A talent landscape of one city or country across up to four roles: pool sizes and projected growth, base pay, hiring difficulty, the largest employers, living cost and country-level context, and what the place is strong and thin in.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Someone asks "what is the talent landscape in this place?" before a site review, a client pitch or a first look at a new market, and you need several roles in one view. Use "One-page city talent profile" when the place matters more than the roles, "Shortlist cities for a new hub" to choose between places, and "Talent market report for one role" to go deep on a single role. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership, Staffing & RPO Firms | Everyone | 4–6 min | Location ecosystem, Talent supply, Pay & rewards, Hiring difficulty, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Pune |
| `[Roles]` | Data Engineer, Financial Analyst, Customer Service Representative, cybersecurity |
| `[Hires per role]` | Optional: 25 |
| `[Context]` | Optional: comparing with our existing Hyderabad centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one city or one country, e.g. Pune]
- Roles: [up to 4 roles or role families, e.g. Data Engineer, Financial Analyst, Customer Service Representative, cybersecurity]
- Hires per role (optional): [team size I have in mind for each role; default: 25]
- Context (optional): [e.g. "comparing with our existing Hyderabad centre"]

STEPS (about 10 lookups)
1. Resolve Place and each role to Draup's exact names, one search per role. Draup sizes roles, not families: for a family or function, use its most representative Draup role and say which.
2. Location profile for Place: cost of living, meal for two, commute, crime and pollution where given; inflation, corporate tax, rule of law, political stability, labour freedom, time zone. Note the level beside each figure: many are country figures even for a city.
3. Place's 50 largest employers by Draup-tracked workforce. Drop universities, government bodies and defunct names, merge parent and subsidiary pairs, keep the top 10, tag each in-house, IT services or staffing.
4. One lookup, all roles: talent pool in Place: estimate, 95% range, projected supply growth.
5. One lookup, all roles: base pay in Place and, for a city, its country: median, 10th and 90th percentiles, confidence, salaries behind it.
6. One lookup, all roles: hiring difficulty in Place: score, band, driver scores.
7. Read each role, first match wins (editable defaults): "No data" = no pool returned; "Thin" = Hires per role above 2% of the pool, or range more than 25% either side of the estimate; "Contested" = difficulty 5 or higher; "Strong" = the rest.

OUTPUT
- Bottom line: 2 sentences: what this place is strong in and thin in, and the main cost or risk fact.
- Recommended next step: who does what, by when, and the number behind it.
- "Roles here" table: Role | Talent pool (95% range) | Growth/yr (projected) | Median base pay (local; USD) | Difficulty (band) and read.
- "The place" table: Measure | Value | Level (city or country) | As of. Up to 8 rows.
- "Who employs people here": top 10 employers with tracked workforce and type, one compact list.
- Strong in / thin in: up to 2 bullets each, with the figure.
- Gaps: no rents, incentives, visas or time-to-fill; employer counts cover all functions; check your own hiring results here.
- Detail: pay ranges, confidence, salaries; city vs national pay; driver scores.

RULES
- Scales: governance −2.5 to +2.5 (higher = better); crime and pollution 0–100 (higher = worse); cost of living indexed to a reference city at 100.
- Difficulty scores within 0.3 points are a tie: say so.
- Top 10 employers mostly IT services: say in-house roles compete with them.
- A country as Place has no city comparison: skip it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup talent landscape of [Place] for [Roles] (up to 4): for each role the talent pool with 95% range and projected growth, median base pay in local currency and USD, and hiring difficulty band; then the 10 largest employers, cost of living and country-level risk figures, and what the place is strong and thin in. Label every figure city or country. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Talent market report for one role" for the role marked Thin or Contested.
```

```text
Compare this landscape with [Second place] for the same roles, one table per measure.
```

```text
Which of the top 10 employers are growing here? Show hires, exits and net for the top 3.
```

```text
Turn this into a one-page market brief for my leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name roles rather than departments where you can; a family such as "cybersecurity" is sized through one representative role, so the answer tells you which role stood in.
- Set Hires per role to the team you actually plan; the Thin flag scales with it.
- For a country, the pay and pool figures are national; rerun with the one or two cities you would really hire in.

## Related prompts

- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Talent market report for one role](../../prompts/01-talent-supply/talent-market-report.md): One shareable report on a role in one place: talent pool and projected growth, experience mix, hiring demand and its trend, base pay with range and confidence, hiring difficulty with its drivers, and the top employers hiring.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
