[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Roles to exempt from a hiring freeze

> **An Exempt, Exempt critical vacancies only or Pause call for up to 6 roles under a hiring freeze, based on how much market demand presses on each talent pool, hiring difficulty and the postings trend, with the in-house employers that would take the candidates and the base-pay cost of the exemptions.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When the executive committee announces a hiring freeze or cost programme and HR must say which roles cannot wait without becoming much harder to refill later. Use "Grow, hold or reshape our roles" for the structural, annual decision on which roles to keep backfilling, and "Critical-role risk register" for a full risk score per role with your own bench and attrition. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles under the freeze]` | Actuarial Analyst, Claims Adjuster, Data Scientist, Customer Service Representative |
| `[Location]` | United States of America |
| `[Our open roles (optional)]` | Actuarial Analyst 12, Claims Adjuster 40 |
| `[Context (optional)]` | six-month external freeze from January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce planner advising the executive committee on a hiring freeze. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles under the freeze: [up to 6, e.g. Actuarial Analyst, Claims Adjuster, Data Scientist, Customer Service Representative]
- Location: [one country or city, e.g. United States of America]
- Our open roles (optional): [requisitions per role, e.g. "Actuarial Analyst 12, Claims Adjuster 40"]
- Context (optional): [e.g. "six-month external freeze from January"]

STEPS
1. Resolve the roles and location; a common title may not be a Draup role: use the nearest and say so. More than 6 roles: do 6, offer the rest.
2. One lookup: talent size (95% range, projected supply growth per year).
3. One lookup: hiring difficulty in the location, with band and top two drivers.
4. Per role, monthly postings in the location, 24 latest complete months, re-sorted by date (missing month = zero). Change = latest 12 months vs the 12 before. "Cooling now" = the role's latest-3-months change vs a year earlier is 15 points or more below the market's change over the same months. Under 30 postings in either window: trend "unknown".
5. One lookup: monthly postings for all jobs in the location over the same 24 months (the market baseline); work out its 12-month change and its latest-3-months change the same way. Market pressure = postings in the latest 12 months ÷ talent size; show both numbers.
6. One lookup: median base pay, 10th–90th percentile, confidence, salary count; with open roles, their annual base cost at the median.
7. For each role you call Exempt, one lookup: top 20 employers posting for it in the location, last 12 months, without job boards or staffing firms. Name up to 5 of the biggest in-house hirers (consultancies listed apart); if fewer than 5 remain after removing job boards and staffing firms, say so and give the staffing firms' share of the top 20's postings. Flag any firm with over 20% of postings (bulk posting inflates pressure). First pass: at most 2 Exempt roles.
8. Call each role (editable defaults; first match wins):
   - Unknown: two or more measures missing.
   - Exempt: pressure 0.5+ and (difficulty High or Very High, or a 12-month postings change 10+ points above the market's), and not Cooling now.
   - Pause: pressure under 0.3, or a 12-month postings change 5+ points below the market's, unless difficulty is Very High.
   - Exempt critical vacancies only: everything else.
   If my open roles for a role exceed 2% of its talent size, raise it one step and say so.

OUTPUT
- Bottom line: 2 sentences: which roles to exempt, which can pause, and the exemptions' base cost.
- Recommended next step: who decides what, by when, and the number behind it.
- "Freeze calls": Role | Pressure (postings ÷ pool) | Difficulty (0–10, band) | Postings change, 12 months, vs market (Cooling now?) | Call. Exempt first.
- "Why it can't wait": per Exempt role, the number that makes refilling slow and the in-house employers competing for candidates.
- "Cost of exemptions" (with open roles): Role | Open roles | Median base pay (local, USD) | Annual base cost.
- Gaps: vacancy cost, time to fill, minimum staffing rules and internal mobility aren't in Draup; check them internally. A market-wide fall in postings can reflect the economy or changes in Draup's posting sources, so read each role's trend against the market line. A market-wide fall in postings can reflect the economy or changes in Draup's posting sources, so read each role's trend against the market line.
- Detail: size ranges, pay ranges, quarterly postings, top employers.

RULES
- Difficulty scores within 0.3 are a tie: never rank on them; let pressure and trend decide.
- A call rates how hard the role is to refill after the freeze, never the people in it; business criticality is my call.
- Pay on under 30 salaries, Low confidence, or a 10th percentile equal to the 90th is indicative only: show it, don't cost on it.
- A missing measure is "unknown", never low pressure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Say which Draup names were used. A role missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup"; never fill gaps from memory or outside sources; if a step comes back empty or odd, say so and try one fallback.
- Talent size is Draup's modelled estimate with a 95% range; growth is projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Job postings: leave out job boards, flag staffing firms, merge duplicate names.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Location], compare 12 months of postings with each talent pool, hiring difficulty and the postings trend against the whole market, and call each role Exempt, Exempt critical vacancies only or Pause, with the exemptions' base-pay cost.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For every Exempt role, run "Build, buy or borrow a capability" so the exemption comes with a cheaper route where one exists.
```

```text
Re-run the calls for [Second location] and show which roles change call.
```

```text
For the Pause roles, show the monthly postings trend for the last 24 months so we can set a date to review the freeze.
```

```text
Turn the freeze calls into one slide for the executive committee, with the exemptions and their cost as the ask.
```

## Tips for better results

- Run it before the freeze list is fixed: an exemption argued with market data in week one is easier than a reversal three months later.
- Large countries often give similar difficulty scores across roles; market pressure and the trend usually separate them better.
- Pair each Exempt call with your own time to fill and vacancy cost; the market shows how hard refilling will be, only your data shows what waiting costs.
- Revisit Pause calls monthly: a role that turns Cooling now into rising postings may need to come off the freeze list.

## Related prompts

- [Grow, hold or reshape our roles](../../prompts/09-workforce-planning/grow-hold-reshape.md): A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's digitisation label and base pay, with what to do about each role's backfills next year.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [Workforce reduction brief for the board](../../prompts/17-executive-briefings/reduction-board-brief.md): A board brief for a planned reduction: how easily the local job market can absorb each affected role (postings, share, employers hiring, pay), how peers handled recent reductions as reported, your employer-brand exposure, and the conditions the board should set.
- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_visualize_job_post_ym`, `get_base_pay_compare_roles_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `planning-freeze-exemptions`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
