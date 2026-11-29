[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Phone-screen kit for one req

> **A one-page phone-screen kit for one role and city: the skills most job postings demand (knock-outs) and the ones that only set people apart, interchangeable skill groups, the experience employers ask for, titles that count as a match, eight screening questions, and a check of your pay range against Draup's band.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you start screening applicants or sourced candidates for a new req, or when you hand first screens to a coordinator or agency. Use "Intake meeting brief for a new req" to agree the req with the hiring manager first, "Are my must-have skills too narrow?" when a must-have shrinks the pool, and "Draft a job description from postings" when you need the ad itself. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand, Roles & skills, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Backend Engineer |
| `[City]` | London |
| `[Experience asked]` | 5–8 years |
| `[Manager's must-haves (optional)]` | Kotlin, Apache Kafka, PostgreSQL |
| `[Our range (optional)]` | GBP 75,000–90,000 annual base |
| `[Context (optional)]` | a coordinator runs first screens |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my technical screening partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the req, e.g. Backend Engineer]
- City: [metro area or country, e.g. London]
- Experience asked: [total years, e.g. 5–8]
- Manager's must-haves (optional): [e.g. Kotlin, Apache Kafka, PostgreSQL]
- Our range (optional): [annual base, e.g. GBP 75,000–90,000]
- Context (optional): [e.g. "a coordinator runs first screens"]

STEPS
1. Resolve Role, City and must-haves; say which names were used. Use the nearest role for common titles and say so.
2. Total postings for Role in City, last 12 months, job boards excluded: sum every industry row, unassigned included.
3. Top 20 posting skills with counts; share = skill postings ÷ step 2 total. Add Draup's ordered skill list for Role (top 25).
4. Tiers, first match wins (editable defaults): "Knock-out" = share 25%+; "Expected" = 10–24.9%; "Differentiator" = under 10% but in Draup's top 25. Group interchangeable skills (e.g. Java, Python or C#; AWS, Azure or Google Cloud) and screen for any one of a group; skip generic labels (e.g. DevOps Principles).
5. Each must-have: share and tier. Outside the top 20: one lookup filtered to that skill gives its count and the skills asked alongside it. Empty? Rerun without Role; under 20 City postings = "Not in Draup", not unusual. Under 10% = "unusual ask"; if a Knock-out appears in most of its postings, suggest accepting that instead.
6. Experience: minimum years asked in postings (median; shares asking 0–4, 5–7, 8+). Place Experience asked against it.
7. Titles: top 15 posting titles; set aside seniority variants; flag different jobs.
8. Pay: median, 10th–90th percentile, confidence and salaries for Role in City, plus the modelled median for the Experience asked band (one try). Place Our range against them.
9. Questions: from Draup's role responsibilities and the Knock-out and Expected tiers, write 8 behavioural questions, each tied to one skill or responsibility, with what a strong answer mentions.

OUTPUT
- Bottom line: 2 sentences: what a qualified candidate must show, and the manager ask most likely to slow screening.
- Recommended next step: who changes which screen criterion, by when, and the share behind it.
- "Screen criteria": Tier | Skill or group | Share of postings (last 12 months) | Manager asked? Up to 10 rows, Knock-outs first.
- "Eight screening questions": Question | Tests | Strong answer mentions.
- Experience and titles: 2 lines: the range most postings ask, where our ask sits, titles to accept.
- Pay expectation check: where each end of Our range sits (below 10th, 10th–median, median–90th, above), plus one question for candidates expecting more.
- Gaps: postings show what employers ask, not what candidates have; no interview or pass-rate data.
- Detail: skill counts and list, titles, experience split.

RULES
- At most 4 Knock-outs (editable default), a group counting as one; extras move to Expected.
- Screen on skills and experience only: never ask about age, family, nationality, health or other protected traits; never make a school or employer a knock-out.
- Every share uses step 2's total; never add skill counts together.
- The band median is modelled with no range: never pair it with the all-experience range; missing or equal to the overall median = the band adds nothing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months; leave out job boards and aggregators.
- Take skills from postings (counted) or Draup's skill list for the role (ordered), never from the role description.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Keep to about 550 words, at most 2 tables before Gaps; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Phone-screen kit for [Role] in [City], [Experience asked] years, must-haves [Manager's must-haves], range [Our range]: skill tiers by share of postings, interchangeable groups, experience and titles to accept, eight questions, pay check.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the screen criteria into a one-page scorecard a coordinator can fill in during the call, with a 1–4 scale per criterion.
```

```text
Rerun the kit for [Second city] and show which knock-outs change between the two cities.
```

```text
Run "Are my must-have skills too narrow?" for the unusual asks and show how much each shrinks the talent pool.
```

```text
Rewrite the eight questions for a staff-level candidate, using the skills that postings asking 8+ years add.
```

```text
Write a short note to the hiring manager proposing the knock-out list and the one ask to relax, using the shares above.
```

## Tips for better results

- Agree the knock-outs with the hiring manager before the first call; the kit is most useful when everyone screens against the same four.
- Language and cloud skills are often interchangeable for strong engineers: screening for any one of a group usually keeps good people in.
- A low share for a must-have often means the manager wants a niche variant of a common skill; the skills asked alongside it show what to accept instead.
- Keep the questions behavioural and job-related, and run the same questions for every candidate on the req.

## Related prompts

- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Draft a job description from postings](../../prompts/08-skills-and-roles/jd-draft.md): An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_core_skills_v3`, `get_core_skill_filter_options_v3`, `talent_demand_visualize_min_experience`, `talent_demand_visualize_job_title_v3`, `role_description_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `sourcing-screen-kit`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
