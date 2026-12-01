[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare demand across several roles

> **Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning a multi-role hiring plan or a new team (for example SRE, DevOps and cloud engineers) and you need to know which roles are heating up and who competes for all of them. Use "Demand by specialty within a role" when the specialties sit inside one Draup role (e.g. ICU vs emergency nurses), "Is demand rising or falling?" for one role in depth with the industries behind the change, and "Demand for one role, city by city" to compare places instead of roles, and "Demand grid for my roles and cities" for several roles across several cities. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Site Reliability Engineer, DevOps Engineer, Cloud Engineer, Platform Engineer |
| `[Market]` | London |
| `[Context]` | Optional: we are building a 20-person platform team in London in 2027 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 related roles, e.g. Site Reliability Engineer, DevOps Engineer, Cloud Engineer, Platform Engineer]
- Market: [one city, metro or country, e.g. London]
- Context (optional): [e.g. "building a 20-person platform team in London in 2027"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Greater London, United Kingdom", or a full country name), using the nearest role where a title isn't a Draup role (e.g. platform engineer → "Software Platform Engineer"); say which you used. First pass: 4 roles (about 14 lookups with name checks); offer to continue.
2. Per role: monthly postings for the 24 most recent complete months, re-sorted by date; compute last 12 vs previous 12 months (growth %) and the latest 3 months vs the same 3 a year earlier.
3. Per role: the top 20 employers, last 12 months, job portals excluded. Drop job boards still listed, merge name variants and named sites of one employer, tag each as in-house, IT services or consulting, or staffing (check untagged names, flagging any far above their neighbours as possible variants). Keep the top in-house employer and the staffing share of cleaned postings.
4. Experience (up to 3 roles; with 4, only if I ask): per role, Draup's median minimum years and the share open to 0–2 years, last 12 months, ignoring values above 20.
5. Team-level competitors: employers in 2 or more roles' cleaned lists, with postings for each.
6. Verdict per role (editable defaults; first match wins): No base = under 30 postings in the previous 12 months; Cooling = growth 0%+ but latest quarter down over 10% on a year earlier; Recovering = growth below 0% but latest quarter up over 10%; Rising = above +5%; Falling = below −5%; otherwise Flat.

OUTPUT
- Bottom line: 2 sentences: which roles are heating up or cooling, which face most competition, and the order to open them in.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Roles compared": Role (Draup name) | Postings (last 12 months) | Growth vs prior 12 | Latest quarter vs a year earlier | Verdict. Sorted by postings.
- "Who you compete with": Role | Top in-house employer (postings) | Staffing share | Median years asked (share open to 0–2), or "not pulled".
- "Hiring across your roles": up to 5 step-5 employers and the roles they post for.
- Gaps: postings are advertised demand, not hires, and include staffing reposts; no time-to-fill or pay in postings. Check pool size, pay and your requisitions before setting targets.
- Detail: quarterly postings per role; cleaned employer lists.

RULES
- Under 300 postings in 12 months (editable default): thin, verdict directional, never ranked first.
- Missing measure (no prior-year base, experience data or in-house employer): "unknown"; never drop the role or rank it first on a gap.
- Employers within 10% of each other are a tie: name both. Never sum roles into one total.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare demand for up to 4 roles ([Roles]) in [Market]: postings last 12 months, growth vs prior 12, latest quarter vs a year earlier, verdict, median years asked, top in-house employer, and employers hiring across several roles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Is demand rising or falling?" for the role with the sharpest change and show which industries drove it.
```

```text
Add the median years asked and the share open to 0–2 years for every role.
```

```text
For our hardest role, run "Who is hiring this role most" and compare the team-level competitors' volumes.
```

```text
Turn this into a 120-word note for our hiring plan on which roles to open first and why.
```

## Tips for better results

- Pick roles that draw on the same people (for example SRE, DevOps and cloud engineers); the shared employers then show who you really compete with for the team.
- If a role you need isn't a Draup role, check the nearest role it used before reading the numbers; a broader or narrower role can change volumes a lot.
- In many cities the top posters for engineering roles are staffing firms; a high staffing share often means employers are struggling to fill the role directly.

## Related prompts

- [Demand by specialty within a role](../../prompts/06-hiring-demand/specialties.md): For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Find a specialty inside a broad role](../../prompts/07-recruiting-and-sourcing/specialty-pool.md): The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
