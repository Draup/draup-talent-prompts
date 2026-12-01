[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Skills by level for one role

> **For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing levelled job descriptions, a levelling guide or a competency framework for one role, or Draup's related roles for a family are specialisms rather than levels. Use "Career ladder for a job family" to compare pay across distinct roles, "How much experience postings ask for" for the experience bar alone, and "Skills employers want from juniors" for entry-level hiring. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Location]` | Bengaluru |
| `[Level bands]` | Optional: 0–2, 3–5, 6–9, 10+ years |
| `[Context]` | Optional: "Fabrikam Manufacturing is splitting one data science grade into four levels" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-levelling analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Location: [city or country, e.g. Bengaluru; default: global]
- Level bands (optional): [minimum years of experience asked; default: 0–2, 3–5, 6–9, 10+]
- Context (optional): [e.g. "Fabrikam Manufacturing is splitting one data science grade into four levels"]

STEPS
1. Resolve the role and location. If the role is only a suggested match, check it returns postings before using it.
2. Pull the distribution of minimum experience asked in postings for the role in the location (last 12 months), with its median. Ignore values above 30 years (parsing noise). Add up the postings in each band: that is each band's base. Say how many postings state a minimum at all.
3. For each band, pull the top 15 skills and the top 6 job titles in postings asking for that minimum experience (job boards left out).
4. Work out shares: postings naming the skill in a band ÷ that band's base. A skill missing from a band's top 15 is "below top 15 (under X%)", X being that band's 15th skill's share; compare it as X and say so.
5. Classify each skill, first match wins (editable defaults): Thin = the band's base is under 50 postings: show its lists, but draw no signals from it; Core at every level = 30%+ in every band that isn't thin; Grows with level = at least 10 points higher in the most senior band than in the most junior (both not thin); Fades with level = at least 10 points lower; Level-specific = in one band's top 15 only; Steady = the rest.
6. Titles: for each band, the most common title and the level words employers use (e.g. junior, senior, lead, principal, staff).

OUTPUT
- Bottom line: 2 sentences: what really changes with seniority for this role and what it means for our levels.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills by level": Skill | 0–2 | 3–5 | 6–9 | 10+ (share of that band's postings, last 12 months). Up to 10 rows: Grows first, then Fades, then Core at every level.
- "What marks each level": one line per band: postings in the band, the common title, and 2–3 skills that are rising or level-specific there.
- Gaps: postings state a minimum experience, not a job level, and many state none; level words vary by employer; check against your own levelling and promotion criteria.
- Detail: each band's top 15 skills (counts and shares), top 6 titles, and the experience distribution.

RULES
- Compare shares, never raw counts: senior bands have far fewer postings.
- Never call a skill "senior" from one band alone; it must meet the Grows rule.
- Bands come from the minimum experience employers ask for, not the years people have: say so once.
- If I change the bands, keep them non-overlapping and apply the same bands to every pull.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Location], compare job postings (last 12 months) asking for 0–2, 3–5, 6–9 and 10+ years' experience: each level's top skills by share, skills that grow or fade with seniority, and the titles used.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write a one-line level descriptor for each band from these results.
```

```text
Draft the senior-level job description using the 6–9 band's skills. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same comparison for [Second location] and show where the levels differ.
```

```text
What base pay does Draup model for 2, 5 and 10 years' experience in this role here? Base pay only: not bonus, equity or total compensation.
```

## Tips for better results

- Most skills appear at every level; the useful signal is usually a handful of skills whose share climbs with seniority.
- If the 10+ band is thin, try the country: senior postings are often too few in one city.
- Pair the title words with the skill shifts: when employers use "lead" or "principal" at the same band where ownership skills climb, that is a natural level boundary.

## Related prompts

- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.
- [Define a role from market data](../../prompts/08-skills-and-roles/role-profile.md): A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- [Skills employers want from juniors](../../prompts/12-campus-and-early-careers/entry-skills.md): The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
