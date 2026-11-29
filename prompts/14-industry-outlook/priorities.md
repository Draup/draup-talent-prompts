[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Industry priorities and workforce impact

> **What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Preparing a CHRO strategy session, advising a business unit, or framing next year's workforce plan with an outside-in view. Use "People priorities of our industry's biggest employers" for dated HR priorities of named peers, "What a company's strategy means for talent" for one company, and "Industry shifts that change our plan" when the question is about demand for your critical roles. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Industry ecosystem, Hiring demand, Business context |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Hospitals & Healthcare Services |
| `[Functions to cover]` | IT and Healthcare Operations (Human Resources is always included) |
| `[Country for hiring check (optional)]` | United States of America |
| `[Context (optional)]` | we are Northwind Health, a 12-hospital group planning next year's workforce |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Hospitals & Healthcare Services]
- Functions to cover: [1–3 departments, e.g. IT and Healthcare Operations; Human Resources is always included]
- Country for hiring check (optional): [full country name, e.g. United States of America; default: global]
- Context (optional): [e.g. "we are Northwind Health, a 12-hospital group planning next year's workforce"]

STEPS
1. Resolve [Industry], the functions (Draup's department names, e.g. "IT", "Human Resources") and the country, and say which names were used. Use a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Pull Draup's priorities for [Industry]. Keep those whose category is Human Resources or one of [Functions to cover]; ignore any relevance flag. If a function has no category of its own, use the nearest and say so. If Draup has no priorities for the industry, say so, then pull the Human Resources and covered-function priorities of its 3 biggest in-house employers (newest first, with source month or quarter) and label them company priorities.
3. For each kept priority (up to 10): a one-line summary, the example companies Draup names, and its workforce implication (roles to grow, skills to build, or capacity and cost pressure).
4. Hiring check: pull job postings by department in [Industry] for the 12 most recent full months and the 12 before (job portals excluded; country if given); the department rows sum to the department-tagged total, which is the baseline here (not all industry postings). For Human Resources and each covered function: postings now, change on the year, and change relative to the industry total (percentage points).
5. Verdict per priority, checked in this order (editable defaults): "Backed by hiring" if its department's change beats the industry total by 3 points or more; "Not yet in hiring" if it trails by 3 points or more; "Neutral" otherwise. A priority about efficiency, automation or cost reduction is consistent with falling hiring: say so rather than calling it unbacked. Priorities in one department share its verdict; say so once.

OUTPUT
- Bottom line: 2 sentences: what this industry is prioritising that changes its workforce, and whether hiring is following.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Priorities and what they mean for our workforce": Priority | Category | Workforce implication | Hiring check. Up to 8 rows, HR first.
- "Department hiring": Department | Postings (last 12 months) | Change | vs industry (pts). Covered departments, Human Resources and the industry total.
- "Questions for our leaders": 3 questions that test our plan against these priorities.
- Gaps: industry priorities are Draup's synthesis of company statements and news, global and undated (company priorities, if used, are dated but cover 3 firms); postings show demand, not internal moves or reskilling; not every posting carries a department; check your own workforce plan and vacancy data.
- Detail: other categories' priority titles.

RULES
- Treat priorities as industry themes, not commitments; attribute one to a company only when Draup's description names it.
- Summarise; never quote priority descriptions at length.
- Round changes to one decimal before applying the 3-point verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every industry, department and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, department and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "change vs industry, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Industry priorities for [Industry] in HR and [Functions to cover], each turned into a workforce implication and checked against department hiring (last 12 months vs prior 12, relative to the industry). Three questions for our leaders.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the priorities for [Another function] and rerun the hiring check.
```

```text
For the priority marked "Backed by hiring", which roles and skills are growing fastest in that department's postings?
```

```text
Run "Industry talent snapshot" for this industry to see who is growing and shrinking.
```

```text
Turn the priorities table into a one-slide outside-in view for our board.
```

## Tips for better results

- Lead the conversation with the HR priorities your peers share: they are usually the easiest to benchmark and fund.
- A function cutting postings while its industry talks about transformation often means the work is being automated or outsourced; ask which.
- Pick functions where you have a decision to make next year; covering everything dilutes the answer.

## Related prompts

- [People priorities of our industry's biggest employers](../../prompts/14-industry-outlook/peer-priorities.md): The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.
- [What a company's strategy means for talent](../../prompts/09-workforce-planning/strategy-talent-impact.md): One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `ecosystem_get_vertical_key_priorities`, `talent_demand_top_business_function_v3`, `ecosystem_get_vertical_organization_top_employers`, `get_account_priorities_v3`

Status: **tested live**. Prompt id: `industry-priorities`.

</details>

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
