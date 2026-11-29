[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Internship and graduate-scheme postings

> **How much of a role's hiring in a place is internships, which employers run the most internships and graduate schemes, and the intern titles they use, with job boards and training providers separated out.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are benchmarking your internship programme or graduate scheme against the market, or planning internship volumes. Use "Who is hiring entry-level talent" instead for all junior jobs, not just internships and schemes, and "When to open graduate applications" for the months employers post them. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | United Kingdom |
| `[Scheme words (optional)]` | graduate scheme, graduate programme, trainee |
| `[Context (optional)]` | we take 15 summer interns and convert about half |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role your interns or graduates join, e.g. Data Analyst]
- Place: [a metro area or country, e.g. United Kingdom]
- Scheme words (optional): [phrases employers use, e.g. graduate scheme, graduate programme, trainee; default: graduate scheme, graduate programme, graduate program]
- Context (optional): [anything else, e.g. "we take 15 summer interns and convert about half"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. Look up the role's job family in Draup's role record (e.g. Data Analyst → Business Intelligence & Analytics).
2. Work-type mix for the role in the place, last 12 months: full-time, contract, intern, part-time, temporary, freelance and not stated. Work out the intern share of postings that state a work type, and the not-stated share.
3. Top 15 employers posting internships for the role, leaving out job portals.
4. Top 10 intern job titles in the role's job family in the place: titles containing "intern", "internship" or "trainee".
5. If I gave scheme words (or by default), the top 15 employers whose postings in the place mention them (all roles, not just this one), leaving out job portals.
6. Label every employer in steps 3 and 5: direct employer; job board or aggregator (drop it); graduate-recruitment agency; apprenticeship or training provider; staffing firm.

OUTPUT
- Bottom line: 2 sentences: how big the internship market is for this role here and who sets the pace.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Internship market": Measure | Value | Window and unit. Rows: all postings for the role; intern postings; intern share of postings with a stated work type; share with no stated work type; postings mentioning the scheme words.
- "Who runs internships and schemes": Company | Intern postings | Scheme postings (all roles) | Type. Top 10 direct employers first; then one line naming the agencies and training providers.
- "Intern titles": the top 5 titles with counts, one line.
- Gaps: no conversion rates, stipends, seasonality or applicant volumes; check your own intern-to-hire conversion and acceptance rates.
- Detail: the full work-type split, all employers with their labels, the full title list.

RULES
- Most postings state no work type, so present the intern share as "at least X% of postings with a stated work type", never as a share of all postings.
- In some countries apprenticeship and training providers advertise heavily as "intern" or "trainee"; keep them out of the direct-employer ranking and count them separately.
- Scheme-word matches count postings that mention the phrase anywhere, which can include adverts for experienced roles; call this "postings mentioning", not "graduate schemes".
- Merge duplicate employer names (regional entities of one company) and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "intern postings, last 12 months"; "share of postings with a stated work type, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Internships for [Role] in [Place], last 12 months: intern share of postings with a stated work type, top 10 employers posting internships, common intern titles, and who advertises [Scheme words] — job boards and training providers flagged.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of these direct employers also post the most entry-level jobs for this role?
```

```text
Show junior base pay for this role in the same place so we can set intern-to-graduate offers.
```

```text
Run the same view for a second country where we run internships.
```

```text
Draft a one-page internship benchmark for our early-careers committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Graduate job boards and recruitment agencies often top scheme-word searches; the direct-employer list underneath is usually the real benchmark.
- Intern titles show how competitors brand their programmes; reuse the wording students search for.
- Pull this twice a year, before your intern recruiting season and after, to see who entered the market.

## Related prompts

- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Skills employers want from juniors](../../prompts/12-campus-and-early-careers/entry-skills.md): The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_work_type`, `talent_demand_top_companies_v3`, `talent_demand_visualize_job_title_v3`

Status: **tested live**. Prompt id: `campus-intern-postings`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
