[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Grow, hold or reshape our roles

> **A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's digitisation label and base pay, with what to do about each role's backfills next year.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At annual planning, when leaders ask which roles to keep backfilling, which to grow and which to redesign rather than replace. Use "Vet a backfill or new-hire request" for a single vacancy this week, "Automation exposure for a role mix" when you only need the automation picture, and "Map our shift to future roles" once you know which roles shrink and need a reskilling plan. | Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Hiring demand, Talent supply, Pay & rewards, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Current roles]` | Accounts Payable Administrator, Customer Service Representative, Data Analyst, Store Manager |
| `[Location]` | Minneapolis |
| `[Context (optional)]` | deciding which roles to stop backfilling in 2027; 35 in accounts payable, 120 in customer service |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current roles: [up to 4 in the first pass, e.g. Accounts Payable Administrator, Customer Service Representative, Data Analyst, Store Manager]
- Location: [one city or country, e.g. Minneapolis]
- Context (optional): [e.g. "deciding which roles to stop backfilling in 2027; 35 in accounts payable, 120 in customer service"]

STEPS
1. Resolve every role and the location; a common title may not be a Draup role: use the nearest and say so. First pass: 4 roles; offer the rest.
2. One lookup for all roles: talent size (95% range, projected growth per year). One lookup: base pay (median, 10th–90th percentile, confidence, salaries).
3. Per role, monthly job postings in the location for the 24 most recent complete months. Months arrive sorted by count: re-sort by date; a missing month is zero. Change = latest 12 months vs the 12 before. If the latest 12 months are under 5% of talent size, retry once by the role's common job titles, say which count you used and mark it "by title" (titles can pull in neighbouring roles). Under 30 postings in either window = trend "unknown".
4. Per role, Draup's digitisation label (label only, matched ignoring capitals; missing = "not labelled"). Labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated.
5. Call each role (editable defaults; first match wins):
   - Unknown: trend unknown and not labelled.
   - Reshape: postings down 10% or more and labelled "Digitally Disrupted" or "Highly Automated".
   - Watch: postings down 10% or more, or labelled "Digitally Disrupted" or "Highly Automated", or trend unknown.
   - Grow: postings up 10% or more.
   - Hold: everything else.
6. Backfill stance: Grow = keep hiring, build a pipeline; Hold = backfill like for like; Watch = backfill with approval, review in 6 months; Reshape = pause automatic backfill, redesign or redeploy the work; Unknown = check internal data first.

OUTPUT
- Bottom line: 2 sentences: which roles to grow and which to redesign, and why.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Role calls": Role | Postings, last 12 months (change) | Digitisation label | Growth/yr (projected) | Call. Reshape and Watch first.
- "Backfill stance": Role | Stance for next year | Why (one number).
- Gaps: your attrition, automation roadmap, consultation obligations.
- Detail: per role: talent size range, median base pay (10th–90th percentile, local, USD, confidence, salaries), postings by quarter.

RULES
- A call is about the role, never the people in it; Reshape means review the work, not a redundancy decision.
- Projected supply growth of 3%+ a year (editable) on a Hold or Watch role: say backfills should get easier; below 0%: harder; no growth figure: write "not given" and draw no conclusion.
- A "by title" trend may support a call, but say so beside it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings are counted by posting month; state the two 12-month windows you compare and call postings demand, not hires. Growth = the latest 12 months vs the previous 12.
- Take a role's automation label as a label, never as a ranking number.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Current roles] in [Location], compare 24 months of job postings, projected supply growth, Draup's digitisation label and base pay, call each role Grow, Hold, Watch or Reshape, and say how to handle next year's backfills.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For every Reshape or Watch role, find the two nearest growing roles and run "Map our shift to future roles" for them.
```

```text
Compare each role's postings change with the change in all job postings in [Location] over the same two windows, so we can tell a role trend from a market trend.
```

```text
Run the same calls for our next four roles: [Roles].
```

```text
Turn the role calls into a one-page note for the CHRO with the backfill stance for each role.
```

## Tips for better results

- Run it on roles with many incumbents first: a change in backfill stance there moves the plan most.
- Draup often splits a broad job into several specific roles; if a pool looks small, add the sibling roles before you read the trend.
- Treat a Reshape call as the start of a role-design conversation with the business, not the end of one.

## Related prompts

- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [Automation exposure for a role mix](../../prompts/08-skills-and-roles/automation-labels.md): Your role mix grouped by Draup's automation label, with each role's two-year posting trend in your market, so you can see which exposed roles are already losing demand and where to start reskilling.
- [Grow or shrink each of our sites](../../prompts/04-location-strategy/grow-or-shrink.md): A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_job_post_ym`, `role_description_v3`

Status: **tested live**. Prompt id: `planning-grow-hold-reshape`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
