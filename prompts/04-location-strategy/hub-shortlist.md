[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Shortlist cities for a new hub

> **A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're choosing where to put a new team or hub and have 3–4 candidate cities (more on request). Use "Two cities head to head" once you're down to two finalists, "Which cities can absorb our hiring?" or "Cheaper second-tier cities in a country" when you don't have a candidate list yet, and "Can this city staff our new centre?" once a city is picked. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Total Rewards & Compensation | Everyone | 4–6 min | Talent supply, Pay & rewards, Hiring difficulty, Location ecosystem, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Financial Analyst |
| `[Headcount mix]` | Optional: 30 Data Engineers, 20 Financial Analysts |
| `[Candidate cities]` | Kraków, Lisbon, Bucharest, Budapest |
| `[Weights]` | Optional: supply 35, pay 25, difficulty 25, cost of living 15 |
| `[Context]` | Optional: must overlap UK working hours; we already have 40 people in Lisbon |
| `[Industry]` | Optional: Insurance (adds a peer-centre count) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 3 (3 roles: 3 cities per pass), e.g. Data Engineer, Financial Analyst]
- Headcount mix (optional): [hires per role, e.g. 30 and 20]
- Candidate cities: [up to 4, e.g. Kraków, Lisbon, Bucharest, Budapest]
- Weights (optional): [default supply 35, pay 25, difficulty 25, cost of living 15]
- Industry (optional): [e.g. Insurance; adds a peer-centre count]
- Context (optional): [e.g. "UK-hours overlap"]

STEPS
1. Resolve roles and cities to Draup's exact names.
2. Supply: per city, one pull for all roles: pool, 95% range, growth/yr (projected).
3. Pay: per role, one pull across all cities: median, 10th–90th percentiles, confidence.
4. Difficulty: per city, one pull for all roles; where a city has none for a role with usable data, use the country's, labelled.
5. Place: cost of living, crime and commute per city, with each city's country in the same pull (a city left out has no figures: use its country, labelled). With Industry, after scoring, count companies whose main industry is Industry with a capability centre in the top 2 cities (one lookup each; context only; on a zero, retry the wider area).
6. Score each criterion 0–10: best city 10, others in proportion (pool: 10 × value ÷ best; pay, difficulty, cost of living: 10 × best ÷ value); within 5% (difficulty: 0.3 points) both take the higher score. Weight roles by headcount mix (equal if none), then apply weights.

OUTPUT
- Bottom line: 2 sentences: the city to back, the runner-up and what it means for the plan.
- Recommended next step: one action (who validates what, by when) and the number behind it.
- "Shortlist": Rank | City | Score (0–10) | Strongest factor | Weakest factor.
- "By role": City | Role | Talent pool (95% range; growth/yr, projected) | Median base pay (USD; confidence) | Difficulty (0–10, band). Up to 10 rows.
- Gaps: rents, incentives, visas, labour law.
- Detail: local-currency pay ranges, labelled place figures, scoring sheet; with Industry, peer-centre counts (companies, not jobs or people).

RULES
- "Thin": a role's pool under 10 × its planned hires (editable default). A city thin for the biggest role can't rank first; if all are, rank on score and suggest splitting roles.
- No usable data for a role in a city (no row, or a pool under 50 after the retry): supply 0; pay and difficulty "unknown", other weights scaled up; say so in the Bottom line.
- A city lacking usable supply, pay or difficulty for most roles despite many Draup profiles has a city-level data gap, not a talent shortage: don't rank it; show its country figures labelled "country, not comparable with cities" and suggest "Nearshore options for a high-cost home team".
- Placeholder pay (LOW confidence, round median with narrow range, a 10th percentile at the median or near the 90th, or one median in several cities): flag "indicative", score 5; if only one city has usable pay for a role, all score 5.
- Within 0.5 points: a tie; name the tie-breaker.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and industry to Draup's exact name and say which was used. A missing row means not recognised or no data, not zero: say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "median annual base pay, PLN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Label every location figure city or country.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Candidate cities] for a hub hiring [Roles] (hires per role: [Headcount mix]; weights: [Weights]; if not given, use supply 35, pay 25, difficulty 25, cost of living 15). Look up talent pool and hiring difficulty one city at a time (several cities in one lookup come back added together, or as one city only). Per city and role show the talent pool with its 95% range and projected growth, median annual base pay in local currency and USD with confidence, and hiring difficulty (0–10, higher = harder); per city show cost of living, labelled city or country. Never rank on LOW-confidence pay or pay whose 10th and 90th percentiles are equal. Scores within 0.5 points are a tie. If a city has no talent pool, pay or difficulty figure for a role, write "Not in Draup", keep that city out of the ranking and say it is a data gap, not a talent shortage. Flag pools under 10 times the hires, show how you scored, and name the city to visit first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Plan how to split [Role] between the top two cities with "Split one team across two cities".
```

```text
Cost the full team in the top two cities with "Team cost across three locations".
```

```text
Run "Two cities head to head" on the top two cities.
```

```text
Run "Can this city staff our new centre?" for the winning city with our full role mix.
```

```text
Turn this into a one-slide summary for our location committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give the headcount mix: a city that is deep for your smaller role but thin for your biggest one often looks better than it is.
- Cities can resolve to a wider metro or county area; the answer says which name was used, so check it matches the place you mean.
- Treat scores within half a point as a tie and let a visit, rents or incentives decide.
- Projected supply growth is often a good tie-breaker for a hub you plan to grow for years.

## Related prompts

- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
