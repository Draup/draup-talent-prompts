[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Cities producing the most graduates

> **The areas in one country that produce the most graduates in your field, set against entry-level job postings and junior base pay, with the top universities in the leading areas, so you can pick less contested graduate hubs for campus drives or a campus-led site.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are deciding which cities to run campus drives in, or where a campus-led or graduate-heavy site could go. Use "Top universities for a field" instead when you have already picked the city and need its full campus list, "Compare cities for graduate hiring" when you already have 2–4 named cities (including cities in different countries), "Campus plan for a new hub" once the site is decided, and "Shortlist cities for a new hub" when you are hiring experienced people. | Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics | Everyone | 4–6 min | Universities & graduates, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Field or role]` | computer science, or Software Development Engineer |
| `[Country]` | Poland |
| `[Entry role (optional)]` | Software Development Engineer |
| `[Entry-level band (optional)]` | 0–2 years required |
| `[Candidate cities (optional)]` | Krakow, Wroclaw |
| `[Context (optional)]` | 40 graduates a year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location and campus strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Field or role: [e.g. computer science, or Software Development Engineer]
- Country: [one country, e.g. Poland]
- Entry role (optional): [the graduate job; default: the role above; if I gave only a field, ask me]
- Entry-level band (optional): [default 0–2 years required]
- Candidate cities (optional): [e.g. Krakow, Wroclaw]
- Context (optional): [e.g. "40 graduates a year"]

STEPS
1. Resolve inputs to Draup's exact names. For a role, use its job family from Draup's role record; for a field, match a Draup job family or US-style field of study.
2. Pull graduates by area for the country, filtered to that family or field; keep the top 10 and note the full-list total. Areas can be counties, states or regions: map each candidate city to its area. If it fails, retry with the closest degree major, then the field; name the one used.
3. In one comparison, pull Entry role postings asking the entry-level band across the top 8 plus candidate areas (10 max): a relative posting index (last 12 months). Retry a missing area once with its main city.
4. In one pull, the modelled junior median base pay for Entry role in the top 5 areas, candidate areas and the country.
5. For the top 3 graduate areas, plus the best "Less contested" one, pull universities by graduates in the field. Merge campuses of one university, drop rows from another area and off-field schools, flag mainly online or distance providers; keep 3 per area.

OUTPUT
- Bottom line: 2 sentences: the leading graduate hubs and the least contested one, with its junior pay against the country.
- Recommended next step: one action (who, what, by when) and the data behind it.
- "Graduate hubs": Area | Graduates in the field, latest available | Entry-level posting index, last 12 months | Junior median base pay, local (USD) | Read. Top 8 by graduates.
- "Read" compares graduate rank with posting rank within the areas shown (editable defaults; first match wins): "Not in Draup" if postings are still missing (never ranked); "Thin market" under 5 on the index; "Less contested" if the graduate rank is 2+ places better; "Crowded" if the posting rank is 2+ better; else "Balanced".
- "Universities to approach": University | Area | Graduates in the field. Up to 10 rows, least contested area first.
- Gaps: no graduate trend, internship conversion or graduate migration; check where your hires studied versus work.
- Detail: top-10 graduates, city-to-area mapping, country junior median.

RULES
- Never divide graduates by postings. A count within 10% of the first in its group shares that rank (editable default).
- Show one junior pay figure per area and its % gap to the country. Highest median 25%+ above the lowest: flag it "check locally" (editable default). Identical medians across areas or Low confidence: a placeholder; don't compare on it.
- Label regions, states and counties as such. Flag implausibly small counts for large cities as coverage gaps. Outside the US, for technical fields also check "Engineering" graduates.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, field and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions (not a talent pool) using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Experience-band pay has no range of its own.
- The posting index is relative: rank on it only; never quote it as a count or mix it with other totals.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which areas in [Country] produce the most [Field or role] graduates? Rank the top 8 against entry-level [Entry role] postings and junior base pay, name the less contested hubs and the top 3 universities in each leading area.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
What skills do entry-level [Entry role] postings ask for most in the least contested area?
```

```text
Who are the biggest entry-level hirers in the crowded areas?
```

```text
Repeat this for a neighbouring country so I can compare graduate hubs across borders.
```

```text
Compare all-experience base pay for [Entry role] in the top 3 areas so I can see how pay grows after the first two years. Base pay only: not bonus, equity or total compensation.
```

```text
Draft a campus-partnership outreach note for the top university in the least contested area. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A place where graduate output ranks well ahead of entry-level hiring is often the easiest place to build a graduate pipeline quickly.
- Very low posting counts can mean a small ecosystem rather than an opportunity; check whether graduates there tend to relocate.
- A Draup job family (for example Software Developers) or a degree major (for example Civil Engineering) often gives cleaner graduate counts than a broad field such as Engineering, especially outside the US.
- Graduate areas can be wider than a city (a county, state or region); the answer shows which city sits in which area.

## Related prompts

- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Compare cities for graduate hiring](../../prompts/12-campus-and-early-careers/compare-cities.md): A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 when you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `get_academia_visualize_top_locations`, `get_talent_demand_across_locations`, `get_base_pay_by_role_locations`, `get_academia_visualize_top_universities`

Status: **tested live**. Prompt id: `campus-graduate-cities`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
