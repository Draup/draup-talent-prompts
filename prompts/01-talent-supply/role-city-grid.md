[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Size several roles across several places

> **One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning a multi-role team across several candidate locations and want every role-place pool in one view instead of five separate runs. Use "Compare one role across cities" instead when one role matters most and you want experience and tenure for each place, and "Which cities can absorb our hiring?" when the hiring number is fixed and you want a scored city recommendation. | Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, DevOps Engineer, Cyber Security Analyst |
| `[Places]` | Kuala Lumpur, Bucharest, Lisbon, Romania |
| `[Hiring plan]` | Optional: 20 Data Engineers, 10 DevOps Engineers in 18 months |
| `[Context]` | Optional: choosing where to put a 40-person data and security team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–5 job titles, e.g. Data Engineer, DevOps Engineer, Cyber Security Analyst]
- Places: [2–5 cities, metro areas or countries, e.g. Kuala Lumpur, Bucharest, Lisbon, Romania]
- Hiring plan (optional): [hires per role, e.g. 20 Data Engineers, 10 DevOps Engineers in 18 months]
- Context (optional): [e.g. "choosing where to put a 40-person data and security team"]

STEPS
1. Resolve every role and place to Draup's exact names and list them (e.g. Kuala Lumpur → Federal Territory of Kuala Lumpur, Malaysia). If a city resolves only to its country, use the country and label it country-level. First pass: 5 roles × 5 places (one lookup per place, plus name lookups); offer to run the rest.
2. For each place separately, pull Draup's talent-size estimate for all the roles in one lookup: estimate, 95% range, projected supply growth, relative standard error and profiles per role. Pull places one at a time: a combined pull adds the places together. Check that every role came back in every place.
3. Build the grid (rows = roles, columns = places); mark low-precision cells and cells with no growth figure.
4. For each role, name the deepest and the thinnest place, and its total across city-level places only (never add a country to its own cities).
5. If I gave a Hiring plan, show each role's hires as a share of each place's estimate; above 5% is a stretch (editable default).

OUTPUT
- Bottom line: 2 sentences: which place offers the most depth across my roles, which role-place cell is thinnest, and what that means for where each role should sit.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply grid": Role | up to 4 places as columns, each cell the estimate, * if low precision. Roles with the largest city-level total first; a fifth place goes under Detail.
- "Where each role fits": one line per role: deepest place (estimate, projected growth), thinnest place, and with a Hiring plan a fit or stretch verdict per place.
- Gaps: what supply data doesn't cover (pay, hiring difficulty, competition, people moving between these titles) and what to check internally (where your teams and managers sit, time-to-fill by site).
- Detail: 95% range, projected growth, relative standard error and profiles for every cell, plus any fifth place.

RULES
- Mark a cell low precision (*) if its relative standard error is above 20% or fewer than about 100 profiles sit behind it (editable defaults); never name it the deepest on size alone. If Draup shows a cell as "< 50" or below its profile count, write "not sized", never call it the thinnest, and try the nearest role once.
- Treat cells with overlapping 95% ranges as similar.
- Keep country columns as context; never rank them against cities.
- Never add different roles into one headcount: people move between these titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a Draup supply grid for [Roles] across [Places]: talent estimate per role and place with 95% range and projected yearly growth, deepest and thinnest place per role, and whether [Hiring plan] fits each pool.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add Draup's hiring-difficulty score to every cell of the grid, one place at a time.
```

```text
Add median annual base pay for each role in each place, with Draup's 10th–90th range and confidence.
```

```text
For the thinnest role-place cell, which industries hold that talent and how many people work in each?
```

```text
Split [Role] in the deepest place into junior, mid and senior bands.
```

```text
Compare these pools with job postings in the last 12 months to see which cells are most contested.
```

## Tips for better results

- List the roles you are least flexible on first; the grid then shows quickly which places can carry them.
- A place that is deep for one role and thin for another often suits a split team rather than one hub.
- Keep the same role and place names across quarterly runs so the grids stay comparable.

## Related prompts

- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Compare supply across several roles](../../prompts/01-talent-supply/compare-roles.md): A side-by-side view of 2–10 roles in one place: pool size with range, projected yearly growth, typical experience and the industries each role is concentrated in, so you can see which roles are thin and which compete for the same people.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.
- [Difficulty heatmap: roles by places](../../prompts/02-hiring-difficulty/heatmap.md): A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
