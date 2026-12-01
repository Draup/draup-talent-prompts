[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Supply risk at our existing sites

> **A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At an annual workforce or site review, or before committing more hiring to sites you already run. Use "Is our current site getting harder?" instead for a full health check of one site (difficulty, pay, demand and news), "Grow or shrink each of our sites" for a Grow, Hold or Reshape call on each site from several signals, and "Cheaper second-tier cities in a country" when you are looking for a new site. | Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader, Location Strategy & GCC | In-house HR & TA | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Sites]` | Detroit, Greenville (South Carolina), Columbus (Ohio) |
| `[Critical roles]` | Embedded Software Engineer, Controls Engineer, PLC Programmer |
| `[Our headcount]` | Optional: Detroit: 40 embedded, 25 controls; Greenville: 12 controls |
| `[Context]` | Optional: Fabrikam Manufacturing plans to add a second shift in Greenville next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Sites: [2–5 cities where we already employ people, e.g. Detroit, Greenville (South Carolina), Columbus (Ohio)]
- Critical roles: [up to 4 job titles, e.g. Embedded Software Engineer, Controls Engineer, PLC Programmer]
- Our headcount (optional): [per site and role, e.g. "Detroit: 40 embedded, 25 controls; Greenville: 12 controls"]
- Context (optional): [e.g. "Fabrikam Manufacturing plans to add a second shift in Greenville next year"]

STEPS
1. Resolve every site and role; common titles may not be Draup roles (e.g. Controls Engineer → Control Engineer): use the nearest role and say so. First pass: 4 sites × 4 roles (one lookup per site and per country, plus names and retries); offer the rest.
2. For each site separately, pull the talent estimate for all roles in one lookup: estimate, 95% range, projected supply growth, relative standard error, profiles. A combined pull adds sites together.
3. Pull the same roles once per country: the national baseline growth ("Not in Draup" where missing).
4. With headcount, work out our share of each site's estimate per role.
5. One flag per role-site cell, in this order; first match wins:
   a. Not sized ("< 50", masked or no estimate): Amber "verify"; show the nearest role's estimate in the reason, labelled "nearest role", without re-flagging.
   b. Shrinking (projected growth below 0): Red.
   c. We are the market (our headcount 10%+ of the estimate: Red; 5% to under 10%: Amber; editable defaults).
   d. Lagging (growth above 0 but under half the national figure; editable default; skip when national growth is 0, negative or missing): Amber.
   e. Unmeasured (no growth figure): Amber.
   f. Otherwise Green. Name any second flag in the reason.
6. Site rating: Red if any role is Red, Amber if any is Amber, else Green. Rank Red first, then by number of Ambers.

OUTPUT
- Bottom line: 2 sentences: which site and role carry the most supply risk and why, and what that means for where we keep hiring.
- Recommended next step: one concrete action (who, what, by when, e.g. "the Detroit HRBP reviews embedded-engineer succession this quarter") and the data point behind it.
- "Site risk": Site | Rating | Riskiest role | Flag and reason | Growth/yr (projected) vs national.
- "Cells to watch": Role | Site | Talent (95% range) | Our share | Flag. Red and Amber only, Red first.
- Gaps: what Draup doesn't show (your attrition and bench, why a pool shrinks; growth is a forecast) and what to check internally (attrition, time-to-fill, succession cover by site).
- Detail: the full grid per site and the national baseline.

RULES
- A shrinking forecast is a reason to review retention and succession, not proof people are leaving; say so.
- Mark low precision (relative standard error above 20% or under about 100 profiles; editable defaults) in the rating, e.g. "Red (low precision)".
- Without headcount, skip test c and say the read covers the market only.
- Never add different roles into one headcount.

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
For [Critical roles] at our sites [Sites], rate supply risk Red/Amber/Green: pool size, projected yearly growth versus national, our [Our headcount] as a share of each pool, and pools Draup can't size. Name the site to act on first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Red site, run a full health check: hiring difficulty, pay versus national, the postings trend and local news.
```

```text
For [Role] at the Red site, which cheaper cities in the same country still hold enough of this talent?
```

```text
Split [Role] at [Site] into junior, mid and senior bands to see where the bench is thinnest.
```

```text
Turn this into a one-page site-risk note for our annual workforce review.
```

## Tips for better results

- Run it with the same sites and roles each quarter; a Green cell turning Amber is often the earliest warning you'll get.
- Pair a 'we are the market' cell with your own attrition: if few people leave, the risk sits mostly in growth plans rather than retention.
- Where a pool can't be sized, the nearest large metro often shows the commuting pool; ask for it.

## Related prompts

- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Compare the senior bench across cities](../../prompts/01-talent-supply/senior-bench.md): For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.
- [Grow or shrink each of our sites](../../prompts/04-location-strategy/grow-or-shrink.md): A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
