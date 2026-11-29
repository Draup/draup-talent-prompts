[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Find a leader for the new centre

> **The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You've picked or shortlisted a city and need a site head or engineering, operations or delivery leaders before the team arrives. Use "Market map for a leadership search" for a general leadership search not tied to a site launch, "Compare the senior bench across cities" to compare one role's senior bench across up to 5 places, and "Can this city staff our new centre?" for the whole role mix. | Location Strategy & GCC, Talent Acquisition Leader, CHRO & HR Leadership, Recruiter & Sourcer | Everyone | 4–6 min | Talent supply, Talent pool profiles, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Kraków |
| `[Leadership roles]` | Software Development Manager, Systems Engineering Manager |
| `[Leader titles]` | head of engineering, engineering director, site leader |
| `[Experience floor (optional)]` | 12 years |
| `[Leaders needed (optional)]` | 4 |
| `[My company (optional)]` | Fabrikam Manufacturing |
| `[Context (optional)]` | the site head must have run a 100+ person engineering team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my leadership-search analyst for one city. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Kraków]
- Leadership roles: [up to 3 Draup roles, e.g. Software Development Manager, Systems Engineering Manager]
- Leader titles: [2–4 titles people use locally, e.g. head of engineering, engineering director, site leader]
- Experience floor (optional): [years; default 12]
- Leaders needed (optional): [e.g. 4]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "the site head must have run 100+ engineers"]

STEPS
1. Resolve the city and roles; titles like "Engineering Manager" or "Site Head" are often not Draup roles: use the nearest and say so.
2. Pool: one pull for all roles in the city: talent pool, 95% range, growth/yr (projected).
3. Senior pool: one pull for all roles filtered to Experience floor to 20+ years: estimate and 95% range.
4. Per role: median total experience and median tenure at the current employer, from Draup profiles.
5. Current employers of people in the city with the Leader titles and Experience floor+ years: merge variants and parent/subsidiary pairs; drop universities, job boards and My company; keep 15.
6. The 15 companies posting most for the roles in the city (12 months, job boards excluded); keep 10 after removing boards and staffing firms.

OUTPUT
- Bottom line: 2 sentences: can this city supply the centre's leaders, and which role to search first or bring in.
- Recommended next step: one concrete action (e.g. brief a search partner on 3 target employers) and the number behind it.
- "Leadership bench": Role | Talent pool (95% range; growth/yr, projected) | Senior pool (95% range) | Median experience / tenure (years) | Verdict.
- "Where senior leaders sit": Employer | Leaders tracked (profiles) | Type (in-house, services, consulting) | Also recruiting leaders? Top 10.
- Gaps: what Draup doesn't show (who has run a site, willingness to move, senior pay, notice periods, languages).
- Detail: the band used, recruiting companies with posting counts, removals.

RULES
- Verdict, first match wins: Not in Draup (no row, or a senior pool under 50); Thin (senior pool under 150, or under 20 × Leaders needed); Deep (over 50 × Leaders needed and median tenure under 6 years); else Workable. Default Leaders needed: 1 per role (editable defaults).
- Median tenure of 6+ years: call the bench "settled" and expect a longer search and notice buy-outs (editable default).
- Employer leader counts are Draup profiles matching the titles, small and partial: rank and pick targets only; hide employers under 3; never divide them by a pool.
- An employer that holds many leaders and is also recruiting them is a two-way competitor: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Experience filters shrink the pool and remove the growth figure: say which band was applied.
- Experience and tenure figures are shares and medians of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Leadership bench in [City] for [Leadership roles]: pool and senior pool ([Experience floor]+ years), median experience and tenure, employers holding the most [Leader titles] locally (counts only) and who's recruiting leaders now.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check in [City B] and compare the two benches.
```

```text
For the top 3 leader-holding employers, show their site size in [City] for the function closest to ours.
```

```text
Draft a search brief for a site head in [City] using these target employers.
```

```text
Run "Compare the senior bench across cities" for [Role] across our shortlist.
```

## Tips for better results

- Leader titles vary a lot; give two to four common local variants so the employer list isn't too narrow.
- A long median tenure usually means a settled bench: budget time and a buy-out for notice periods.
- Employers that both hold and recruit leaders compete with you twice; a search partner can tell you which teams are restless.
- If the senior pool is thin, plan to relocate a leader for the first year and hire the deputy locally.

## Related prompts

- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Split one team across two cities](../../prompts/04-location-strategy/team-split.md): A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.
- [Market map for a leadership search](../../prompts/07-recruiting-and-sourcing/leadership-market-map.md): A counts-only market map for a senior search: how many people hold the leadership title in a country or metro, which employers and metros hold most of them, how settled they are, which employers are recruiting that layer now, and the senior pay band, with no names.
- [Compare the senior bench across cities](../../prompts/01-talent-supply/senior-bench.md): For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`, `get_talent_size_breakup_seniority_roles_v3`, `visualize_account`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `location-site-leader`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
