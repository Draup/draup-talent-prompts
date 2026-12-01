[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Demand grid for my roles and cities

> **One grid of up to 4 roles × 3 cities with 12-month postings, growth on last year, 6-month momentum and a Heating / Cooling / Turning / Flat status in every cell, plus each role's strongest city and each city's fastest-moving role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Building a multi-site hiring plan where every role could sit in several hubs, and you need all the combinations on one page. Use "Demand for one role, city by city" for one role in up to 5 cities with the employers behind each, "Compare demand across several roles" for roles in one place with competitors and the experience bar, and "Size several roles across several places" for talent pool size instead of postings. | Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Cloud Engineer, DevOps Engineer, Data Analyst |
| `[Cities]` | Toronto, London, Bengaluru |
| `[Context]` | Optional: our 2027 plan adds engineers in three hubs |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles, e.g. Data Engineer, Cloud Engineer, DevOps Engineer, Data Analyst]
- Cities: [2–3 cities, metros or countries, e.g. Toronto, London, Bengaluru]
- Context (optional): [e.g. "our 2027 plan adds engineers in three hubs"]

STEPS
1. Resolve each role and city to Draup's exact names (metros such as "Toronto Area, Canada"; bare city names return nothing), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 3 roles × 3 cities (9 cells, 11–14 lookups); offer the 4th role (3 more lookups).
2. Per cell (one role in one city): monthly postings for the 24 most recent complete months (no partial month), re-sorted by date. Compute last-12 and previous-12 postings, growth %, and momentum: the last 6 months vs the same 6 a year earlier. Never mix in a quick city-comparison count: it can disagree.
3. Status per cell, first match wins (editable defaults): Too few to rate = under 100 postings in either 12-month window (counts only); Turning = growth and momentum have opposite signs and differ by 10+ points; Heating = growth +10% or more; Cooling = −10% or worse; Flat = the rest.
4. Read across the grid: for each role, the city with the most postings and the rated city with the highest momentum; for each city, its share of the grid's postings and the role whose momentum moved most. If one status fills a whole row, call the shift role-wide; a whole column, city-wide; the whole grid, market-wide.
5. Hottest and coldest cells: the rated, non-thin cells with the highest and lowest momentum, with both figures.

OUTPUT
- Bottom line: 2 sentences: where demand for my roles is biggest and where it is turning, and what that means for which site takes which roles.
- Recommended next step: one action (who, by when) and the cell behind it.
- "Demand grid": rows = roles, columns = cities; each cell "postings, last 12 months · growth vs prior 12 · status". Up to 4 × 3.
- "Momentum": same grid, last 6 months vs a year earlier.
- "Read-across": one line per role (biggest city; fastest-heating city) and one per city (share of grid postings; role moving most), then the hottest and coldest cell.
- Gaps: postings show competition for talent, not the talent there, and include job-board reposts; no employers here (run "Demand for one role, city by city" for those). Check pool size, pay and requisitions first.
- Detail: monthly series per cell, in date order.

RULES
- No prior-year postings: growth "unknown"; never rate that cell Heating, Cooling or Turning, or name it hottest.
- Thin = under 300 postings in the latest 12 months (editable default): mark the cell "thin" and keep it out of hottest and coldest.
- Growth or momentum within 3 points between cells is a tie: name both.
- Never put a metro and a country in the same grid, and never add roles into one city total: Draup's roles overlap.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and city I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Demand grid for [Roles] (up to 4) × [Cities] (up to 3): postings last 12 months, growth vs prior 12, last 6 months vs a year earlier and a Heating/Cooling/Turning/Flat status per cell, with each role's strongest city.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the 4th role to the grid and update the read-across.
```

```text
For the hottest cell, run "Who is hiring this role most" and tell me who is driving it.
```

```text
Add talent pool size for every cell so I can weigh demand against supply.
```

```text
Turn the grid into a one-slide site-allocation proposal: which hub takes which roles, with the cell behind each choice.
```

```text
Re-run the grid next quarter with the same windows and tell me which cells changed status.
```

## Tips for better results

- Pick roles that share candidates; the grid then shows where the same people are most contested.
- A Turning cell is often the most useful one: the year still looks fine, but the last six months have changed direction.
- Hubs in different countries can have very different posting habits; compare a role's growth across cities rather than raw counts alone.
- If one city dominates every row, check whether a single large employer drives it with "Demand for one role, city by city".

## Related prompts

- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
