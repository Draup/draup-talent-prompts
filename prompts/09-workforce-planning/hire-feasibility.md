[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Can we hire this many here?

> **A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a hiring number goes into a business case, or when a leader asks "can we get 80 of these in Warsaw by next year?". Use "Stress-test our hiring plan" when you have several role-location lines to check at once, and "Best, base and worst hiring cases" to see at what volume or speed the line turns Red. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Talent supply, Hiring difficulty, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Location]` | Warsaw |
| `[Planned hires]` | 80 |
| `[Timeframe]` | 12 months |
| `[Context (optional)]` | hybrid, English required, 30 analysts there already |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Location: [one city, e.g. Warsaw]
- Planned hires: [e.g. 80]
- Timeframe: [e.g. 12 months]
- Context (optional): [e.g. "hybrid, English required, 30 analysts there already"]

STEPS
1. Resolve the role and location.
2. Talent size: 95% range, projected growth per year and profile count. If it is masked (e.g. "< 50") or implausibly small next to the profile count, say so and use the area holding the pool.
3. Hiring difficulty with drivers.
4. Total postings for the role in the location, last 12 months (including unclassified), and the top 15 employers posting (flag any out of place). If postings are under 5% of talent size, retry once by common job titles; say which count you used.
5. Median base pay, 10th–90th percentile and salary count.
6. Calculate, scaled to the timeframe: share of pool = hires ÷ talent size; share of yearly growth = hires ÷ (talent size × projected growth per year); share of postings = hires ÷ 12-month postings.
7. If the verdict is Amber or Red, pull the top 5 locations for the role in the same country (size and median pay). Test the 2 largest other pools: plan as % of pool and difficulty.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for the plan (keep, phase, split or move).
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Feasibility check": Test | Our plan | Market | Result | Rating. Rows: the four tests, then overall.
- "Who you'd compete with": Employer | Postings (last 12 months) | Type (in-house, IT services, staffing). Top 8 after removing job boards.
- "Fallback locations" (only if Amber or Red): Location | Talent size | Difficulty (band) | Median base pay (local, USD) | Plan as % of pool.
- Gaps: your time-to-fill, offer acceptance, referrals.
- Detail: size with range and profiles; pay with 10th–90th percentile, confidence, salaries.

RULES (editable defaults)
- Share of pool: Green up to 2%, Amber 2–5%, Red over 5%; halve these for timeframes under 12 months.
- Share of yearly growth: Amber at 50–100%, Red above 100%; zero or negative growth = Red; no growth figure = "not checked". It's a pressure gauge, not people available to hire.
- Share of postings: Amber above 10%, Red above 25%.
- Hiring difficulty: High makes the verdict at least Amber, Very High makes it Red. Overall = the worst of the four tests; a test marked "not checked" never lowers it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Job postings cover the last 12 months. Leave out job boards and aggregators, flag staffing firms, merge duplicate names, and separate IT-services and consulting firms from in-house employers.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Can we hire [Planned hires] [Role] in [Location] within [Timeframe]? Show the plan as a share of the talent pool, yearly supply growth and market postings, hiring difficulty, top rival hirers, a Green/Amber/Red verdict and fallback locations.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Split the plan between [Location] and the best fallback location so neither goes above 2% of its pool, and show the base-pay difference.
```

```text
Which of the competing employers are shrinking or announcing layoffs, so we can recruit from them first?
```

```text
Phase the plan by quarter so each quarter stays Green on share of pool.
```

```text
Write a short client-ready note explaining the verdict and the fallback options. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Talent size is everyone doing the role, not people looking for a job; a plan above a few percent of the pool usually means paying above median or waiting longer.
- If IT-services firms dominate the competing employers, expect them to hire in volume at lower pay; in-house rivals usually compete harder on pay and brand.
- Run it again with a broader role name if the pool looks thin: Draup often splits broad occupations into several specific roles.

## Related prompts

- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Best, base and worst hiring cases](../../prompts/09-workforce-planning/plan-scenarios.md): For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Answer a leader's talent question](../../prompts/17-executive-briefings/leader-question.md): A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_talent_size_compare_roles_v3`, `get_talent_size_hotspots_by_roles`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `planning-hire-feasibility`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
