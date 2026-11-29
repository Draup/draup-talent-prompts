[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Early-careers brief for leadership

> **A one-page brief for a budget or planning meeting: whether entry-level demand for a role is gaining or losing ground, who competes for juniors, what juniors cost and where the pipeline comes from, with keep, grow or cut options.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You must defend, grow or cut a graduate programme in front of leadership and need one page, not an analysis. Use "Who is hiring entry-level talent" instead for the full demand analysis behind it, and "Board brief on a talent market" for a market brief that is not about early careers. | DEI & Early Careers, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Hiring demand, Pay & rewards, Universities & graduates |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | United States of America |
| `[Our programme (optional)]` | 30 graduates a year from 6 campuses |
| `[Decision needed (optional)]` | keep, grow or cut next year's intake |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers strategy lead preparing a leadership paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the main graduate role, e.g. Data Analyst]
- Place: [a country or metro area, e.g. United States of America]
- Our programme (optional): [e.g. "30 graduates a year from 6 campuses"]
- Decision needed (optional): [e.g. "keep, grow or cut next year's intake"]

STEPS
1. Resolve Role and Place to Draup's exact names and look up the role's job family; say which were used.
2. Demand: the role's postings in the place in the last 12 complete months and the 12 before (explicit dates), for 0–2 years required and for all levels (sum the industry breakdown, including no industry). Work out the entry-level share and both growth rates.
3. Competition: top 15 employers of entry-level postings, latest window, leaving out job portals; drop boards and staffing firms (flag likely ones by name), label IT-services, consulting and engineering-services firms, show group totals where several units of one group appear, keep 5.
4. Cost: all-experience base pay (median, 10th–90th, confidence, reported salaries) and the modelled 0–2-year median.
5. Pipeline: top 5 majors by graduates in fields linked to the job family; for a metro area, also the top 5 universities.
6. Momentum (editable defaults; first match wins): "Too thin to call" if the latest window has under 50 entry-level postings; "Juniors gaining ground" if entry-level growth is 5+ points above all-level growth; "Juniors losing ground" if 5+ points below; "In line with the market" otherwise. Only the earlier window under 50: mark "small base".

OUTPUT
- Bottom line: 2 sentences: the early-careers market for this role and what it means for the decision.
- Recommended next step: one decision to ask for (who decides, by when) and the number behind it.
- "Early-careers scorecard": Measure | Latest 12 months | Previous 12 months | Change | Read. Rows: entry-level postings; all postings; entry-level share; momentum; junior median pay (latest only); top entry-level hirer.
- "Three things leadership should know": demand, competition, cost and pipeline, each with its number.
- "Options": keep, grow or cut, each with its trade-off. Lead with Keep for "Losing ground" or "In line", with Grow for "Gaining ground" only if Context confirms the work, else Keep.
- Gaps: postings are not hires; no acceptance or retention data. Add your own.
- Detail: hirers, pay range, majors, universities.

RULES
- Entry-level share counts only postings stating 0–2 years: call it "at least X%".
- Junior pay is "indicative" if confidence is Low or under 30 salaries are reported; within 2% of the all-experience 10th percentile (editable default), say it sits at the floor.
- Never recommend growth on a "Too thin to call" verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a one-page early-careers brief for [Role] in [Place]: entry-level demand trend, top junior hirers, junior pay and graduate pipeline, with keep, grow or cut options for [Decision needed].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn this into three slides: scorecard, competition, options.
```

```text
Add a second role and show both side by side.
```

```text
List the questions leadership is likely to ask and the number that answers each.
```

```text
Rerun the brief for the metro area where most of our graduates join, with the top universities.
```

## Tips for better results

- Leaders often ask what juniors cost against experienced hires; keep the all-experience median beside the junior figure.
- A falling entry-level share while total demand holds often means employers are hiring experienced people instead, which can make graduates easier to attract.
- Pair the brief with your own acceptance and first-year retention rates; Draup does not have them.

## Related prompts

- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`, `get_academia_visualize_top_majors`, `get_academia_visualize_top_universities`

Status: **tested live**. Prompt id: `campus-leadership-brief`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
