[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How an industry's hiring mix is shifting

> **An industry's job postings by department and by type of work, this year against last, showing which parts of the workforce are gaining share, the roles growing fastest and, if you give your own mix, where yours differs from the industry's.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Benchmarking your hiring mix against your industry, shaping next year's workforce plan or job architecture, or explaining to finance why one function's hiring keeps rising. Use "Most in-demand roles in a market" for a place-first view, and "Industry priorities and workforce impact" for the reasons behind the shifts. | Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Semiconductor |
| `[Country]` | United States of America |
| `[Our hiring mix]` | Optional: last year: 55% engineering, 15% manufacturing, 10% sales and marketing, 20% other |
| `[Context]` | Optional: we are Fabrikam Manufacturing, adding a chip-packaging line next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Semiconductor]
- Country: [full country name, e.g. United States of America; or "worldwide"]
- Our hiring mix (optional): [shares by department, e.g. "last year: 55% engineering, 15% manufacturing, 10% sales and marketing, 20% other"]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, adding a chip-packaging line next year"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use only employers whose main industry is [Industry], as a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Departments: pull postings by department for the 12 most recent full months and the 12 before (job portals excluded). Shares are of postings tagged with a department; work out each department's share now, its share change (percentage points) and its raw change.
3. Types of work: pull postings by type of work (Draup's work areas, e.g. "Process Engineering", "Physical Design & Verification") for both windows, 20 per window; keep the top 12 and their change. A posting can sit in more than one work area, so compare changes and never add work areas up.
4. Roles: pull the top 40 job titles for both windows. Merge seniority and spelling variants into one role (e.g. "senior software engineer" into Software Engineer, noting the senior share) and drop titles with no role meaning (e.g. "executive", "officer"). Report the top 8 roles by postings and the 5 fastest-growing roles (base rule below); a role missing from the earlier top 40 gets "change not shown".
5. If [Our hiring mix] is given, map our named categories to Draup departments (leave "other" unmapped), show our share against the industry's and flag gaps of 10 points or more (editable default).

OUTPUT
- Bottom line: 2 sentences: where this industry's hiring is shifting and what that means for our mix.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Department mix": Department | Share now | Share change (pts) | Postings change. Top 8 by share.
- "Fastest-growing roles": Role (variants merged) | Postings (last 12 months) | Change vs prior 12. Top 5.
- "Our mix vs the industry" (only if given): Department | Ours | Industry | Gap (pts).
- Gaps: job titles have a long tail, so the top roles cover only part of all postings; not every posting carries a department; postings show demand, not internal moves or contractors; plant and shop-floor roles are advertised online less than office roles.
- Detail: types of work for both windows with change; top 8 roles by volume.

RULES
- Judge departments by share change, not raw change: total postings rise and fall with the market.
- Merge title variants before computing change; a title that switched spelling can fake growth.
- Give change only for roles and work areas with at least 100 postings in the earlier window (editable default); smaller ones get "small base".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and role to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, department and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of tagged postings, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Industry] hiring mix in [Country], last 12 months vs prior 12: department shares and share change, fastest-changing types of work, top growing roles (variants merged), and gaps against [Our hiring mix].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the fastest-growing role, run "Hiring demand snapshot for one role" in [Country].
```

```text
Repeat the department mix for [Second country] and show which shifts appear in both.
```

```text
Which employers drive the growth in the top-gaining department? Show the top 5.
```

```text
Write a short paragraph for our CFO explaining the industry's mix shift and our gap.
```

## Tips for better results

- Share change is the fairest comparison across years: when the whole market slows, every department can fall while the mix still shifts.
- Agree the mapping of your internal job families to Draup departments once, and reuse it every year.
- If one role dominates the growth, check whether a single large employer is behind it before acting.

## Related prompts

- [Industry priorities and workforce impact](../../prompts/14-industry-outlook/priorities.md): What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.
- [How a company's job mix is shifting](../../prompts/13-company-workforce/job-mix.md): Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.
- [Most in-demand roles in a market](../../prompts/06-hiring-demand/hot-roles.md): What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
