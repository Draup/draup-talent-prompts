[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Talent brief for entering a new country

> **A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When leadership asks "we're entering [country], can we staff it?" and wants one page before any city is chosen. Use "Location decision memo" once you are choosing between 2–3 cities, "Board brief on a talent market" to compare up to 3 countries for one role family, and "Country risk screen" when the question is political, economic or regulatory risk rather than talent. | CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand, Location ecosystem, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Country]` | Mexico |
| `[Roles and headcount]` | 60 Software Development Engineers, 40 Customer Service Representatives, 15 Accountants, 10 Mechanical Engineers |
| `[Timeline]` | fully staffed within 18 months |
| `[Comparison location (optional)]` | United States of America |
| `[Must-haves (optional)]` | English-speaking support staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location-strategy adviser writing a one-page country entry brief. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [full name, e.g. Mexico]
- Roles and headcount: [up to 4, e.g. 60 Software Development Engineers, 40 Customer Service Representatives, 15 Accountants]
- Timeline: [e.g. fully staffed within 18 months]
- Comparison location (optional): [e.g. United States of America]
- Must-haves (optional): [e.g. English-speaking support staff]

STEPS
1. Resolve the country (in full) and roles.
2. Talent pool for all roles in the country (one lookup); each role's headcount as a share of its pool.
3. Hiring difficulty for all roles in the country (one lookup), with top two drivers.
4. Base pay for all roles in the country (one lookup): median, 10th–90th, confidence, salary count. Same for any comparison location: saving per role in %, and the team's annual base cost (headcount × median, USD) in both.
5. Top 5 metros for the two largest-headcount roles (one lookup each): pool and median base pay (not its difficulty figure).
6. Top 15 employers by postings for these roles, last 12 months, job boards excluded; if one role fills it, one more lookup for the rest. Drop anonymous rows; merge only clear name variants; separate staffing, IT-services and outsourcing firms.
7. Country basics (latest): population, labour force, unemployment, female labour-force share, median age, cost of living, corporate tax.
8. News, last 90 days: layoffs and centre setups or expansions in the country; drop duplicates, mis-tags and stories that only mention the country. Under 3 usable: widen to 180 days.
9. Rate each role (editable defaults; first match wins): no pool = Unknown; headcount over 5% of pool or Very High difficulty = Red; 2–5% or High = Amber; else Green. Overall: 2+ Reds = "Rethink the role mix or timeline"; one Red = "Staffable with a mitigation"; else "Staffable in the timeline", Amber and Unknown roles as watch items.

OUTPUT
- Bottom line: 2 sentences: verdict and tightest constraint; name any must-have Draup can't check.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Can we staff it?": Role | Headcount, share of pool | Difficulty (0–10, band) | Median base pay (local, USD; vs comparison) | Rating.
- "Where the people are": Metro or region | Pool, role 1 | Pool, role 2 | Median base pay, role 1 | Role 2. Top 5.
- "Who we'd compete with": top 8 in-house employers (postings, last 12 months); one line on staffing, IT-services and outsourcing firms. Under 3 in-house: say so.
- "Country basics"; "Last 90 days": up to 5 events (date, company, what, jobs), layoffs first.
- Gaps: entity set-up, labour law, on-costs, incentives, visas and language skills are not in Draup.
- Detail: pool ranges, difficulty drivers, salary counts, full employer list.

RULES
- Write "annual base pay only" next to every cost.
- Must-haves Draup can't measure go in as assumptions, never as ratings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence, 10th = 90th, a median repeated exactly for another role or place, or one out of line with its metros or seniority = placeholder, kept out of cost totals.
- Label every figure metro or country and never compare the two; country basics describe the place, not the talent pool.
- News: state the window; the company must be the actor; job numbers "as reported".
- Keep to about 600 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Can we staff [Roles and headcount] in [Country] within [Timeline]? One page: pool, difficulty and base pay per role vs [Comparison location], top metros, competing employers, labour-market basics, 90 days of layoff and centre news, verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Location decision memo" for the top 3 metros in this brief with the same team.
```

```text
For the tightest role, show junior, mid and senior availability in the country and which adjacent roles could fill it.
```

```text
Which universities in [Country] produce the most graduates in the fields behind these roles?
```

```text
Turn this brief into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give real headcount per role; a role's share of its own pool often decides the verdict more than the difficulty score.
- IT-services and outsourcing firms that hire heavily for your roles are rivals for talent, and also a possible build-operate-transfer route in.
- Recent layoffs in the country often mean experienced people available now; centre openings mean more competition for the same pools.
- Run it again with a second country to give leadership a side-by-side; keep the roles and headcount identical.

## Related prompts

- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [One-city centre business case](../../prompts/04-location-strategy/centre-business-case.md): A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `get_talent_size_hotspots_by_roles`, `talent_demand_top_companies_v3`, `demographics_data`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-country-entry-brief`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
