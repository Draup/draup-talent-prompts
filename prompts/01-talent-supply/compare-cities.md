[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare one role across cities

> **A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You already have a shortlist of places (in one country or several) and need a like-for-like supply comparison. Use "Where the talent sits in a country" instead when you don't yet know which cities to consider, and "Size several roles across several places" when several roles must be sized at once. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Java Developer |
| `[Places]` | Kraków, Guadalajara, Manila, Vietnam |
| `[Hiring need]` | Optional: 35 hires in 18 months |
| `[Context]` | Optional: shortlist for a 120-person engineering centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Java Developer]
- Places: [2–6 cities, metro areas or countries, e.g. Kraków, Guadalajara, Manila, Vietnam]
- Hiring need (optional): [e.g. 35 hires in 18 months]
- Context (optional): [e.g. "shortlist for a 120-person engineering centre"]

STEPS
1. Resolve the role and each place to Draup's exact names and list them (e.g. Manila → National Capital Region, Philippines). If a city resolves only to its country, use the country, label the row "country-level" and say so. First pass: up to 5 places (about 12 lookups); offer to run the rest.
2. For each place separately, pull Draup's talent-size estimate: estimate, 95% range, projected supply growth, relative standard error and profiles. Pull places one at a time: a combined pull adds them together.
3. For each place, pull the experience mix: median experience, median tenure at current employer, and % of profiles with 0–2 years and with 10 or more years.
4. Rank the places by estimate, show each as a multiple of the smallest, and note where 95% ranges overlap. If I gave a Hiring need, show it as a share of each place's estimate; above 5% is a stretch (editable default).

OUTPUT
- Bottom line: 2 sentences: which place has the deepest and which the fastest-growing pool for the role, and what that means for my shortlist.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Side by side": Place (level) | Talent (95% range; × smallest) | Growth/yr (projected) | Median experience | Median tenure. Largest first.
- "What stands out": 3 bullets: deepest pool, fastest growth, and the most junior or most senior pool, each with its number and what it means for the kind of team I can build there.
- Gaps: what supply data doesn't cover here (pay, cost of living, competition for the same people, real estate, incentives) and what to check internally (where your current team, leaders and clients are).
- Detail: relative standard error, profiles, and the 0–2 and 10+ year shares per place.

RULES
- Mark a place "low precision" if its relative standard error is above 20% (editable default); show "approx." next to its numbers and don't name it the winner on size alone.
- If a place has no growth figure, write "Not in Draup" and leave it out of the growth ranking.
- Keep country-level rows in the table but don't rank them against metros: a national pool isn't comparable with a city pool.
- Treat growth differences under 1 percentage point, and sizes with overlapping ranges, as similar (editable default). Call a place's experience mix directional if it rests on fewer than about 100 profiles (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Experience breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare Draup talent supply for [Role] across [Places]: pool size with 95% range, projected yearly growth, median experience and median tenure, ranked largest first. Flag low-precision and country-level rows.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add median annual base pay for the role in each of these places, with Draup's 10th–90th range and confidence.
```

```text
For the top two places, compare the pool with job postings in the last 12 months.
```

```text
Within [Country], which other cities hold this talent?
```

```text
Split the pool in [Place] into junior, mid and senior bands.
```

## Tips for better results

- Compare like with like: metros with metros. A country row is useful context but not a fair contest with a city.
- A wide range or a low-precision flag usually means a small pool; check with local recruiters before shortlisting on it.
- Median tenure is a useful mobility hint: a long-tenured pool often needs a stronger pitch to move.

## Related prompts

- [Where the talent sits in a country](../../prompts/01-talent-supply/country-hotspots.md): A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
