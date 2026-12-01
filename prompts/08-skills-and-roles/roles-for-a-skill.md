[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which roles need this skill

> **For one skill in your market: the job titles, functions and kinds of work that ask for it, and the skills most often paired with it, so you know who to train first and what to bundle into a learning pathway.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are deciding who should take a new skills programme (e.g. SAP S/4HANA or Power BI), building a learning pathway, or scoping a skills-based hiring pool. Use "Reskilling path between two roles" when you start from a role, and "Rising and fading skills for a role" to see whether a skill is growing within one role. | L&D & Skills, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Skill]` | SAP S/4HANA |
| `[Location]` | Germany |
| `[Industry]` | Optional: Industrial |
| `[Context]` | Optional: "Fabrikam Manufacturing moves to S/4HANA next year: who needs training first?" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill: [e.g. SAP S/4HANA]
- Location: [country or city, e.g. Germany; default: global]
- Industry (optional): [e.g. Industrial]
- Context (optional): [e.g. "Fabrikam Manufacturing moves to S/4HANA next year: who needs training first?"]

STEPS
1. Resolve the skill to Draup's skill name(s). A product can map to several Draup skills (e.g. cloud and on-premise editions): list them and use all of them unless I say otherwise. Resolve the location. Say which names were used.
2. Pull job postings asking for the skill in the location (and industry, if given), last 12 months, job boards left out: total postings (the total across all industries), the top 12 job titles, the top business functions and the top 6 kinds of work.
3. Pull the top 15 skills in the same postings. The skill itself and its variants usually come first: use them to confirm the match, then treat the next 12 as "paired skills" (the top 10 up front, the rest under Detail).
4. Group the titles into 4–6 role clusters (e.g. consultants, data-migration specialists, finance users, sales roles) and give each cluster's postings.
5. Split builders from users: clusters where the skill is the core of the job (consultants, architects, developers) vs clusters that use it as a tool (analysts, planners, managers).

OUTPUT
- Bottom line: 2 sentences: who the market expects to have this skill and what that means for who we train first.
- Recommended next step: one action (who does what, by when, e.g. "L&D offers migration training to the finance-systems team first") and the data point behind it.
- "Who asks for it": Role cluster | Example titles | Postings (last 12 months) | Builder or user. Up to 6 rows.
- "Where it sits": business functions and kinds of work, each with postings and share of the skill's postings.
- "Pair it with": Paired skill | Postings | Share of the skill's postings. Top 10: the natural bundle for a learning pathway.
- Gaps: postings show demand, not how many of your people already have the skill; titles are long-tailed, so clusters are approximate; check your skills inventory.
- Detail: the raw title list with counts and the Draup skill names matched.

RULES
- Share = postings in the row ÷ total postings asking for the skill, same window and location.
- Function and kind-of-work rows can overlap or miss postings (a posting may carry several or none): don't make them sum to 100%.
- Under 100 total postings, widen to the country or global and say so (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For the skill [Skill] in [Location], show job postings from the last 12 months by job title, business function and type of work, plus the 12 skills most often asked for alongside it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies in [Location] post most for this skill? In-house employers first, staffing and IT-services firms flagged.
```

```text
Run "Rising and fading skills for a role" for the biggest builder cluster.
```

```text
Turn the paired skills into a 3-level learning pathway: foundation, practitioner, expert.
```

```text
Compare [Location] with [Second location] for this skill.
```

## Tips for better results

- Name the product the way people say it; the answer lists every Draup skill name it matched, so you can drop editions you don't use.
- The builder/user split usually maps to two different programmes: deep certification for builders, short task-based training for users.
- Paired skills that cluster around migration or integration often signal a project wave, not a permanent need.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [How hard is this skill to hire?](../../prompts/02-hiring-difficulty/skill-hard.md): For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.
- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
