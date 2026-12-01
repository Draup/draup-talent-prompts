[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# One-page city talent profile

> **A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Someone asks "what do we know about this city?" before a visit, board discussion or site decision. Use "Site-visit briefing for one city" when you're about to visit and want questions to ask, "Shortlist cities for a new hub" to rank several cities, and "Country risk screen" when the question is about the country rather than a city. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | Everyone | 2–4 min | Location ecosystem, Company workforce, Talent supply, Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Guadalajara |
| `[Roles]` | Optional: Java Developer, Data Analyst |
| `[Industry]` | Optional: automotive |
| `[Context]` | Optional: board asked for a one-pager before the site visit |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Guadalajara]
- Roles (optional): [up to 3, e.g. Java Developer, Data Analyst]
- Industry (optional): [e.g. automotive]
- Context (optional): [e.g. "site-visit one-pager"]

STEPS
1. Resolve the city (metro and country) and roles to Draup's exact names.
2. Pull the city's location profile; note whether each figure is city- or country-level.
3. Population, labour force, unemployment, median age and female workforce share (most cities have none: use the country's).
4. Pull the city's 50 largest employers by Draup-tracked workforce (Industry only, if given). Drop universities, government bodies, self-employed placeholders, dealers and retail outlets (unless Industry is retail) and defunct or merged names; merge duplicates and parent/subsidiary pairs.
5. Roles (if given), one pull each: talent pool; median base pay with national median; hiring difficulty (the country's if the city has none, labelled).

OUTPUT
- Bottom line: 2 sentences: what kind of talent market this is and the main reason for or against it.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "The place": Measure | Value | Level (city/country) | As of. Up to 13 rows: cost of living (index, band), meal for two, commute, crime, population, median age, female workforce share, unemployment, inflation, corporate tax, rule of law, political stability, time zone.
- "Who employs people here": Employer | Tracked workforce in city | Likely type (in-house, IT services/outsourcing, staffing, public sector; by name). Top 10 (in Detail if roles are given).
- "Your roles here" (if given): Role | Talent pool (range; growth/yr, projected) | Median base pay (local; USD; confidence) | vs national median | Difficulty (band).
- Gaps: what Draup doesn't cover (rents, incentives, visas).
- Detail: governance trends, employers, removals.

RULES
- Scales: governance −2.5 to +2.5 (higher = better); labour freedom 0–100 (higher = more flexible); civil liberties 1–7, crime and pollution 0–100 (higher = worse); cost of living indexed to a reference city at 100. Bands describe size, not good or bad.
- A role pool under 50 or with no range is "too thin to estimate"; its pay and difficulty are unreliable.
- City and national medians more than 40% apart: show both and flag a possible data issue; identical: the city figure is probably the national one (editable default).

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
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
One-page Draup profile of [City]: cost of living, safety, commute, country governance, tax and inflation (each labelled city or country), top 10 employers after cleaning, and pool, pay and difficulty for [Roles].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Compare this city with [City B] using "Two cities head to head".
```

```text
Show the 10 companies posting most for [Role] here in the last 12 months.
```

```text
Re-run the employer list for [Industry] only (for an engineering hub, try Product Engineering Services to see the engineering-services firms).
```

```text
Build the full visit pack with "Site-visit briefing for one city". Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Add an industry filter: the all-industry list is often led by universities, public bodies and contract manufacturers.
- Every figure says whether it is city or country level; many smaller cities only have quality-of-life figures of their own.
- Add your top 2–3 roles: a city's profile matters less than whether your people are there.
- Draup's role names are specific; if a role comes back missing, the answer retries with the closest Draup name and says which it used.

## Related prompts

- [Site-visit briefing for one city](../../prompts/04-location-strategy/site-visit.md): A one-page brief to take on a site visit: the talent picture for your roles, the employers and hirers you'd meet or compete with, the last 90 days' openings and layoffs, place facts, and questions to ask agencies, universities, peer employers and the city's investment agency.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
