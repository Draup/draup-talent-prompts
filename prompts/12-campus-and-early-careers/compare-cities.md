[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Compare cities for graduate hiring

> **A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a shortlist of cities, possibly in different countries, and must choose where to hire graduates. Use "Cities producing the most graduates" instead to find candidate cities inside one country, "Split a graduate intake across cities" once the cities are agreed, and "Campus plan for a new hub" once one city is chosen. | Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics | Everyone | 4–6 min | Universities & graduates, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Cities]` | Wrocław, Kraków, Pune |
| `[Role]` | Mechanical Engineer |
| `[Field of study (optional)]` | Engineering |
| `[Entry-level band (optional)]` | 0–2 years required |
| `[Context (optional)]` | Fabrikam Manufacturing plans 30 graduate engineers a year from one city |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location and early-careers analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [2–4 metro areas in any country, e.g. Wrocław, Kraków, Pune]
- Role: [the main graduate role, e.g. Mechanical Engineer]
- Field of study (optional): [default: the field closest to the role, e.g. Engineering]
- Entry-level band (optional): [default 0–2 years required]
- Context (optional): [e.g. "Fabrikam Manufacturing plans 30 graduates a year"]

STEPS
1. Resolve the cities and the role to Draup's exact names; say which were used. Name the field used (technical roles outside the US: use "Engineering" if computing looks implausibly small).
2. Graduates: field graduates for all cities in one comparison (latest year).
3. Postings: the role's all-level postings for all cities in one comparison (average per month, last 12 months; ×12 = 12-month total). Then per city, the role's entry-level postings by industry, summed incl. no industry (last 12 months); entry-level share = entry-level ÷ 12-month total.
4. Junior pay: the modelled junior-band median for all cities in one comparison, then all-experience median, 10th–90th and confidence; USD at Draup's rates. Classify each junior figure (first match wins): "No junior estimate" (missing, no confidence level, or equal to the all-experience median; show the 10th percentile as "rough floor"); "At the floor" (within 5% of the 10th percentile); "Below the range"; "Within the range".

OUTPUT
- Bottom line: 2 sentences: the easiest graduate market and the main trade-off against the runner-up.
- Recommended next step: one action (who, what, by when) and its number.
- "City scorecard": City | Field graduates, latest year | Entry-level postings, last 12 months (share of all) | Junior pay, USD (classification) | Read. One row per city.
- "What separates them": 3 bullets (volume, competition, cost), each with the gap as a % or a rank.
- Gaps: no graduate migration, offer-acceptance, language or visa data; check campus yield and relocation policy.
- Detail: local pay, exchange rates, confidence, all-level postings, field per city.

RULES
- "Read" (editable defaults; first match wins): "Unknown" if graduates or postings are missing after the retry (rank last); "Thin market" under 60 entry-level postings in 12 months; "Less contested" if its graduate rank beats its entry-level posting rank; "Crowded" if the reverse; "Balanced" otherwise. Postings within 10% share a rank.
- Call a city "lower cost" only when its junior figure (or rough floor) in USD is at least 20% below the dearest city's (editable default). Placeholder pay (confidence Low, identical medians across cities, or 10th = 90th percentile) is shown, never ranked. All cities "At the floor": say the gap compares floors. Salary counts: write "not shown".
- Across countries, graduate gaps under 2× are indicative, not decisive (editable default).
- Take only all-level counts from the comparison: its entry-level figures run on a different basis. Never divide graduates by postings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve every city and role to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Cities] for hiring graduate [Role]s: field graduates, entry-level postings and their share, junior base pay in USD, and which city is the easiest graduate market and why.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the campus plan for the winning city with a target of 30 graduates a year.
```

```text
Show the top universities for this field in the two leading cities.
```

```text
Who are the top entry-level hirers for this role in each city?
```

```text
Add a fourth city in another country and rerun the scorecard.
```

```text
Turn the scorecard into a one-slide recommendation for the site steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Large Indian metros often produce many times the graduates of a European city; weigh competition and cost, not volume alone.
- A city with very few entry-level postings can be an untapped pool or a weak ecosystem; check who the local employers are before deciding.
- Graduate offers are often quoted monthly in Europe and yearly in India; convert to annual base before comparing.

## Related prompts

- [Cities producing the most graduates](../../prompts/12-campus-and-early-careers/graduate-cities.md): The areas in one country that produce the most graduates in your field, set against entry-level job postings and junior base pay, with the top universities in the leading areas, so you can pick less contested graduate hubs for campus drives or a campus-led site.
- [Split a graduate intake across cities](../../prompts/12-campus-and-early-careers/split-intake.md): A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 when you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `get_academia_visualize_top_locations`, `get_talent_demand_across_locations`, `talent_demand_visualize_verticals_v3`, `get_base_pay_by_role_locations`

Status: **tested live**. Prompt id: `campus-compare-cities`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
