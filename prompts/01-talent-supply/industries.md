[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which industries hold the talent

> **The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want to widen sourcing beyond your own industry, or understand who you really compete with for a role. Use "Profile the talent pool" instead when you need employer-by-employer counts for the role itself, and "Talent with our industry experience" when you only need how many people already work in your industry, place by place. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Supply Chain Analyst |
| `[Place]` | Chicago |
| `[My industry]` | Optional: retail |
| `[Context]` | Optional: we keep losing finalists to consumer-goods companies |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Supply Chain Analyst]
- Place: [city, metro area or country, e.g. Chicago]
- My industry (optional): [e.g. retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we keep losing finalists to consumer-goods companies"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Chicago → Greater Chicago Area, United States).
2. Pull Draup's industry mix for the role in the place: each industry's talent share and estimate, Draup's confidence rating and below-threshold flags.
3. Pull job postings for the role in the place, last 12 months, split by the hiring company's industry, leaving out job portals. Include the unclassified bucket in the total; compute each industry's share of classified postings and say what share was unclassified.
4. Match industries across the two lists (names differ only in capitalisation) and give each a verdict.
5. For the top 2 recruit-from industries (if fewer qualify, the highest talent-to-postings ratios, and say so), pull Draup's biggest employers in that industry in the place (Draup-tracked local workforce, all roles). Keep the top 8; drop universities, defunct or merged companies and duplicates, and flag parent and subsidiary listed separately.

OUTPUT
- Bottom line: 2 sentences: where the talent works, which industries to recruit from, and who I really compete with.
- Recommended next step: one concrete action (who builds a target list from which industry, by when) and the single number that justifies it.
- "Where the talent works vs who is hiring": Industry | Talent share | Talent | Postings share | Verdict. Top 10 by talent share.
- "Companies to recruit from": Industry | Top employers with Draup-tracked local workforce (all roles). Two lines.
- Gaps: what Draup doesn't have (each employer's count for this role, who is open to move, pay by industry; talent shares partly reflect postings, so gaps look smaller than they are) and what to check internally (where past hires and finalists came from).
- Detail: full industry list, the unclassified postings share, and the industry-mix confidence.

RULES
- Recruit-from pool: re-based talent share at least 1.3× its postings share and at least 5% of the re-based talent. Contested: postings share at least 1.3× its talent share. Otherwise balanced (editable defaults). Call ratios within 0.1 of a cut-off borderline; mark a recruit-from industry Draup flags below its threshold "small sample".
- Set IT services, professional services, product engineering services and staffing apart: they hire for clients. Leave these rows out of both the talent shares and the postings shares (re-base each to 100%) before giving the other industries verdicts.
- If My industry is set, show its row even outside the top 10 and say what share of all classified talent sits outside it (how much wider the pool gets).
- Employer lists count each company's whole local workforce: present them as places to look, never as counts of the role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of talent, Draup estimate"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say so, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Industry talent figures are Draup's modelled estimates with no range or growth figure; say so.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Separate IT-services and consulting employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], which industries hold the talent and which post the jobs? Compare Draup's industry talent share with 12-month postings share, flag recruit-from and contested industries, and list top local employers in the best two.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a target-company list from the top recruit-from industry, with one pitch angle for each company.
```

```text
Which employers in these industries are growing or shrinking their workforce?
```

```text
Repeat this for [City 2] and show where the industry mix differs.
```

```text
How many of these people work outside [My industry], and what skills do they bring that ours lack?
```

## Tips for better results

- Industries that hold plenty of the talent but post few jobs are often the easiest places to recruit from.
- IT services and consulting firms often top the postings because they hire for clients; treat them as a separate competitor group.
- The employer lists show where to look; size the role at each company with your own sourcing tools before you commit a campaign.

## Related prompts

- [Talent with our industry experience](../../prompts/01-talent-supply/industry-experience.md): For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
