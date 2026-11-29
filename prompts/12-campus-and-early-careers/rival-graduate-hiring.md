[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Track a rival's graduate hiring

> **Whether one competitor is hiring more or fewer juniors than a year ago, measured against its overall hiring, plus the entry-level titles, skills and cities behind the change.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A competitor has launched, grown or cut a graduate programme near you, or you are benchmarking your campus plans against one rival. Use "Who is hiring entry-level talent" instead to see every employer hiring juniors into a role. | Talent Acquisition Leader, DEI & Early Careers, HR Business Partner | Everyone | 4–6 min | Hiring demand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival company]` | capgemini.com |
| `[Place (optional)]` | Poland |
| `[Role (optional)]` | Software Development Engineer |
| `[Cities (optional)]` | Kraków, Wrocław, Poznań |
| `[Entry-level band (optional)]` | 0–2 years required |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my competitive-intelligence analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival company: [website, e.g. capgemini.com]
- Place (optional): [a country or metro area, e.g. Poland; default: worldwide]
- Role (optional): [limit to one role, e.g. Software Development Engineer; default: all roles; services firms often title juniors "analyst" or "consultant"]
- Cities (optional): [up to 3 metro areas to compare, e.g. Kraków, Wrocław, Poznań]
- Entry-level band (optional): [default 0–2 years required (editable default)]

STEPS
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a fuzzy match, retry once by name, show both and ask me. Resolve Place, Role and Cities to Draup's exact names. Say which names were used.
2. Windows: the last 12 complete months and the 12 months before, as explicit date windows.
3. The rival's postings (in the place, and for the role if given) in each window, for all levels and for the entry-level band: add up the industry breakdown each time, including no industry. Work out the entry-level share and both growth rates.
4. Top 10 entry-level job titles in the latest window.
5. Top 10 skills in its entry-level postings in the latest window, each as a share of its entry-level postings.
6. If I gave Cities: its entry-level postings in each city, latest window, and their share of its entry-level total.
7. Market baseline, only if I gave a Role: the role's entry-level share in the place across all employers, latest window.
Steps 6–7 are extras: near 12 lookups, run step 7 first and offer the rest.

OUTPUT
- Bottom line: 2 sentences: what the rival is doing with junior hiring and what it means for our graduate pipeline.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Junior hiring at [Rival]": Measure | Latest 12 months | Previous 12 months | Change. Rows: all postings; entry-level postings; entry-level share; verdict.
- "What they hire juniors for": the top 5 titles and top 5 skills with counts or shares, one line each; then the city split.
- Gaps: postings are not hires; no intake sizes, pay or university links here; check campus events and offers you have lost to this rival.
- Detail: full title and skill lists, city counts, the market baseline.

RULES
- Verdict (editable defaults; first match wins): "Too thin to call" if the latest window has under 50 entry-level postings (only the earlier window under 50: give the verdict, marked "small base"); "Shifting toward juniors" if entry-level growth is 5 or more points above all-level growth; "Shifting away from juniors" if 5 or more points below; "In line with its overall hiring" otherwise. Always state the direction (up or down).
- Titles containing "senior", "lead", "principal" or "manager" inside the entry-level slice usually reflect a low stated minimum: list them separately.
- If Draup lists regional units of the same brand, use the one I confirm; never add them up without asking.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and city I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Take a role's skills from job postings (counted); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Rival company] hiring more or fewer juniors in [Place]? Entry-level postings this year vs last against its total postings, plus its top entry-level titles, skills and cities.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Compare this rival's junior hiring with a second competitor over the same windows.
```

```text
Which universities do early-career people at this rival come from?
```

```text
Show who else hires juniors into this role in the same place, so I can see this rival's share.
```

```text
Write a short internal note for our campus team on how to respond to this rival.
```

## Tips for better results

- A rival cutting junior postings in line with its overall hiring is usually a budget story; cutting them faster often signals a change in how work is staffed.
- Entry-level titles show the programme names a rival uses; students often search for those exact words.
- Rerun this each quarter with explicit date windows so the comparison stays clean.

## Related prompts

- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_core_skills_v3`

Status: **tested live**. Prompt id: `campus-rival-graduate-hiring`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
