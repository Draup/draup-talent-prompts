[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Industry shifts that change our plan

> **The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before annual planning, a leadership offsite or a board talent update, when you need the outside view on your industry turned into plan changes. Use "Critical-role risk register" for a role-by-role risk score in one location, and "Which industries are hiring more" or "Layoff tracker for an industry or region" when you only need the market view without plan adjustments. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Industry ecosystem, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our industry]` | Automotive |
| `[Critical roles]` | Embedded Software Engineer |
| `[Region for news (optional)]` | Germany |
| `[Context (optional)]` | we are Fabrikam Manufacturing, a tier-1 supplier hiring in Germany and India |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our industry: [e.g. Automotive]
- Critical roles: [up to 3, e.g. Embedded Software Engineer]
- Region for news (optional): [a country or region, e.g. Germany; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, a tier-1 supplier hiring in Germany and India"]

STEPS
1. Resolve the industry and roles to Draup's exact names and say which were used.
2. For each role, pull job postings by industry for two explicit 12-month windows (the last 12 full months and the 12 before). Add up every industry, including unclassified, for the totals. Work out the role's overall growth, our industry's postings, share and growth, and the 3 industries gaining the most postings (outside rivals for the same talent).
3. Pull Draup's lists of companies in our industry with the fastest headcount growth and the fastest decline. Keep the top 8 of each; flag spin-offs, mergers, defunct names and implausible entries before reading a drop as cuts.
4. Pull layoff news in our industry for the last 90 days (narrowed to my region if given). Merge duplicate stories, keep items where the company is the actor, and note the job numbers as reported.
5. Turn the findings into 3–5 plan adjustments, each labelled tailwind or headwind, e.g. "talent released by a named company's cuts → targeted sourcing campaign", or "another industry's postings up sharply → expect pay pressure".

OUTPUT
- Bottom line: 2 sentences: whether the outside picture makes our plan easier or harder, and why.
- Recommended next step: one action (who, what, by when) and the data point that justifies it.
- "Demand shift for our roles": Industry | Postings, last 12 months | Previous 12 months | Change | Share now. Our industry plus the top 5 by postings.
- "Signals in our industry": Signal (growing, shrinking, layoff) | Company | Figure and date | Plan impact. Up to 8 rows.
- "Plan adjustments": 3–5 bullets, tailwind or headwind.
- Gaps: what Draup doesn't cover (your own attrition to these companies, union or works-council constraints, offer data).
- Detail: full industry table per role; the growing and shrinking lists.

RULES
- Unclassified postings are often the biggest bucket: include them in totals, never in the industry ranking.
- Call an industry a rising rival for the talent only if its postings grew 15% or more and it holds at least 5% of the role's postings (editable defaults).
- A layoff is a sourcing opportunity only if the story names functions or sites that match our roles; otherwise list it as context.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Industry shifts for [Our industry] and [Critical roles]: which industries take more of these roles' postings (this year vs last), who in our industry is growing or shrinking, 90-day layoffs, and 3–5 plan adjustments.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the biggest layoff in the list, which cities are affected and how large is the pool for our roles there?
```

```text
Which employers in the fastest-rising rival industry post most for our roles, and in which cities?
```

```text
Add the industry's stated priorities for Human Resources and for the function our critical roles sit in.
```

```text
Turn the plan adjustments into a one-slide outside-in view for the leadership offsite.
```

## Tips for better results

- Postings show demand, not hires; a fast-rising rival industry usually shows up in your offers and counter-offers a few months later.
- Industry growth lists lean towards small and mid-size firms, so the big names you know may not appear even when they are hiring.
- Pair this with your own exit data: if leavers are going to one of the rising industries, that's your headwind confirmed.

## Related prompts

- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [What a company's strategy means for talent](../../prompts/09-workforce-planning/strategy-talent-impact.md): One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `ecosystem_get_organization_increasing_workforce`, `ecosystem_get_organization_decreasing_workforce`, `build_news_filters_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `planning-industry-shifts`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
