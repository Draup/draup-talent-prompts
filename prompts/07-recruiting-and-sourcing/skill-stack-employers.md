[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where people with a skill stack work

> **Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The title is too generic or too varied to search on, for example streaming engineers who call themselves software engineers. Use "Size a niche skill combination" instead to size the pool with a range, and "Target companies to source from" when a clear job title defines the talent. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Skills]` | Apache Kafka, Apache Flink |
| `[Place]` | Bengaluru |
| `[Role]` | Optional: Data Engineer |
| `[Experience band]` | Optional: 4–10 years |
| `[Exclude]` | Optional: Northwind Health |
| `[Context]` | Optional: real-time payments work |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skills: [2–4 must-have skills, e.g. Apache Kafka, Apache Flink]
- Place: [city or country, e.g. Bengaluru]
- Role (optional): [narrow to one role, e.g. Data Engineer; default: any title]
- Experience band (optional): [total years, e.g. 4–10; default: all]
- Exclude (optional): [your own company or no-hire clients, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "real-time payments work"]

STEPS
1. Resolve each skill, Place and Role; say which names were used. Short skill names can match unrelated skills: check the meaning and retry once with the fuller name. Over 4 skills? Ask which 4 matter most.
2. Group size: count Draup's talent-pool profiles in [Place] listing all the skills (plus Role and band if given). Under 50? Also count those listing any of them and say which group the answer uses.
3. Where they work: current employers of the same group. Work with the top 30: merge variants and parent/subsidiary rows; drop self-employed, freelance, junk rows and excluded companies.
4. Classify the top 15: in-house, IT services or consulting, or staffing/RPO, checking Draup's company profile for up to 5 you can't place ("unclear" rather than guess). Leave out likely mix-ups with a similarly named company (e.g. a small firm based abroad with many local profiles).
5. Titles: the job titles of the same group, merged into title families (seniority, numbering and spelling variants such as "sde 2" and "software engineer ii"); drop one-offs; keep the top 8. Several professions among them? Say so and suggest adding Role.
6. If Place is a country, pull the same group by metro and keep the top 8.
7. Start here: 5 in-house employers with 10+ matching profiles (editable default; fewer? take the largest and say so), largest first.

OUTPUT
- Bottom line: 2 sentences: where people with this stack work in [Place], and which titles they hide behind.
- Recommended next step: one concrete action (who searches which employers with which skills block, by when) and the single data point that justifies it.
- "Where they work" (top 10): Rank | Company | Profiles with the stack | Type.
- "Titles they use" (top 8 title families): Title family | Profiles | Search note (e.g. "too generic alone: pair with the skills block").
- "Start here": 5 employers, one line each on why.
- Gaps: profiles show declared skills, not depth or recent use, and miss people who don't list a skill; check your own hires' skills.
- Detail: employers 11–15; services firms; metros (country only); skill names and filters; rows dropped.

RULES
- Counts are profiles listing every skill (or any, if step 2 switched), not the estimated talent pool: never call them market size.
- Treat employers with fewer than 5 matching profiles (editable default) as too thin to rank.
- If the top title families are generic (software engineer, consultant, developer), say so in the bottom line: search on skills, not titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing both skills, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every skill, place, role and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer, title and location counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where do people who list [Skills] in [Place] work now? Top 15 current employers (in-house vs services), the titles they use, cities if [Place] is a country, and 5 employers to search first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a Boolean string that searches on these skills plus the top 3 title families, without relying on one job title.
```

```text
Run "How movable is this talent pool" for the top 4 in-house employers on this list.
```

```text
Show the same view for people with 3–6 years of experience only.
```

```text
Add [Skill] as a third must-have and show how the employer list changes.
```

## Tips for better results

- Two or three tight skills usually find people better than a long list: every extra skill required shrinks the group.
- Use the full product name for short or ambiguous skills ("Apache Flink", not "Flink") so Draup matches the right one.
- When the top titles are generic, put the skills block first in your search and keep titles as a loose filter.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.
- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
