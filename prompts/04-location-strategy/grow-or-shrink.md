[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Grow or shrink each of our sites

> **A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the annual footprint or budget review, when you must decide where the next headcount goes and which site to slow down. Use "Is our current site getting harder?" for a deeper check on one site (news, top local hirers, your share of the pool), and "Supply risk at our existing sites" when you only need the supply side. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Company workforce, Talent flow, Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Sites to review (optional)]` | Pune, Krakow, Manila |
| `[Benchmark role]` | Java Developer (Manila: Customer Service Representative) |
| `[Our headcount per site (optional)]` | Pune 1,200; Krakow 450; Manila 900 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Sites to review (optional): [up to 4 metros, e.g. Pune, Krakow, Manila]
- Benchmark role: [role each site hires most, e.g. Java Developer; one per site if they differ]
- Our headcount per site (optional): [e.g. Pune 1,200; Krakow 450]

STEPS
1. Find our company by website (subsidiary or fuzzy match: retry once by name, show both, ask me). Resolve sites and roles.
2. Pull our sites (all functions, 40 rows). Each metro repeats per function with the same site workforce: de-duplicate by metro, summing our postings. No sites named: take the largest tracked; let me swap. First pass: 3 sites (about 15 lookups); offer the 4th.
3. One lookup: our talent flow at the review sites (hires, exits, net); two more for coverage (reported headcount, tracked workforce).
4. Pay: one lookup per benchmark role covering every site and its country; pay gap = site ÷ national median − 1.
5. Per site (one place per lookup): the role's pool and growth/yr (projected); hiring difficulty; monthly postings for the last 24 full months.

OUTPUT
- Bottom line: 2 sentences: where the next headcount goes, which site to slow (or "none"), why.
- Recommended next step: one action (who, by when) and the number behind it.
- "Site calls": Site | Call | Deciding signals | Our net hiring (moves). Ordered Grow, Hold, Reshape, Exit-watch, Incomplete.
- "Signals": Site | Pool growth/yr (projected) | Difficulty (band) | Pay vs national | Competing postings, 12 vs 12. With ratings.
- Gaps: attrition, time-to-fill, leases, incentives.
- Detail: Draup-tracked site workforce (not headcount), our postings, ranges, flow window, coverage.

RULES
- Ratings (editable defaults; F good, U bad, else N). Pool growth/yr (projected): F 4%+, U under 1%. Difficulty: F under 5, U 7+. Pay vs national: F up to +5%, U over +20%. Our net hiring: F at +5% or more of all moves (hires + exits), U at −5% or lower; under 30 moves = Not rated. Competing postings: F down 10%+, U up 20%+; all sites within 10 points = N (market-wide).
- Call, first match wins: Incomplete if 3+ Not rated; Exit-watch if 3+ U, or net hiring and difficulty both U; Reshape if exactly 2 U (keep the site, move the hardest or costliest work); Grow if 3+ F and no U; else Hold.
- Not rated: any missing figure, or pay at LOW confidence, identical across sites, a 10th percentile under 40% of the median, or over 40% from national; never count it as F.
- Difficulty within 0.3 is a tie. With Our headcount, show our share of each pool in Detail; flag over 10%.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "median annual base pay, INR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then offer to continue.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers (supply vs demand, competition, demand growth, pool growth, adjacent-skill supply); one location at a time.
- Talent flow counts moves, not people, over the 12 months ending about 3 months ago (print the window). Coverage = whole-company tracked ÷ reported headcount; warn under 30%. No percentages under 30 moves.
- Postings count every employer in the metro; growth = last 12 months vs previous 12, from two explicit windows.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Grow, Hold, Reshape or Exit-watch for each of [Our company]'s sites [Sites] using [Benchmark role]: pool growth, hiring difficulty, pay vs national median, our net hiring in the metro and competing postings trend; ranked.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Is our current site getting harder?" on the Reshape or Exit-watch site for news, top local hirers and our share of the pool.
```

```text
For the Grow site, run "Can this city staff our new centre?" with next year's planned hires.
```

```text
Rerun with [Second role] as the benchmark and show which calls change.
```

```text
For the Reshape site, run "Cheaper second-tier cities in a country" to find where the costliest work could move.
```

```text
Draft a one-page footprint memo for the leadership team from this. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick the role that drives each site's hiring; a growing centre clears the net-hiring test easily, so read that signal mainly for flat or shrinking sites.
- A negative net-hiring figure can reflect a move you already decided; check before calling a site Exit-watch.
- Run it at the same point each year with the same benchmark roles so the calls are comparable.
- Treat Exit-watch as a prompt to look closer, not a decision; weigh it with lease dates, local leadership and client commitments.

## Related prompts

- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Supply risk at our existing sites](../../prompts/01-talent-supply/site-risk.md): A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.
- [Where we lose people, site by site](../../prompts/05-talent-competitors/site-by-site-losses.md): Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `get_account_key_locations`, `accounts_talent_flow_insights_locations_v3`, `get_account_details_v3`, `accounts_talent_flow_top_metrics_v3`, `get_base_pay_by_role_locations`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_visualize_job_post_ym`

Status: **tested live**. Prompt id: `location-grow-or-shrink`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
