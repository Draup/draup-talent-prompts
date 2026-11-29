[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Split a graduate intake across cities

> **A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The cities are agreed and you must decide how many graduates each one takes. Use "Compare cities for graduate hiring" instead while you are still choosing the cities, and "Campus plan for a new hub" for the full plan in one city. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC, DEI & Early Careers | In-house HR & TA | 2–4 min | Universities & graduates, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Total intake]` | 60 |
| `[Cities]` | Wroclaw, Pune, Coimbatore |
| `[Role]` | Electrical Engineer |
| `[Degree major (optional)]` | Electrical and Electronics Engineering |
| `[Max share per city (optional)]` | 60% |
| `[Minimum cohort (optional)]` | 5 graduates per city |
| `[Context (optional)]` | Pune must take at least 20; Fabrikam Manufacturing already runs a site there |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Total intake: [graduates per year to place, e.g. 60]
- Cities: [2–4 metro areas, any country, e.g. Wroclaw, Pune, Coimbatore]
- Role: [the main graduate role, e.g. Electrical Engineer]
- Degree major (optional): [default: closest to the role, e.g. Electrical and Electronics Engineering]
- Max share per city (optional): [default 60%]
- Minimum cohort (optional): [default 5 graduates per city]
- Context (optional): [e.g. "Pune must take at least 20"]

STEPS
1. Resolve the cities and the role to Draup's exact names; say which were used. Name the major used; if a city returns no graduates, switch every city to the role's job family, then the closest field, and say so.
2. Graduates: graduates in that major for all cities in one comparison (latest year).
3. Competition: the role's postings asking 0–2 years in all cities in one comparison (last 12 months); rank only.
4. Junior pay: the modelled 0–2-year median for all cities in one comparison, with the 10th percentile and confidence; USD at Draup's rates.
5. Allocate (editable defaults; apply in order):
   a. Start: each city's share of the cities' combined graduates.
   b. Cap: no city above Max share; spread the excess over the others by graduates.
   c. Competition: a "Crowded" city (posting rank 2+ places better than its graduate rank) gives a fifth of its share to the best-ranked "Less contested" city (the reverse), if any.
   d. Then apply Context constraints; say what they moved.
   e. Round to whole graduates so the total equals the intake. A city below Minimum cohort goes to zero and its places move to the largest city, unless Context requires it; say so.
6. Stretch check per city: allocation as a share of its graduates in the major.

OUTPUT
- Bottom line: 2 sentences: the proposed split and the one city that limits it.
- Recommended next step: one action (who, what, by when) and its number.
- "Proposed split": City | Graduates in the major, latest year | Competition rank (1 = most postings) | Allocation (share) | Stretch. One row per city, then a total row.
- "Why this split": 3 bullets: starting shares, each adjustment and its size, and each city's junior pay in USD with its position.
- Gaps: no graduate migration, offer-acceptance, academic-calendar or language data; check campus yield and relocation history.
- Detail: start shares, adjustments step by step, local pay, exchange rates, posting comparison.

RULES
- Stretch (editable defaults; first match wins): "Unknown" if graduates are missing (allocate nothing; say so); "Unrealistic" above 5% of the city's graduates in the major; "Stretch" above 2%; else "Comfortable".
- Junior pay position (first match wins): "No junior estimate" if missing or without a confidence level (show the 10th percentile as "rough floor"); "At the floor" if within 5% of the 10th percentile; else the figure. Pay is shown, never used to allocate, unless Context asks.
- Cross-country graduate gaps over 2× are indicative: say so.
- The posting comparison is relative: rank on it, never quote it as a count or divide graduates by it. Postings within 10% share a rank.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every city and role to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Experience-band pay is a modelled median with no range of its own.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Split [Total intake] graduate [Role]s across [Cities]: start from graduates in the major, cap any one city, adjust for entry-level competition, round to whole cohorts and flag any city where the number is a stretch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun the split with a maximum of 50% per city and show what moves.
```

```text
Build a target-school list for the two cities taking the most graduates.
```

```text
Show junior pay for the role in each city and the annual base payroll of this split, in USD.
```

```text
Turn the split into a one-slide proposal for the steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Large Indian metros can dominate a split on graduate volume alone; a cap keeps a smaller site viable as a second cohort.
- A cohort of fewer than about five graduates is hard to run as a programme; folding it into a larger site is often better.
- Revisit the split after the first campus season, using your own offers and acceptances by city.

## Related prompts

- [Compare cities for graduate hiring](../../prompts/12-campus-and-early-careers/compare-cities.md): A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.
- [Campus plan for a new hub](../../prompts/12-campus-and-early-careers/hub-plan.md): A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target.
- [Split one team across two cities](../../prompts/04-location-strategy/team-split.md): A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `get_academia_visualize_top_locations`, `get_talent_demand_across_locations`, `get_base_pay_by_role_locations`

Status: **tested live**. Prompt id: `campus-split-intake`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
