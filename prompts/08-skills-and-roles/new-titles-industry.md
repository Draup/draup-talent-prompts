[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# New job titles in our industry

> **The job titles that are new or rising fast in your industry's postings (and the ones fading), checked against the industry's own hiring trend, with one-employer spikes and simple renames flagged, so your job catalogue can add roles before hiring managers ask.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You maintain a job catalogue or job architecture and want early warning of roles your industry is starting to hire for. Use "Map a company's roles and skills" to see one named company's role structure, and "Rising and fading skills for a role" when the question is how one existing role's skills are changing. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Location]` | United Kingdom |
| `[Function]` | Optional: IT |
| `[Context]` | Optional: "Contoso Retail is refreshing its job catalogue for next year" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Location: [country or city, e.g. United Kingdom; default: global]
- Function (optional): [one department, e.g. IT, Finance & Accounting or Human Resources; default: all functions]
- Context (optional): [e.g. "Contoso Retail is refreshing its job catalogue for next year"]

STEPS
1. Resolve the industry, location and function to Draup's exact names; say which were used.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. Pull total postings for the industry (and function) in the location for each window, job boards left out, and give the % change: this is the industry's own trend.
4. Pull the top 150 job titles in postings for each window with identical filters. Work on the Recent top 60.
5. Before classifying, merge spelling variants only where the work is the same; keep seniority levels separate. Say what you merged.
6. Classify (editable defaults): New = in the Recent top 60 with 20+ postings and not in the Previous top 150; Rising = 30+ Recent postings and a change at least 50 points above the industry's change; Fading = 30+ Previous postings and a change at least 30 points below the industry's change.
7. For up to 4 New or Rising titles (largest first), pull the top hiring companies in the Recent window. If one employer holds over half of the top 10 employers' combined postings in that view, label it "one employer", not a market trend.
8. Flag renames: a New title whose close synonym faded at the same time (e.g. "helpdesk analyst" giving way to "service desk analyst") is a relabel, not new work.

OUTPUT
- Bottom line: 2 sentences: the clearest new or rising role family and what it means for our job catalogue.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "New and rising titles": Title | Recent postings | Previous postings | Change | Note (one employer, rename or market). Up to 10 rows, New first.
- "Fading titles": up to 6, one line each with both counts and the change.
- "For our catalogue": 3 bullets (add, watch, merge or retire), labelled as your judgement.
- Gaps: titles are Draup's normalised posting titles, not roles in your architecture; check your catalogue and recent hiring-manager requests.
- Detail: both top-60 lists with counts, plus merges.

RULES
- Read every change against the industry's change in step 3.
- "New" means new to this industry's top list in this location, not new to the market.
- Companies whose main industry is this one can run other businesses (e.g. an insurer that also runs repair or care services). If those titles crowd the list, say so and offer to rerun with a function filter.
- A title missing from one window's top 150 is "below top 150", never zero. List titles with 100+ Previous postings now below the Recent top 150 as "dropped out", apart from Fading. If nothing is New, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Industry] in [Location] (optionally one [Function]), compare job titles in postings, last 12 months vs the previous 12: new, rising and fading titles against the industry's own trend, flagging one-employer spikes and renames.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Define a role from market data" for the top new title so we can add it to our catalogue.
```

```text
Rerun this for the [Second function] function only.
```

```text
Which skills do postings for [New title] ask for most? Show the top 15 with share of postings.
```

```text
Turn the catalogue bullets into a one-page note for our job-architecture council. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A function filter (IT, Finance, HR) usually gives a much cleaner list than the whole industry, which mixes frontline and corporate roles.
- One-employer spikes are worth knowing about, since they show where a rival is building, but they are not yet a market role for your catalogue.
- Country-level runs tend to be steadier than city runs for title trends; use a city only when it has thousands of postings for the industry.

## Related prompts

- [Map a company's roles and skills](../../prompts/08-skills-and-roles/company-architecture.md): A company's job architecture as its postings show it: hiring by function, the main roles in each function with their skills, tools and titles, and the skills it is ramping up or winding down.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
