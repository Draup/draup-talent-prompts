[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Two cities head to head

> **A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're down to two cities for a team. Use "Shortlist cities for a new hub" for three or more candidates, "Split one team across two cities" if neither city can carry the whole team, and "Is our current site getting harder?" when one of the two is where you already are and you want a health check first. | Location Strategy & GCC, Workforce Planner & People Analytics, Total Rewards & Compensation, CHRO & HR Leadership | Everyone | 4–6 min | Talent supply, Pay & rewards, Hiring difficulty, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City A]` | Charlotte |
| `[City B]` | Atlanta |
| `[Roles]` | Cyber Security Analyst, Data Analyst |
| `[Headcount]` | Optional: 25 Cyber Security Analysts, 40 Data Analysts |
| `[Weights]` | Optional: supply 30, pay 25, difficulty 25, competition 10, cost of living 10 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City A: [e.g. Charlotte]
- City B: [e.g. Atlanta]
- Roles: [up to 3, e.g. Cyber Security Analyst, Data Analyst]
- Headcount (optional): [planned hires per role, e.g. 25 and 40]
- Weights (optional): [default supply 30, pay 25, difficulty 25, competition 10, cost of living 10]

STEPS
1. Resolve both cities and all roles to Draup's exact names.
2. Per city, one pull each for all roles: supply (pool, 95% range, growth/yr, projected); pay (median annual base, 10th–90th percentiles, confidence, salary count); difficulty with drivers.
3. Competition: per role, postings in both cities (Draup gives the monthly average over the last 12 months; × 12 for the year). People per monthly posting = pool ÷ monthly postings (higher = less crowded).
4. Place: cost of living, crime, commute, unemployment and population (labelled country figures where a city has none).

OUTPUT
- Bottom line: 2 sentences: the winner, the margin and what it means for the team plan.
- Recommended next step: one concrete action (who tests what, by when) and the data point behind it.
- "Head to head": Factor | City A | City B | Edge. Rows: pool, growth/yr (projected), median base pay, difficulty, postings/month, people per monthly posting, cost of living, commute, crime. Show the largest role's values (others in "Per role"); roll up by planned headcount (equal if none) only in the scores.
- "Per role": Role | Pool A / B | Median pay A / B | Difficulty A / B.
- "Verdict": overall winner, weighted score and the single factor that would flip it.
- Gaps: what Draup doesn't cover (rents, incentives, local taxes); check your time-to-fill and offers.
- Detail: pay ranges, salary counts, postings, scoring sheet.

RULES
- Score each factor 0–10: better city 10, the other 10 × weaker ÷ stronger (inverted for pay, difficulty and cost of living).
- Call it a tie when pay or pool differ by under 5%, difficulty by under 0.3 points, or the 95% ranges overlap (editable defaults).
- Under 10 people per monthly posting = crowded; under 10 postings a month: count only (editable defaults).
- Pay on under 30 salaries, LOW confidence or equal 10th and 90th percentiles is a placeholder: flag it and score pay a tie; 30–99 salaries: "thin".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months unless I give dates; city posting counts include every posting company.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[City A] vs [City B] for [Roles]: talent pool and growth, median base pay, hiring difficulty, postings per month, people per posting and cost of living; winner per factor and overall, weighted [Weights].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a third city: [City C].
```

```text
Show the 5 companies posting most for [Role] in each city in the last 12 months, job boards excluded.
```

```text
Cost the full team in each city at the median base pay.
```

```text
Run "Location decision memo" for these two cities for the location committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give planned hires per role so the roll-up reflects the team you'll actually build.
- People per monthly posting is a quick crowding check; pair it with your own time-to-fill in each city.
- Overlapping 95% ranges mean the supply difference may not be real; let pay or difficulty decide.
- Small pay gaps are usually noise; the answer calls anything under 5% a tie.

## Related prompts

- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Split one team across two cities](../../prompts/04-location-strategy/team-split.md): A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.
- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Offshoring savings on base pay](../../prompts/03-pay-benchmarks/offshoring-savings.md): A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
