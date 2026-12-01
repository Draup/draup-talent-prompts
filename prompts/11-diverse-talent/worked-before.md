[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where women in a role worked before

> **The 10–15 earlier employers that women now in a role in one place most often came from (inferred gender, aggregate counts), grouped by type, so you can recruit from proven feeders and spot routes in from other industries.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are building a diverse sourcing list and want feeder companies and routes from other industries rather than today's employers. Use "Where women in a role work" instead for current employers and their teams' share, and "Where women in a role studied" for schools. | Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | data analyst |
| `[Place]` | Kraków |
| `[Title variants]` | Optional: business intelligence analyst |
| `[Experience band]` | Optional: 0–5 years |
| `[Context]` | Optional: we want a returner track |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data analyst]
- Place: [city or metro area, e.g. Kraków]
- Title variants (optional): [up to 2, e.g. business intelligence analyst]
- Experience band (optional): [total years, e.g. 0–5 years for early-career feeders; default: all]
- Context (optional): [e.g. "we want a returner track" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender; work out women among known = women ÷ (women + men).
3. Pull the earlier employers of women currently holding those titles in the place (with any band). Work from its top 100 rows. If it fails or times out, retry once with a band or a narrower place and say so.
4. Merge spelling variants and units of one group (note merges), then sort into types:
   - "Same field": employers that typically hire this role;
   - "Other industries": employers outside the role's usual industries (industry moves, not career changes);
   - "Education": universities, research institutes, student groups;
   - "Staffing and training": staffing, RPO, bootcamps and training firms;
   - "Other": self-employed, freelance and unclear names.
5. Keep the top 15 employers by women count, excluding Education and Other. Work out concentration = the top 10's combined count ÷ the sum of all rows in the same list.

OUTPUT
- Bottom line: 2 sentences: where women in this role came from and what it means for my sourcing list.
- Recommended next step: one concrete action (e.g. who approaches which 5 feeders, by when) and the single number that justifies it.
- "Feeder employers": Rank | Employer | Women (mentions) | Type | Note (merges, staffing). Top 10.
- "Routes in": 3 bullets: the strongest feeder type and its count, the clearest other-industry route, and what the Education and Staffing counts suggest (e.g. graduate entry, contractor-to-permanent).
- Gaps: one person can list several earlier employers, so counts are mentions, not people; Draup doesn't show earlier job titles, when or why people moved, or women's share at each feeder.
- Detail: employers 11–15; type totals; merges made; the context counts.

RULES
- If concentration is under 15% (editable default) or no employer has 5+ mentions, call the feeders fragmented: favour type-level routes (industries, communities, returner programmes) over named companies.
- Under 50 mentions in total: directional; suggest title variants or a wider place.
- Show all ties at rank 10; label types as my reading of employer names.
- Use this for outreach only, never to single out or profile individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "mentions in Draup profiles, current holders"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows, merge spelling variants, and never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
List the top 10 earlier employers of women (inferred) now titled [Job title] in [Place] from Draup profiles, grouped by type (same field, other industries, education, staffing), with a concentration check; aggregate counts only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the top 5 feeders into a sourcing target list with one pitch angle each.
```

```text
Repeat for the 0–5 years band only, to see the early-career feeders.
```

```text
For the strongest other-industry route, run "Adjacent roles with more women" to see the skills gap.
```

```text
Combine these feeders with the top employers from "Where women in a role work" and the schools from "Where women in a role studied" into a 30-day recruiter plan.
```

## Tips for better results

- Large shared-service and consulting centres often appear as feeders; they can be strong sources even when their current teams are not especially balanced.
- Feeders from other industries are often the quickest way to widen a pool: check which skills transfer before you write them off.
- City-level searches usually work better than a whole country, which can produce a list too long to read.

## Related prompts

- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Where women in a role studied](../../prompts/11-diverse-talent/women-schools.md): The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.
- [Feeder companies behind a role](../../prompts/07-recruiting-and-sourcing/feeder-companies.md): The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
