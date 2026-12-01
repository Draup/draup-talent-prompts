[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Target companies to source from

> **The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a new req and need to know which companies to search first. Use "Feeder companies behind a role" instead when you want the employers that trained today's people (one step back), "Who is hiring this role most" when you care about who competes with you for the same candidates, and "Where people with a skill stack work" when the job title is too generic to search on. Use "Industry peers hiring my role, by hub" when you recruit within one industry (e.g. fintech) and want your industry peers and recruit-from industries per city, since this list cannot be filtered by industry. Use "Find a specialty inside a broad role" when the job is a specialty Draup files under a broader role (e.g. ICU nurse under Registered Nurse). | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Everyone | 2–4 min | Talent pool profiles, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[City]` | Hyderabad |
| `[Experience band]` | Optional: 5–10 years |
| `[Exclude]` | Optional: Northwind Health and its sister companies |
| `[Context]` | Optional: we can't hire from our top 3 clients |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Data Engineer]
- City: [metro area, e.g. Hyderabad]
- Experience band (optional): [total years, e.g. 5–10; default: all]
- Exclude (optional): [your own company, sister companies or no-hire clients, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "we can't hire from our top 3 clients"]

STEPS
1. Resolve Role, City and every excluded company to Draup's exact names and say which names were used.
2. Pull the current employers of people in Draup's talent-pool profiles who hold [Role] in [City], with the experience band if given. Work with the top 30: merge variants and duplicate entries for one company; drop "self-employed", "confidential", freelance and junk rows and excluded companies.
3. Classify each of the top 15: in-house (hires for itself), IT services or consulting, or staffing/RPO. Check Draup's company profile for up to 5 you can't place; write "unclear" rather than guess. Flag likely mix-ups with a similarly named company (e.g. a small firm based abroad with many local profiles) and leave them out of the ranking.
4. Pull the companies posting [Role] in [City] in the last 12 months (top 25, job boards excluded; drop staffing firms and aggregators that slip through). Mark each of the top 15 employers "hiring now" with its posting count, or "not in top 25 posters".
5. Build a "Start here" list of 5: in-house employers with 30+ matching profiles (editable default; fewer than 5? take the largest in-house employers and say so), largest first, with "not hiring now" ahead of "hiring now" when their profile counts are within 20% of each other (editable default: they compete with you for the same people). Group parent and subsidiary brands of one group.

OUTPUT
- Bottom line: 2 sentences: where [Role] talent in [City] is concentrated, and the best place to start.
- Recommended next step: one concrete action (who searches which 3 companies, by when) and the single data point that justifies it.
- "Where they work now" (top 10): Rank | Company | Matching profiles | Type | Hiring now? (postings, last 12 months).
- "Start here": 5 targets, one line each on why.
- Gaps: what Draup doesn't show (subsidiaries counted separately, thin coverage of small private firms) and what to check internally (your ATS history, where past hires came from).
- Detail: rows 11–15; services firms as their own list; filters and exclusions applied.

RULES
- Show counts, not shares: profile counts and posting counts are different measures, so never add, divide or rank them together.
- Treat employers with fewer than 10 matching profiles (editable default) as too thin to rank.
- If IT-services and consulting firms fill most of the top 10, say so in the bottom line and still name the largest in-house employers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 15 current employers of [Role] people in [City] from Draup profiles, split in-house vs IT services, flagged if also posting the role (last 12 months), plus 5 companies to source from first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "How movable is this talent pool" for the top 4 in-house employers on this list.
```

```text
Show the same list for people with 3–6 years of experience only.
```

```text
Which of these companies have announced job cuts in the last 90 days?
```

```text
Build a Boolean string that targets people at the five Start here companies.
```

## Tips for better results

- Add your own company and close partners to Exclude so they don't crowd the list.
- In cities dominated by IT-services firms, in-house employers often give the closest fit while services firms give volume.
- Use an experience band when the req is clearly junior or senior: the employer mix often changes a lot.

## Related prompts

- [Feeder companies behind a role](../../prompts/07-recruiting-and-sourcing/feeder-companies.md): The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- [Where people with a skill stack work](../../prompts/07-recruiting-and-sourcing/skill-stack-employers.md): Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
