[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Monthly watch on our candidate cities

> **A monthly update on 2–4 cities you are deciding between: last month's postings for your roles against each city's monthly average, 3-month momentum, new centre openings and layoffs in the last 45 days, a flag per city and whether anything should change the shortlist.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly during a 3–6-month site decision. Use "Centre openings by industry or place" for a country-wide openings scan, "Demand for one role, city by city" for a 24-month demand trend and who drove it, and "Weekly talent sweep of my competitors" to follow companies rather than cities. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership | Everyone | 2–4 min | Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Cities]` | Kraków, Bucharest, Porto |
| `[Roles]` | Embedded Software Engineer, Electrical Engineer |
| `[News window]` | Optional: 45 days |
| `[Last month's watch]` | Optional: paste last month's City watch table |
| `[My company]` | Optional: Fabrikam Manufacturing |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [2–4 candidate cities, e.g. Kraków, Bucharest, Porto]
- Roles: [1–2 roles you'd hire most, e.g. Embedded Software Engineer, Electrical Engineer]
- News window (optional): [default 45 days; up to 90]
- Last month's watch (optional): [paste last month's "City watch" table to compare]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]

STEPS
1. Resolve the cities and roles to Draup's exact names (some cities resolve to a wider area: say so).
2. Postings: per city, one pull of monthly postings for the roles combined over the last 12 months. Sort by month. Drop the current month if it isn't complete, and any stub month at the start of the series.
3. For each city: last complete month; the average of the other complete months; momentum = average of the last 3 complete months vs the 3 before.
4. News: one search across all the cities over the News window for centre setups and expansions and for layoffs. Keep items that name the company and one of the cities; drop duplicates, logistics or retail openings unless they hire my roles, and My company.
5. Give each city a flag (rules below). If I pasted last month's watch, mark what changed.

OUTPUT
- Bottom line: 2 sentences: whether anything this month should change the shortlist, and which city moved most.
- Recommended next step: one concrete action (e.g. move a site visit forward, brief an agency on released talent) and the data point behind it.
- "City watch": City | Postings, last complete month (vs monthly average) | Momentum, 3 months vs prior 3 (%) | Openings / layoffs kept (News window) | Flag. One row per city.
- "What happened": Date | City | Company | Opening, expansion or layoff (jobs as reported). Up to 8, newest first.
- Changes since last month (if pasted): one line per city whose flag changed.
- Gaps: what Draup doesn't show (pay movement month to month, office or incentive news, unannounced hiring); check your own pipeline numbers.
- Detail: monthly series per city, months and news dropped.

RULES
- Momentum: Up at +15% or more, Down at −15% or less, else Flat. A city averaging under 10 postings a month is "too few to read" for momentum (editable defaults).
- Spike: a last complete month above 1.5 × the monthly average is a spike; name it, but don't call a trend on one month.
- Flag, checked in order, first match wins: Too few to read (under 10 postings a month and no news kept); Heating (momentum Up and at least one opening kept); Busier (momentum Up, or 2+ openings kept); Talent released (a layoff kept and momentum not Up); Cooling (momentum Down); else Steady (editable defaults).
- A layoff is a sourcing opportunity: name the roles it may release only if the news does.
- Posting counts are a direction check, not market size: never rank cities on them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Job postings: say the months covered, merge duplicate names, and leave out job boards and aggregators.
- News: state the window (45 days by default here, up to 90). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported"; if sources conflict, say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly watch on [Cities] for [Roles]: last month's postings vs each city's average, 3-month momentum, openings and layoffs in the last 45 days, a flag per city, and whether the shortlist should change.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies drove the change in [City] last month? Show the top 5 posting for [Role].
```

```text
Compare with last month's watch: [paste table].
```

```text
For the layoff in [City], which of our roles might it release?
```

```text
Re-run "Shortlist cities for a new hub" if any city is now flagged Heating or Cooling.
```

## Tips for better results

- Run it on the same day each month with the same roles so the numbers line up.
- One month is noise; the momentum column smooths it, so act on two months in a row.
- Layoff news often reaches Draup before candidates reach the market; brief your agency the same week.
- Keep last month's table and paste it in; the answer then shows only what changed.

## Related prompts

- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Site-visit briefing for one city](../../prompts/04-location-strategy/site-visit.md): A one-page brief to take on a site visit: the talent picture for your roles, the employers and hirers you'd meet or compete with, the last 90 days' openings and layoffs, place facts, and questions to ask agencies, universities, peer employers and the city's investment agency.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
