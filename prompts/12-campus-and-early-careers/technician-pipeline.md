[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Technician pipeline from colleges and polytechnics

> **A tiered list of the colleges and polytechnics producing technicians in one city, who competes for junior technicians there, and where junior technician pay sits.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You hire technicians, apprentices or diploma engineers rather than graduates with bachelor's degrees. Use "Top universities for a field" instead for degree-level graduate roles, and "Build a target-school list across cities" when you need one list across several cities. | Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC | Everyone | 4–6 min | Universities & graduates, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Technician roles]` | Maintenance Technician, Electrical Technician |
| `[Place]` | Houston |
| `[Field of study (optional)]` | engineering technologies |
| `[Hires per year (optional)]` | 25 |
| `[Context (optional)]` | Fabrikam Manufacturing runs a two-year apprenticeship |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my technician-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Technician roles: [1–2, e.g. Maintenance Technician, Electrical Technician]
- Place: [one metro area, e.g. Houston]
- Field of study (optional): [default: engineering technologies]
- Hires per year (optional): [e.g. 25]
- Context (optional): [e.g. "we run a two-year apprenticeship"]

STEPS
1. Resolve the roles and Place to Draup's exact names; say which were used.
2. Colleges: institutions in the place ranked by graduates in the field (latest year), top 15.
3. One pull: Draup's university list for the place narrowed to the field, by total graduates (first 20); keep degrees offered, public or private and latest academic year.
4. Merge campuses of one institution. Label each "Sub-degree route" (offers associate degrees or certificates) or "Degree only". Flag any listed under another metro or outside the field (e.g. a diving school).
5. Demand: the roles' postings asking 0–2 years in the place by industry (sum every row, incl. no industry), and their top 15 employers, job portals excluded; drop boards and staffing firms (flag likely ones by name), merge duplicates, keep 8.
6. Pay: all-experience base pay for the roles in the place (median, 10th–90th, confidence, reported salaries), then the modelled 0–2-year median.

OUTPUT
- Bottom line: 2 sentences: the 2–3 colleges that can supply most junior technicians and who we compete with for them.
- Recommended next step: one action (who, what, by when) and its number.
- "Technician colleges": Institution | Field graduates, latest year | Route (sub-degree or degree only) | Public/private | Tier. Up to 10 rows.
- "Who competes for junior technicians": Employer | Entry-level postings, last 12 months | Industry. Top 8, then the top 3 industries' shares.
- "Pay and target": per role, the junior median and its position beside the all-experience 10th–90th range; if given, Hires per year as a share of the top-5 colleges' field graduates.
- Gaps: graduates count every award level, not split by programme; no apprenticeship, licensing or placement data. Check apprentice conversion and local trade-school intakes.
- Detail: remaining colleges, degree-only universities, full industry split.

RULES
- Tier (editable defaults; first match wins): "Unknown" if field graduates are missing (rank last); "Anchor": top 3 by field graduates with a sub-degree route; "Core": top 10 with a sub-degree route; "Degree route": a degree-only university in the top 10 (suits technologist roles, not technicians); leave the rest out.
- Junior pay position (first match wins): "No junior estimate" if missing, without a confidence level, or equal to the all-experience median (show the 10th percentile as "rough floor"); "At the floor" if within 5% of the 10th percentile (editable default); "Below the range"; else "Within the range".
- "Stretch" if the target is above 10% of field graduates (editable default). Under 30 entry-level postings in total: counts only, competition read indicative.
- Outside the US, diploma boards and many polytechnics are only partly covered: call the list a starting point, never the full diploma output.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Under 30 reported salaries is indicative only.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Technician roles] in [Place]: rank the colleges and polytechnics by graduates in [Field of study], flag which offer sub-degree routes, show who competes for junior technicians, and where junior pay sits.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for a second city and compare the two college lists.
```

```text
Which skills do junior technician postings here ask for most, so we can shape the apprenticeship?
```

```text
Compare junior pay for these technician roles with the graduate engineer role we also hire.
```

```text
Draft an outreach note to the top two colleges' careers offices about our apprenticeship. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Junior technicians are often recruited by facilities, property and hospitality employers as much as by manufacturers; pitch against them, not only against plants.
- Community and technical colleges usually beat universities for technician volume; a university with only bachelor's degrees suits technologist roles better.
- Outside the US, ask local polytechnics and diploma boards for their intake numbers: Draup's list is a starting point there.

## Related prompts

- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_academia_visualize_top_universities`, `university_hiring_universities`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `campus-technician-pipeline`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
