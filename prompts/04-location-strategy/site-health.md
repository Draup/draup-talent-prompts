[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Is our current site getting harder?

> **A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At an annual site review, or when time-to-fill at an existing site starts slipping. Use "Two cities head to head" to compare the site with an alternative, and "Demand for one role, city by city" for a multi-city demand trend, and "Grow or shrink each of our sites" to compare all your sites at once. | Location Strategy & GCC, HR Business Partner, Workforce Planner & People Analytics, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Site city]` | Manila |
| `[Roles at the site]` | Customer Service Representative, Financial Analyst |
| `[Our headcount there (optional)]` | 600 Customer Service Representatives, 80 Financial Analysts |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my site-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Site city: [where we have a team, e.g. Manila]
- Roles at the site: [up to 3, e.g. Customer Service Representative, Financial Analyst]
- Our headcount there (optional): [per role, e.g. 600 and 80]

STEPS
1. Resolve the city and roles to Draup's exact names.
2. One pull each, all roles: talent pool; hiring difficulty; median base pay with the national median.
3. Demand: per role, monthly city postings over the last 24 full months; last 12 vs previous 12, and last 6 vs a year earlier.
4. Competition: the 8 companies posting most for the largest role (12 months; job boards excluded; staffing and IT services marked).
5. News, last 90 days, in the site's country: layoffs (talent freed up) and centre openings (new competition) naming this city or nationwide.

OUTPUT
- Bottom line: 2 sentences: is the site getting harder or easier for these roles, and why.
- Recommended next step: one action (e.g. pay review or second-site study) and the data point behind it.
- "Site health": Signal | Reading | Rating (R/A/G) | Window. Rows: pool growth, difficulty, pay vs national, demand from others, our share of pool, layoffs nearby, openings nearby, overall. Rate the largest role; note where others differ.
- "Who's hiring here": Company | Postings (12 mo) | Type. Top 8.
- Gaps: what Draup doesn't show (your attrition, offer declines) to check internally.
- Detail: per-role figures, monthly postings, news kept.

RULES
- Pool growth/yr (projected): Green 5%+, Amber 0 to under 5%, Red below 0. Difficulty: Green under 5, Amber 5–6.9, Red 7+. Demand from others (12 vs 12): Green below +10%, Amber +10% to +25%, Red above +25%. Our share (headcount ÷ pool, per role): Green under 5%, Amber 5–10%, Red over 10% (all editable defaults).
- Pay vs national: over 40% apart or identical = possible data issue, not rated; else over 15% above = Amber; else Green. Openings nearby: count only engineering, technology or capability centres likely to hire my roles (not co-working spaces, skills-training centres or plants for other trades), each once however many outlets report it; 3+ kept, or one whose reported hiring plan is 5%+ of the largest role's pool, = Amber. Layoffs nearby: an opportunity, not rated.
- Overall, first match wins: Red with 2+ Reds; Amber with 1 Red or 3+ Ambers; else Green. A signal with no data is "Not rated", never Green; 3+ unrated = "Incomplete" (editable default).
- Never name people quoted in news.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, city and company to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Job postings cover about the last 12 months unless I give dates. City counts include every posting company; company rankings drop job boards and aggregators, flag staffing firms and merge duplicate names.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Health check on our [Site city] site for [Roles]: pool growth, hiring difficulty, pay vs national median, other employers' postings trend, top local hirers, our share of the pool, layoffs and openings nearby; red/amber/green.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Two cities head to head" between [Site city] and [Alternative city].
```

```text
Where else in the country is [Role] cheaper with enough talent? Run "Cheaper second-tier cities in a country".
```

```text
Show the skills other employers ask for in [Role] postings here vs a year ago.
```

```text
Draft a site-review summary for the regional leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Add your headcount: a site that employs more than a tenth of the local pool often feels the squeeze first.
- Pair the demand trend with your own time-to-fill; falling postings with rising time-to-fill usually point to pay or employer brand, not supply.
- Re-run every 6 months with the same inputs so the ratings are comparable.
- A national median far from the city median is worth a second look before anyone quotes it in a pay review.

## Related prompts

- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Grow or shrink each of our sites](../../prompts/04-location-strategy/grow-or-shrink.md): A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Supply risk at our existing sites](../../prompts/01-talent-supply/site-risk.md): A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay`, `talent_demand_visualize_job_post_ym`, `talent_demand_top_companies_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `location-site-health`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
