[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Career ladder for a job family

> **A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are building or levelling a job family from several distinct roles, designing career paths for a function, or explaining promotion steps to employees. Use "Skills by level for one role" to level one role by experience, "Reskilling path between two roles" for a move across families, "Map a company's roles and skills" to see how one company structures its roles, and "Draft pay ranges for a job family" for pay ranges by grade. | L&D & Skills, HR Business Partner, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Roles & skills, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Anchor role]` | Financial Analyst |
| `[Location]` | London |
| `[Roles to include]` | Optional: FP&A Analyst, Finance Business Partner, FP&A Manager, FP&A Director |
| `[Context]` | Optional: "levelling Northwind Health's finance family into 5 grades" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture and career-pathing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Anchor role: [a role in the family, e.g. Financial Analyst]
- Location: [city or country, e.g. London]
- Roles to include (optional): [up to 5, e.g. FP&A Analyst, FP&A Manager, FP&A Director; default: picked from Draup's peer roles]
- Context (optional): [e.g. "levelling Northwind Health's finance family into 5 grades"]

STEPS
1. Resolve the anchor role, any listed roles and the location (standard rules below).
2. Pull the anchor's role record: family, description and peer roles. If I listed no roles, pick up to 5 peers that form a plausible path in the same specialism (entry, mid, manager, director). Peer roles are often specialisms, not levels: if fewer than 3 form a path, say so and offer pay by years of experience instead.
3. Pull base pay (median, 10th–90th percentile, confidence, reported salaries) for all ladder roles in one comparison. Keep roles with no pay data at the end as "Not in Draup"; never rank them.
4. For the 3 rungs used in step 6, pull the minimum experience asked in postings (last 12 months) and its median; mark others "not pulled".
5. Order the rungs by median pay; medians within 5% of each other are one level (editable default). If pay and experience disagree, keep the pay order and flag it.
6. For 3 rungs (lowest, middle, highest), pull the top 12 skills in postings; under 30 postings, use the nearest rung with more and say so. For each step up, list skills found at the higher rung but not the lower: these mark the move.

OUTPUT
- Bottom line: 2 sentences: the shape of the ladder (how many real steps, where the biggest pay jump is) and what it means for our grading.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "The ladder": Role | Median annual base pay (local, USD) | 10th–90th percentile | Confidence (salaries) | Median years asked. One row per role, lowest pay first.
- "What marks each move up": per step, 3–5 skills new at the higher rung.
- Flags: pay and experience disagreeing; roles that may sit in another track.
- Gaps: market roles, not your grades; Draup has no data on moves between them; check your promotion history.
- Detail: experience distributions and full skill lists.

RULES
- Call a pay figure "indicative only" if Draup's confidence is Low or it rests on fewer than 30 reported salaries, and show it below the ladder, not as a rung. No salary count, or a 10th percentile equal to the median or 90th, means a placeholder.
- Never invent a rung: under 3 roles with pay data, say the family is too thin and suggest the country.
- Experience comes from postings and pay from salary data: never combine them into one figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a career ladder around [Anchor role] in [Location]: up to 5 roles from its family ordered by median base pay, the median experience employers ask for at each, and the skills that appear at each step up.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Map these rungs to our grades: [paste grade names and pay ranges].
```

```text
Show the same ladder for [Second location] and the pay gap at each rung.
```

```text
Draft a one-page career-path guide for employees in this family. Check your Draup licence before publishing Draup data externally.
```

```text
Which skills from the top rung are rising in postings? Run "Rising and fading skills for a role" for it.
```

## Tips for better results

- List your own rungs in Roles to include when you know the path; Draup's peer list mixes specialisms and seniority.
- Overlapping pay ranges between rungs are common in market data; they often point to rungs your grading can merge.
- Use the skills that mark each move as promotion criteria drafts, then test them with managers.

## Related prompts

- [Skills by level for one role](../../prompts/08-skills-and-roles/by-level.md): For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Draft pay ranges for a job family](../../prompts/03-pay-benchmarks/range-grid.md): A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated.
- [Which of these roles pays more](../../prompts/03-pay-benchmarks/compare-roles.md): Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
