[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Local training pipeline against hiring demand

> **For up to 3 roles that need a qualification or licence in one US metro: yearly graduate completions in the matching program against postings and projected pool growth, a Pipeline-short / Tight / Pipeline-rich verdict per role, and the local schools worth partnering with.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When deciding where to fund school partnerships, clinical or apprenticeship placements, residency places or grow-your-own programmes, or when leaders ask why a licensed role never fills locally. Use "Technician pipeline from colleges and polytechnics" for technician roles with junior pay and rival hirers, "Top universities for a field" for a degree-level school ranking without the demand comparison, and "Hire junior and train, or experienced?" once you know the pipeline is short. | Talent Acquisition Leader, Workforce Planner & People Analytics, DEI & Early Careers | In-house HR & TA | 4–6 min | Universities & graduates, Hiring demand, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Columbus, Ohio |
| `[Roles]` | Registered Nurse, Pharmacist, Medical Technologist |
| `[Our yearly hires (optional)]` | Registered Nurse 400, Pharmacist 25 |
| `[Context (optional)]` | we fund 40 clinical placements a year with two colleges |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers and workforce-pipeline analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one US metro, e.g. Columbus, Ohio]
- Roles: [up to 3 roles that need a qualification or licence, e.g. Registered Nurse, Pharmacist, Medical Technologist]
- Our yearly hires (optional): [per role, e.g. "Registered Nurse 400, Pharmacist 25"]
- Context (optional): [e.g. "we fund 40 clinical placements a year"]

STEPS
1. Resolve the place and roles to Draup's exact names. Over 3 roles: do the 3 with the most hires first.
2. Talent pool for all roles in the place, one pull: size, 95% range and projected supply growth per year. Net new talent per year = pool × growth/yr, labelled "estimate".
3. Job postings per role, last 12 complete months, one pull each, job portals excluded: total = the industry breakdown summed, unassigned row included; show the professional-services share (mostly staffing agencies).
4. Graduate completions in the place for the broad field that trains these roles (e.g. health professions), one pull. Match each role to its closest program and say which; a program feeding several of my roles is "shared": never split it; use those roles' combined postings and net new talent.
5. For the program of the role with the most postings, the schools in the place ranked by completions, one pull: top 10, each labelled community college, university or specialist college from its name.
6. Ratios per role, each labelled "ratio, not a forecast": pipeline cover = completions ÷ postings (last 12 months); graduate share of growth = completions ÷ net new talent per year. If I gave Our yearly hires: our hires as % of completions.

OUTPUT
- Bottom line: 2 sentences: which roles the local pipeline can and cannot feed, and what that means for school partnerships, residency places or recruiting from outside the metro.
- Recommended next step: one action with an owner and a date (e.g. "the TA lead proposes a placement partnership with the top two schools before the spring cohort") and the ratio behind it.
- Table "Pipeline against demand": Role | Completions per year (program) | Postings (last 12 months) | Pipeline cover | Verdict.
- Table "Schools to partner with": School | Completions | Type | Note. Top 8.
- Gaps: completions are not licensed new entrants: licensing pass rates, graduates who move away and those who never practise are not in Draup, nor are residency, vacancy or turnover data. Postings overstate hires (reposts, multi-opening ads). Check state licensing-board and school pass-rate data.
- Detail: programs with completions, net new talent per role, schools 9–10.

RULES
- Verdict (first match wins; editable defaults): Not rated = under 100 postings or no matching program; Shared program = feeds several of my roles: rate the group on combined cover, labelled "shared, upper bound"; Pipeline-short = cover under 0.15; Tight = 0.15–0.49; Pipeline-rich = 0.5 or more.
- If our hires exceed 20% of a program's local completions (editable default), flag "we depend on this pipeline".
- Rank schools by completions only, never by research or reputation scores.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Place]: yearly graduate completions in each matching program vs postings (last 12 months) and projected pool growth, a Pipeline-short / Tight / Pipeline-rich verdict, top schools by completions, and [Our yearly hires] as % of local output.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Pipeline-short role, compare the same ratio in two neighbouring metros so we can see where to recruit graduates from.
```

```text
List the top 10 schools for the second role's program, with completions and type.
```

```text
Draft a one-page partnership proposal for the top two schools, using only these figures. Check your Draup licence before publishing Draup data externally.
```

```text
Show who else posts most for the Pipeline-short role in this metro over the last 12 months, with staffing firms on their own line.
```

## Tips for better results

- A low cover ratio is normal for roles with many reposted ads; compare roles with each other and the same role over time rather than reading the ratio as a shortage count.
- Check whether any top school is run by or affiliated with a rival employer; its graduates may be harder to attract.
- Broad programs such as allied health train several roles at once, so treat their numbers as shared capacity, not one role's pipeline.

## Related prompts

- [Technician pipeline from colleges and polytechnics](../../prompts/12-campus-and-early-careers/technician-pipeline.md): A tiered list of the colleges and polytechnics producing technicians in one city, who competes for junior technicians there, and where junior technician pay sits.
- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_talent_size_compare_roles_v3`, `talent_demand_visualize_verticals_v3`, `get_academia_visualize_top_majors`, `get_academia_visualize_top_universities`

Status: **tested live**. Prompt id: `campus-pipeline-vs-demand`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
