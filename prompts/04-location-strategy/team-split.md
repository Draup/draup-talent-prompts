[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Split one team across two cities

> **A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're down to two finalist cities and neither can carry the whole team alone, or you want two sites for resilience. Use "Two cities head to head" to pick a single winner, "Can this city staff our new centre?" to test one city's full role mix, and "Which cities can absorb our hiring?" when the cities in a country are still open. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles and hires]` | Embedded Software Engineer 60, Mechanical Engineer 40, Electrical Engineer 30 |
| `[City A]` | Kraków |
| `[City B]` | Bucharest |
| `[Ramp]` | Optional: 18 months |
| `[Lead city]` | Optional: Kraków |
| `[Context]` | Optional: each site needs at least 15 people to be viable |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles and hires: [up to 4, e.g. Embedded Software Engineer 60, Mechanical Engineer 40, Electrical Engineer 30]
- City A: [first finalist, e.g. Kraków]
- City B: [second finalist, e.g. Bucharest]
- Ramp (optional): [months to full headcount; default 12]
- Lead city (optional): [where leaders and specialists sit, e.g. Kraków]
- Context (optional): [e.g. "each site needs 15+ people"]

STEPS
1. Resolve both cities and every role to Draup's exact names.
2. Per city, one pull each for all roles: talent pool (95% range, growth/yr, projected); difficulty with drivers (the country's if none, labelled); median base pay (10th–90th percentiles, confidence, salaries if given).
3. Capacity per role and city = 5% of that city's pool (2.5% if Ramp is under 12 months).
4. Split each role (rules below), total each city, and cost the split at median base pay.

OUTPUT
- Bottom line: 2 sentences: the split, the hires neither city can absorb, and what it means for the plan.
- Recommended next step: one concrete action (who, what, by when) and the number behind it.
- "Split plan": Role | City A hires | City B hires | Not placeable | Why. Largest role first, then a total row.
- "City by role": City | Role | Talent pool (95% range; growth/yr, projected) | Difficulty (0–10, band) | Median base pay (USD; confidence).
- Cost: annual base pay per city (hires × median, USD) vs placing every placeable hire in the cheaper city; placeholder-pay roles named and left out.
- Gaps: what Draup doesn't show (two-site overheads, travel, rents, incentives, offer acceptance).
- Detail: local-currency pay ranges, capacities, difficulty drivers.

RULES
- Split, in order: (1) by share of pool; (2) cap each city at its capacity, moving the excess to the other city up to its capacity; (3) the rest is "Not placeable": suggest a partner, a third city or a longer ramp; (4) if one city's USD median is 15%+ lower and it is not 1+ point harder, shift hires there up to its capacity (editable defaults).
- Under 5 hires of a role in a city: move them to the other city unless capacity forbids. Leaders and prerequisite roles in Context go to Lead city (editable defaults).
- No row, or a pool under 50: capacity 0 there, "Not in Draup". No growth figure: "Not in Draup", never 0.
- Placeholder pay (LOW confidence, under 30 salaries, a round median, near-equal 10th and 90th percentiles, or one median in both cities): "indicative", no cost shift.
- Difficulty within 0.3 points, or pools with overlapping 95% ranges, are ties.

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
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Split a team of [Roles and hires] between [City A] and [City B]: per role, hires each city can take within a safe share of its talent pool, base pay, difficulty, the split's cost and any hires neither can absorb.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with an 18-month ramp and show how the "Not placeable" row changes.
```

```text
For the hires neither city can absorb, run "Who could build our centre for us?" in [City A].
```

```text
Add [City C] as a third site for the roles that can't be placed and re-split.
```

```text
Run "Find a leader for the new centre" in [Lead city].
```

```text
Turn this into a one-slide two-site plan for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Two sites rarely halve a hiring problem: a role that is thin in both cities often needs a partner or a longer ramp as well.
- Keeping each role to a small share of each local pool usually protects time-to-fill and pay; the 5% cap is a starting point you can change.
- Putting leads and specialists in one city often makes the second site easier to run; name it as Lead city.
- Pay gaps between two cities can be large; check that both medians rest on enough salaries before the cost line drives the split.

## Related prompts

- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
