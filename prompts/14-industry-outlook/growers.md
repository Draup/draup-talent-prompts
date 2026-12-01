[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Fastest-growing companies in an industry

> **The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach).**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want to know which companies will compete hardest for your people next year, or (agencies) which growing companies to approach. Use "Shrinking companies in an industry, and why" for the opposite list, and "Startups competing for talent in a city" for young companies in one place. | Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership, Recruiter & Sourcer | Everyone | 4–6 min | Industry ecosystem, Hiring demand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Aerospace & Defense |
| `[Role focus]` | Optional: Electrical Engineer |
| `[Country for postings]` | Optional: United States of America |
| `[Context]` | Optional: we are Fabrikam Manufacturing, losing engineers to defence-tech firms |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Aerospace & Defense]
- Role focus (optional): [a role you hire, e.g. Electrical Engineer]
- Country for postings (optional): [full country name, e.g. United States of America; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, losing engineers to defence-tech firms"]

STEPS
1. Resolve [Industry], [Role focus] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of companies with the fastest headcount growth in [Industry] (Draup-tracked workforce before and now; period not stated). Clean it with the rules below; list flagged rows.
3. Rank the rest by people added (current minus previous) and keep the top 10 (editable default).
4. Pull job postings for the latest 12 months for those 10 companies by name (country if given). Keep rows matching the company, merge variants of it and drop unrelated look-alikes.
5. Pull the top 20 job titles across the 5 companies with the most postings. Merge seniority and spelling variants and keep the top 8 roles.
6. If [Role focus] is given: pull the top 20 companies posting for that role within [Industry] (latest 12 months, job portals excluded, same country), keep 10 after removing staffing firms, and mark growers.
7. Tag each grower: in-house employer; supplier (IT services, consulting, contract research or manufacturing); or staffing.

OUTPUT
- Bottom line: 2 sentences: who is adding talent fastest, what they hire, and what it means for my retention or recruiting.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Growers that matter for talent": Company | Workforce previous -> current | People added | Postings (12 months, country if given) | Type. Top 10 by people added.
- "Roles they hire most": Role (variants merged) | Postings (12 months, top 5 growers combined). Top 8.
- "Who posts for [Role focus]" (only if given): top 5 with growers marked.
- For agencies: one line naming the 3 growers likeliest to buy recruiting help (fast growth, many postings).
- Gaps: no stated period for headcount change; workforce counts are people Draup tracks, not reported headcount; postings include reposts and multi-location ads.
- Detail: flagged rows with reasons; growers 11-20.

RULES
- Flag and leave out of the ranking any row with previous headcount under 100 or growth above 150% (editable defaults), and any division of a larger group that jumps sharply: usually a spin-off, reorganisation or re-tagging.
- Flag companies whose main business is outside [Industry].
- Never divide postings by headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Fastest-growing companies in [Industry], artefacts removed: people added, postings last 12 months, roles they hire most, and who posts for [Role focus]. Tag each as in-house employer, supplier or staffing firm.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Who we lose to and hire from" for our company and check whether any of these growers appear.
```

```text
For the top 3 growers, show the cities where they post most for [Role focus].
```

```text
Draft a two-paragraph retention briefing for our engineering leaders on these growers.
```

```text
Agencies: write a 90-word introduction email to the fastest-growing in-house employer, built only from these figures. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Rank by people added, not percentage: a firm going from 200 to 400 matters less to your pipeline than one adding 3,000.
- If a well-known name shows an implausible jump, it is often a reorganisation inside a group; check the news before treating it as a hiring surge.
- Add a Role focus to see which growers actually post for the people you employ.

## Related prompts

- [Shrinking companies in an industry, and why](../../prompts/14-industry-outlook/shrinkers.md): The companies in an industry whose workforce is falling, plus large employers announcing cuts, each with its likely cause (layoffs, sale of a business, merger, closure or unexplained) and a talent-release rating, so you can tell real talent supply from paper changes.
- [Startups competing for talent in a city](../../prompts/14-industry-outlook/startups.md): The young companies in an industry headquartered in your city, ranked by Draup's momentum score, with how much each is posting and the roles they hire for, so you know which startups will compete for your candidates and how to position against them.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
