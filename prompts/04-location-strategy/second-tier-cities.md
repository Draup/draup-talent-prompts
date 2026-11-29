[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Cheaper second-tier cities in a country

> **The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The capital or top hub is too expensive or crowded and you want alternatives in the same country. Run it in "Quick supply" or "Quick pay" mode for a fast first screen. Use "Find easier cities for a hard role" when hiring difficulty, not cost, is the problem, "Which cities can absorb our hiring?" when the question is volume, "Shortlist cities for a new hub" when you already have candidate cities, possibly across countries, and "Nearshore options for a high-cost home team" to choose the country first. | Location Strategy & GCC, Total Rewards & Compensation, Workforce Planner & People Analytics | Everyone | 4–6 min | Talent supply, Pay & rewards, Hiring difficulty, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Accountant |
| `[Country]` | Spain |
| `[Main hub to beat (optional)]` | Madrid |
| `[Minimum pool (optional)]` | 1,000 people |
| `[Planned hires (optional)]` | 60 |
| `[Mode (optional)]` | Full (default), Quick supply or Quick pay |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Accountant]
- Country: [e.g. Spain]
- Main hub to beat (optional): [default: largest metro, e.g. Madrid]
- Minimum pool (optional): [default 1,000, or 10 × Planned hires if larger]
- Planned hires (optional): [e.g. 60]
- Mode (optional): [Full (default), Quick supply or Quick pay]

STEPS
1. Resolve the role and country; say which names were used.
2. Pull the 12 largest metros for the role in the country, with median base pay (use the names returned).
3. Hub: my choice, else the largest (satellite cities count as the hub). Candidates: pool at or above Minimum pool (none: relax to half, say so). Set aside identical or over-40%-below-hub list medians, then keep the 5 lowest-paid, naming any left out.
4. One pay pull (hub, candidates, country): median, 10th–90th percentiles, confidence; each metro's gap to the hub and index vs national.
5. Finalists: up to 3 with comparable pay at least 10% below the hub (editable default). For them and the hub: pool and growth/yr (projected), and difficulty (one city per pull).
6. One lookup: average monthly postings in the hub and finalists; × 12, per 100 people in the pool.
7. Place: cost of living, crime, commute (hub, finalists).
Quick supply: steps 1–3, pools for the hub and 3 largest candidates, and 6; no pay claims. Quick pay: steps 1–4; index beside pool, never ranked on pay alone. Name the mode run.

OUTPUT
- Bottom line: 2 sentences: the best alternative to the hub and its trade-off.
- Recommended next step: one action (who, by when) and the data point behind it.
- "Alternatives": Metro | Pool (growth/yr, projected) | Median base (local; % vs hub; confidence) | Difficulty (band) | Postings per 100 people. Hub first.
- "Why not the others": one line per dropped candidate.
- Gaps: rents, incentives, relocation appetite, senior bench.
- Detail: metro list with index vs national; pay ranges; place figures.

RULES
- Comparable pay: MEDIUM or HIGH confidence, not identical across metros, a 10th percentile neither equal to the 90th nor under 40% of the median, within 40% of national (editable defaults); otherwise "pay not comparable": no saving, no finalist. If none is left, say so.
- Recommend a finalist at least 15% cheaper, with a pool of at least 20% of the hub's (or 25 × Planned hires, if smaller) and postings per 100 people no higher than the hub's (editable defaults); if none passes all three, name the closest and the failed test.
- More than 1 point harder than the hub = "harder despite cheaper"; within 0.3 = no meaningful difference. Use Draup's difficulty score, not the metro list's hotspot indicator.
- Planned hires above 5% of a pool = "thin". A finalist missing growth or difficulty is "unknown" and never beats a complete one.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "median annual base pay, EUR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then offer to continue.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers (supply vs demand, competition, demand growth, pool growth, adjacent-skill supply); one location at a time.
- Postings cover about the last 12 months, compared between places, not as hires.
- Label place figures city or country; without city data, use the country and say so. They describe the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Best alternatives to [Main hub to beat] in [Country] for [Role]: metros with [Minimum pool]+ people and comparable lower pay, checked for difficulty, projected growth, postings per 100 people and cost of living. Mode: [Full, Quick supply or Quick pay].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Two cities head to head" on the hub and the top finalist.
```

```text
Which companies posted most for [Role] in [Finalist] in the last 12 months?
```

```text
Repeat for [Second role] and show the metros that work for both roles.
```

```text
Show junior (0–2 years) pay for [Role] in the finalists.
```

```text
Draft a one-page site-option note for our leadership team from this. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Second-tier cities are often cheaper but thinner; check the pool and the senior bench against your planned hires.
- Identical pay figures across several metros, or LOW confidence, usually mean too few salaries; treat those cities as unknown, not cheap.
- Savings shrink if you relocate leaders from the hub; budget for a few moves when you compare cities.
- A cheaper city with a higher hiring-difficulty score can cost more in time-to-fill than it saves in pay.

## Related prompts

- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 when you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Nearshore options for a high-cost home team](../../prompts/04-location-strategy/nearshore.md): For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.
- [Find easier cities for a hard role](../../prompts/02-hiring-difficulty/easier-places.md): The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_talent_size_hotspots_by_roles`, `get_base_pay_by_role_locations`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_demand_across_locations`, `demographics_data`

Status: **tested live**. Prompt id: `location-second-tier-cities`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
