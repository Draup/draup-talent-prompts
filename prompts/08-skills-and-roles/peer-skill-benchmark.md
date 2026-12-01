[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Benchmark peers' hiring for a skill set

> **For 2–3 peer companies, the share of their job postings asking for a skill set you choose (e.g. data and AI skills), this year against last, so you can see who is building that capability fastest and how far ahead or behind your own build is.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are making the case for a capability programme (data, AI, cloud, cyber) and need a peer benchmark, or a leader asks "are our peers hiring for this more than we are?". Use "Compare our role with rivals' postings" to compare one role's skills across companies, and "AI skills in non-tech job postings" to see AI terms across departments rather than companies. | L&D & Skills, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | Everyone | 4–6 min | Hiring demand, Roles & skills, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | fabrikambank.com, wingtipbank.com, humongousbank.com |
| `[Skill set]` | SQL, Python, Machine Learning, Artificial Intelligence, Data Engineering |
| `[Location]` | United Kingdom |
| `[Context]` | Optional: "Woodgrove Bank's board wants to know if our data-skills build is keeping pace" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my capability-benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2–3 peers by website, e.g. fabrikambank.com, wingtipbank.com, humongousbank.com; add your own company if Draup tracks it]
- Skill set: [3–5 skills, e.g. SQL, Python, Machine Learning, Artificial Intelligence, Data Engineering]
- Location: [country or city, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "Woodgrove Bank's board wants to know if our data-skills build is keeping pace"]

STEPS
1. Find each company by website. If the result is a subsidiary, a brand or a suggested near match, try the company name once and show what matched. A group can post under several entities (e.g. a group and its main domestic bank): include the main posting entities of the same group and say which. Resolve each skill to Draup's skill name and the location to Draup's name; say which names were used.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. For each window, pull postings per company in one comparison (all postings), then again filtered to postings naming any skill in the set. A posting counts once however many of the skills it names.
4. Merge each group's entities, then work out Skill-set share = skill-set postings ÷ all postings, per company and window. Change = Recent share minus Previous share, in percentage points.
5. Rank companies by Recent share. Give the peer median share and, if our company is included, our gap to the median and to the leader.

OUTPUT
- Bottom line: 2 sentences: who is building this capability fastest and what that means for our programme.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill-set demand by company": Company | Skill-set postings, recent | Share, recent | Share, previous | Change (points). Highest recent share first.
- "Volume context": each company's total postings in both windows and the % change, one line each.
- Gaps: a posting share shows hiring intent, not how many skilled people a company already has; a company that hired heavily last year can show a lower share now; check your own capability inventory and internal job postings.
- Detail: which entities were merged per company, and the raw counts behind every share.

RULES
- Compare shares, not raw counts: companies differ in size and total hiring.
- Under 300 total postings for a company in a window, call its share "directional" (editable default).
- Drop entities that share a name but are a different business (e.g. a venue or charity named after a sponsor).
- If one skill clearly drives most of a company's skill-set postings, say so: a broad skill such as SQL can mask a weak position in the rest of the set.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company postings carry no pay, and company headcount is not used here: shares come from postings only.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Companies] in [Location], show the share of each company's job postings asking for any of [Skill set], last 12 months vs the previous 12, with the change in points and who leads.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the leader, show the top 10 skills in its skill-set postings so we can see what drives its share.
```

```text
Rerun with only [Narrower skill set, e.g. Machine Learning, Artificial Intelligence] to separate AI from general data skills.
```

```text
Run "Compare our role with rivals' postings" for [Role] with the same companies.
```

```text
Turn this into a one-slide benchmark for our capability steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Keep the skill set tight (3–5 skills); a long list containing one very broad skill tends to flatten the differences between companies.
- Check the merged entities before reading the table: a group posting under two names can look half its real size if one entity is missed.
- Run the same set every six months: the change column is often more telling than the level.

## Related prompts

- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [AI skills in non-tech job postings](../../prompts/08-skills-and-roles/ai-in-non-tech.md): How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.
- [How a company's job mix is shifting](../../prompts/13-company-workforce/job-mix.md): Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
