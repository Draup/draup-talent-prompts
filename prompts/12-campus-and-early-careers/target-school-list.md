[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build a target-school list across cities

> **One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting a national or multi-city campus list for one graduate role and must decide where to spend a limited events budget. Use "Top universities for a field" instead when you only care about one city, and "Big STEM campuses with gender balance" when gender balance in one place is the main goal. | Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC | Everyone | 4–6 min | Universities & graduates, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Cities]` | Chicago, Atlanta, Dallas-Fort Worth, Boston |
| `[Job title for the feeder check]` | data analyst |
| `[Schools per city]` | Optional: 5 |
| `[Context]` | Optional: we can staff 12 campus events a year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my campus-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Data Analyst]
- Cities: [2–4 metro areas, e.g. Chicago, Atlanta, Dallas-Fort Worth, Boston]
- Job title for the feeder check: [the title juniors hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add the local-language title, e.g. "konstruktor"]
- Schools per city (optional): [default 5]
- Context (optional): [e.g. "12 campus events a year"]

STEPS
1. Resolve Role and Cities, then look up the role's job family. Cap at 4 cities.
2. Each city: universities ranked by graduates in fields linked to the job family; keep the top 10.
3. One pull across all cities: Draup's university list narrowed to the job family, first 40 by STEM graduates; keep metro, STEM graduates, research index, gender diversity index, degrees offered and latest academic year.
4. One pull across all cities: schools of current profiles holding the job title with 0–3 years' experience. Merge business-school, campus and spelling variants into the parent university; drop high schools (including India's junior and coaching colleges), study-abroad providers and online platforms; set bootcamps, coding schools and apprenticeship colleges aside as "Non-degree routes seen". Keep the top 20.
5. Tier (editable defaults; first match wins):
   - "Anchor": top 5 in its city for job-family graduates and a top-10 feeder.
   - "Core": top [Schools per city] in its city for job-family graduates, or a top-10 feeder in one of my cities.
   - "Opportunistic": in its city's top 10 with a gender diversity index of 6.5+ or a research index of 7+.
   - "Out-of-area feeder": a top-10 feeder outside all my cities with 3+ profiles.
   - Leave the rest out.
6. Flag universities with no bachelor's degree ("certificate-heavy"), mainly online, or listed under a different metro. Leave out off-field schools (e.g. music academies).

OUTPUT
- Bottom line: 2 sentences: the anchor schools to lock in and the city where the list is thinnest.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Target-school list": University (city) | Job-family graduates, latest year | Early-career profiles, 0–3 yrs | Gender diversity index (0–10) | Tier. Anchors, then Core, then Opportunistic; up to 10 rows.
- "By city": one line each: anchors, core count, best opportunistic pick.
- "Out-of-area feeders": up to 3.
- Gaps: graduates count every degree level, with no trend; profiles cover only people Draup tracks; no acceptance data by campus. Check your own hires by school.
- Detail: remaining tiered schools, merged variants, flags, and non-degree routes seen (take them to "Bootcamp and community routes into a role").

RULES
- Within a tier, rank by job-family graduates; a university missing that count shows "Not in Draup" and never ranks first.
- Under 30 profiles in the cleaned top 20 (editable default): tier on graduates only and say so.
- The gender diversity index covers all of a university's graduates, not the field. A row with one index is "Unclear": don't tier on it. Leave affiliating universities and exam boards out of the feeder rank.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve every role, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] across [Cities], tier universities into anchor, core and opportunistic using job-family graduates, where early-career [Job title for the feeder check] profiles studied, and each school's gender diversity index.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a one-page campus calendar for the anchor schools, spread across the academic year.
```

```text
Add one more city and re-tier the list.
```

```text
For the top anchor school, brief me before a campus visit.
```

```text
Show the female share of early-career people in this role in each city, so we can see where the pipeline is most balanced.
```

## Tips for better results

- Out-of-area feeders often supply as many juniors as local campuses; a virtual event can reach them cheaply.
- Large public universities sometimes have no research index; judge them on graduates and feeder counts instead.
- Community and career colleges can rank high on graduates because every degree level counts; check degrees offered before booking a visit.

## Related prompts

- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Where women in a role studied](../../prompts/11-diverse-talent/women-schools.md): The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
