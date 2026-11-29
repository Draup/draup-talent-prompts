[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# One-city centre business case

> **A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The city is chosen (or nearly) and finance or the CFO wants cost, staffing risk, peers and country risk on one page. Use "Location decision memo" to choose between 2–3 cities, "Can this city staff our new centre?" for the full staffing check with a hiring-wave plan, "Which roles to move offshore first" to agree which roles go in the first wave, and "Team cost across three locations" to cost the same team in three places. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Pay & rewards, Talent supply, Hiring difficulty, Company workforce, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Manila |
| `[Role mix]` | Claims Adjuster 120, Data Analyst 40, Software Development Engineer 60 |
| `[Industry]` | Insurance |
| `[Cost loading (optional)]` | 1.25× base for benefits and employer taxes |
| `[Ramp (optional)]` | 12 months |
| `[Context (optional)]` | Northwind Health's first Asia centre; board paper in March |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my centre business-case analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Manila]
- Role mix: [up to 6 roles with hires, e.g. Claims Adjuster 120, Data Analyst 40, Software Development Engineer 60]
- Industry: [for peers, e.g. Insurance]
- Cost loading (optional): [benefits and employer taxes as a multiplier, e.g. 1.25]
- Ramp (optional): [months to full headcount; default 12]
- Context (optional): [e.g. "board paper in March"]

STEPS
1. Resolve the city (metro and country), roles (nearest Draup role, said) and industry. Specialist roles with a pool under 20 × hires: flag any peer role with 5×+ the pool; cost as entered.
2. Pay, one lookup for all roles: median, 10th–90th percentiles, confidence, salaries, exchange rate.
3. Supply, one lookup for all roles: pool, 95% range, growth/yr (projected).
4. Difficulty, one lookup for all roles, with drivers (the country's, labelled, if the city has none).
5. Peers: the city's largest Industry employers by tracked workforce (one lookup). Drop public bodies, brokers' branches, defunct names; merge duplicates; keep 8.
6. Country: rule of law, political stability, labour freedom, inflation, corporate tax (one lookup).
7. Cost per role: annual base bill = hires × median (bounds: 10th and 90th percentiles; a spread, not a forecast); USD at Draup's rate; Cost loading, if given, labelled "loaded". Total the medians.
8. Verdict per role, first match wins (editable defaults): No data (no row or pool under 50); Place elsewhere (hires over 5% of pool); Stretch (2–5%, or Very High difficulty); else Staffable. Ramps under 12 months halve the thresholds. Bottleneck = highest hires-to-pool share.

OUTPUT
- Bottom line: 2 sentences: yearly base-pay bill (USD) at full headcount, whether the city can staff it, biggest risk.
- Recommended next step: one action (who, by when) and the number behind it.
- "Cost and staffing": Role | Hires | Median base pay, local (USD; confidence) | Annual bill, USD (bounds) | Verdict. Total row.
- "The case in five lines": peers present (count; top 3); the bottleneck and why; difficulty headline; rule of law and political stability (with scale); inflation and corporate tax (with year).
- Gaps: no bonus, rents, incentives, set-up costs, attrition or offer acceptance (benefits only via Cost loading): check locally. For a peer-based attrition and backfill assumption in the same city, run "Peer centre ramp and attrition benchmarks".
- Detail: local ranges, salaries per figure, pools, difficulty drivers, peers, dated country figures.

RULES
- Indicative pay (Low confidence, under 30 salaries, identical medians across roles, or a 10th percentile equal to the median): mark it and state its share of the bill; above 25%, say so in the Bottom line (editable default).
- One summary currency; never mix local and USD or use your own rate.
- Peer counts: Draup-tracked people in the city, all functions, not headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, PHP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
- Check every role, place and company came back; a missing row means not recognised or no data, not zero: say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salaries behind it (under 30: indicative only). Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Label every location figure city or country; governance, inflation and tax are country figures.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a one-page business case for a centre in [City] with [Role mix]: annual base-pay bill per role (median, 10th–90th bounds, USD), staffing verdict per role, the bottleneck, top [Industry] peers in the city and country risk basics.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with a 1.3× cost loading and an 18-month ramp and show what changes.
```

```text
For the bottleneck role, run "Split one team across two cities" with [Second city].
```

```text
Run "Country risk screen" for [Country] and add its news to the risk line.
```

```text
Turn this into a one-page board paper with a decision request. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Ask finance for your standard benefits-and-tax loading for the country; base pay alone often understates the run cost noticeably.
- If a role's pay is indicative, check two or three recent offers in the city before the bill goes to the board.
- The 90th-percentile bound is a useful 'pay to win' ceiling for scarce roles, not a budget to plan on.
- Pair this with "Who could build our centre for us?" if the bottleneck role suggests starting with a partner.

## Related prompts

- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `get_base_pay_compare_roles_v3`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_ecosystem_employers_data`, `get_location_demographics_data`

Status: **tested live**. Prompt id: `location-centre-business-case`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
