[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Brief me before a campus visit

> **A one-page profile of one named university: graduates, field strength and rank in its city, research and gender indices, how many early-career people in your role studied there, and which employers and cities its alumni now work in.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are about to visit, sponsor or sign a partnership with one named university. Use "Schools early-career hires come from" instead when you want to compare all the schools in a city, and "Build a target-school list across cities" when you are still choosing which campuses to target. | Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer | Everyone | 2–4 min | Universities & graduates, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[University]` | Georgia Institute of Technology |
| `[City]` | Atlanta |
| `[Role]` | Data Analyst |
| `[Job title]` | data analyst |
| `[Our company (optional)]` | northwindhealth.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my campus-relations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- University: [the name students use, e.g. Georgia Institute of Technology; a renamed university may appear under its old name]
- City: [its metro area, e.g. Atlanta]
- Role: [the graduate role, e.g. Data Analyst]
- Job title: [the title juniors hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add a local-language title if common]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]

STEPS
1. Resolve City and Role to Draup's exact names and look up the role's job family; say which were used.
2. Profile: find the university in Draup's university list for the city (first 25 by STEM graduates, else by total graduates). Keep total and STEM graduates, research and gender diversity indices, degrees offered, latest year and STEM rank. Not found: say so.
3. Field strength: universities in the city ranked by graduates in fields linked to the job family; give its count and rank.
4. Local feeders: schools of current profiles in the city holding the job title with 0–3 years' experience; merge the university's variants and give its count and rank. Affiliating universities and exam boards are degree bodies, not campuses: leave them out of the rank and say so.
5. Alumni: current employers and metros of profiles holding the job title with 0–3 years' experience who studied there (few results: retry its short name and say which worked). Drop the university itself, placeholders and self-employment; label IT-services, consulting and engineering-services firms; keep the top 10 employers and top 5 metros, and the share in my city.
6. Our company, if given: find it by website, check the name returned is ours, and give its alumni count.

OUTPUT
- Bottom line: 2 sentences: how strong this campus is for the role and who competes for its graduates.
- Recommended next step: one action for the visit (who, what, by when) and the number behind it.
- "Campus at a glance": Measure | Value | Unit and window | Read. Rows: total graduates; STEM graduates; job-family graduates (city rank); research index; gender diversity index; early-career [Job title]s in the city who studied here (rank); share of its early-career alumni working in the city.
- "Who hires its graduates": Employer | Early-career alumni [Job title]s | Type. Top 10.
- "Talking points": 3 bullets, each tied to a number above.
- Gaps: no graduates by department or graduation year; no placement or salary outcomes; profiles cover only people Draup tracks. Ask the careers office for its placement report.
- Detail: alumni metros, merged variants.

RULES
- Retention (editable defaults; first match wins): "Thin sample" under 30 alumni profiles (counts only); "Stays local" if 50%+ work in the city; "Moves away" under 25%; "Mixed" otherwise.
- If the listed metro differs from the city I gave, say so.
- Never name, describe or suggest contacting individual alumni.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every university, role, title, city and company I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Brief me on [University] in [City] for [Role]: graduates, field rank, research and gender indices, early-career [Job title]s who studied there, and the employers and cities its alumni work in.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the talking points into a 5-minute opening for the careers-office meeting.
```

```text
Compare this university with the 2 universities just above it on the same measures.
```

```text
For the top 3 employers of its alumni, draft a graduate pitch that answers what they offer.
```

```text
Draft a short partnership proposal for the careers office. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- If most alumni leave the city, a remote-friendly or relocation offer often matters more than a local campus stand.
- Universities often appear under several names (business school, campus); give the common name and let the brief merge variants.
- Ask the careers office for its placement report and compare it with the employer list here.

## Related prompts

- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `university_hiring_universities`, `get_academia_visualize_top_universities`, `visualize_schools`, `visualize_account`, `visualize_locations`, `get_account_id`

Status: **tested live**. Prompt id: `campus-visit-brief`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
