[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which cities can absorb our hiring?

> **A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The hiring number is fixed but the city is open, for example "where in Germany can we add 60 mechanical engineers?". Use "Team cost across three locations" when you've narrowed it to 2–3 sites and need a mixed team's cost, and "Shortlist cities for a new hub" when you already have candidate cities and want cost of living in the score. | Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader | Everyone | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Mechanical Engineer |
| `[Country]` | Germany |
| `[Planned hires]` | 60 in 12 months |
| `[Must-include cities]` | Optional: Munich, Berlin |
| `[Pay ceiling]` | Optional: EUR 85,000 median base |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Mechanical Engineer]
- Country: [e.g. Germany]
- Planned hires: [e.g. 60 in 12 months]
- Must-include cities (optional): [e.g. Munich, Berlin]
- Pay ceiling (optional): [median annual base you can pay, e.g. EUR 85,000]

STEPS
1. Resolve the role, country and any must-include cities.
2. Pull the top 10 locations for the role in the country, ranked by talent size, with median base pay. Use the location names exactly as listed (some appear as wider areas, not cities). Ignore this ranking's own difficulty figure; it differs from the score in step 3.
3. Keep the 4 largest pools plus any must-include city (5 at most; offer the rest). For each, pull talent size with the 95% range and projected growth per year, and the hiring-difficulty score with its drivers (one location per lookup).
4. Pull base pay for the role across the shortlisted cities in one lookup (median, 10th–90th percentile, confidence).
5. Calculate the plan as a share of each pool, then score each city 0–100 on four measures, each scaled against the best city (= 100; negative growth = 0): pool size 35%, hiring difficulty 30% (lower is better), median pay 20% (lower is better), projected growth 15% (editable weights). Drop cities above my pay ceiling.
6. Recommend a primary city. If no single city keeps the plan at 2% of its pool or less, propose a split across the top 2–3.

OUTPUT
- Bottom line: 2 sentences: the best city (or split) and the trade-off it involves.
- Recommended next step: one action (who, what, by when) and its justification.
- "City shortlist": City | Talent size (growth/yr, projected) | Difficulty (0–10, band) | Median base pay (local, USD) | Plan as % of pool. Ranked by score.
- "Suggested split": City | Hires | % of its pool | Why.
- Gaps: what Draup doesn't cover here (office costs, incentives, language needs, your existing sites); offer a city profile for the winner.
- Detail: 10th–90th percentile and confidence per city; scores by measure.

RULES
- Absorption: Green up to 2% of a city's pool, Amber 2–5%, Red over 5% (editable defaults).
- A city with Very High difficulty can't be the primary city, whatever its score.
- A city missing a measure (no difficulty score, no growth figure) is scored on the others with the weights rescaled; say so; it can't be the primary city unless it also has the largest pool.
- If pay confidence is low or the 10th percentile looks implausible, mark that city's pay indicative and don't let it decide the ranking.
- If the country has fewer than 3 cities with data for the role, say so and offer to widen the role or the region.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Difficulty scores within 0.3 points are a tie: say "no meaningful difference" and decide on pool size or pay instead.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which cities in [Country] can absorb [Planned hires] [Role]? Rank the top 5 by talent pool, projected supply growth, hiring difficulty and median base pay; show the plan as % of each pool and suggest a split.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Profile the top city: cost of living, corporate tax, governance and the biggest local employers.
```

```text
Which employers in the top two cities post the most jobs for this role, and are any of them shrinking?
```

```text
Run the same shortlist for [Second country] and compare the two winners.
```

```text
Cost a team of [Team mix] in the top three cities at median base pay.
```

## Tips for better results

- Draup sometimes files talent under a wider area rather than a city; use the names the ranking returns rather than your own spelling.
- Weights are a judgement call: raise the difficulty weight if speed matters more than cost.
- If a broad role looks thin, try sibling roles too; Draup often splits broad occupations into several specific roles.

## Related prompts

- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Split one team across two cities](../../prompts/04-location-strategy/team-split.md): A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
