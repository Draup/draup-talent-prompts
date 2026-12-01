[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which industries hire for a skill

> **Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Finding new talent pools and target employers outside your own industry, or showing leaders which sectors compete for a skill. Use "Who is hiring this role most" for a ranked employer list for one role, and "AI hiring in my industry or company" for AI skills specifically. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Skill (or role)]` | Kubernetes |
| `[Market]` | India |
| `[Context]` | Optional: we want to recruit Kubernetes talent from outside IT services |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill (or role): [e.g. Kubernetes; a role such as Cloud Engineer also works]
- Market: [one city, metro or country, e.g. India]
- Context (optional): [e.g. "we want to recruit Kubernetes talent from outside IT services"]

STEPS
1. Resolve [Skill] to Draup's exact skill name (or, if it is a role, Draup's exact role name, and filter by role instead) and [Market] to Draup's exact location (a metro, or a full country name). Say which names you used.
2. Pull the industry breakdown of postings for the 12 most recent complete months and for the 12 months before, job portals excluded. Sum every row, unassigned included, for each window's total. Give each industry's share of the latest total and its change on the year.
3. Pull the departments (business functions) behind those postings for the latest 12 months. Shares are of postings tagged with a department; say what share of all postings carries one.
4. Pick up to 3 industries to look inside (editable default): the largest industry other than IT Services, Professional Services and Product Engineering Services; the fastest-growing industry holding at least 1% of postings now (if none grew, the one that fell least, and say so); and one more of either kind. For each, pull the top 15 employers (latest 12 months, job portals excluded, limited to that industry). Merge duplicates, flag staffing firms and any employer that looks mis-filed in that industry, and keep the top 5.
5. Sense check: a skill name can match another meaning (e.g. a product name that is also an everyday phrase). If the departments or employers don't fit the skill, say so and rerun with the closest role instead.

OUTPUT
- Bottom line: 2 sentences: which industries drive demand for this skill and which are growing, and what that means for where I recruit.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Industries": Industry | Postings (last 12 months) | Share | Change vs prior 12 months. Top 10 by postings, with IT Services, Professional Services and Product Engineering Services marked "supplier"; give the unassigned share in a note under the table.
- "Departments asking for it": Department | Postings (last 12 months) | Share. Top 6.
- "Employers to look at": one line per chosen industry with its top 3 employers (postings, last 12 months).
- Gaps: industry is the employer's main industry, not the team's (a bank's in-house technology team counts as banking); Draup doesn't show hires or pay in postings.
- Detail: the full industry table for both windows.

RULES
- Show change only for industries with at least 100 postings in the earlier window (editable default); smaller ones get "small base".
- Call out the unassigned share if it is above 20% (editable default): industry figures then describe only part of the market.
- Supplier industries (IT services and consulting) deploy talent to clients; keep them separate when recommending employers to recruit from.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every skill, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which industries post most for [Skill (or role)] in [Market]? Postings by industry, last 12 months vs prior 12, with share and change; the departments asking for it; top employers in the 3 industries that matter most.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the fastest-growing industry, run "Who is hiring this role most" for the closest role to this skill.
```

```text
Which departments outside IT ask for this skill most, and what job titles do they use?
```

```text
Repeat this for the same skill in a second country and compare the industry mix.
```

```text
Write a short pitch for a hiring manager on why we should recruit this skill from these industries.
```

## Tips for better results

- Industries just behind the leaders, growing fast, are often the best hunting grounds: the talent is there and fewer recruiters are looking.
- If the top employers or departments look odd for the skill, the name may match a different meaning; rerun with a role, which is narrower.
- A large unassigned share is normal; read the industry split as the known part of the market, not all of it.

## Related prompts

- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.
- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
