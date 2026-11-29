[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Quarterly talent review for my business unit

> **A fixed-layout quarterly talent pack for one business unit: the function's hires, exits and net by quarter and year, where its leavers went, external difficulty and pay for its 3 critical roles, who else is hiring them, a status per section and three asks for the BU leader.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter, before the HRBP's review with a business-unit or function leader. Use "Enterprise talent risk register" for the company-wide view for an audit or risk committee, "Quarterly centre report for leadership" when the unit is a site rather than a function, and "Talent flow for one function" for a one-off deep dive into a function's flows without the market and pay sections. | HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 6–10 min | Talent flow, Company workforce, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Business unit]` | Quality and Regulatory |
| `[Critical roles]` | Quality Engineer, Regulatory Affairs Specialist, Validation Engineer |
| `[Main country]` | United States of America |
| `[Industry peers (optional)]` | Boston Scientific, Stryker, Abbott Laboratories |
| `[Our pay (optional)]` | Quality Engineer USD 101,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my HR business partner preparing a business unit's quarterly talent review. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Business unit: [our name for the function, e.g. Quality and Regulatory]
- Critical roles: [up to 3, e.g. Quality Engineer, Regulatory Affairs Specialist, Validation Engineer]
- Main country: [e.g. United States of America]
- Industry peers (optional): [e.g. Boston Scientific, Stryker, Abbott Laboratories]
- Our pay (optional): [median base pay per role, e.g. Quality Engineer USD 101,000]
- Context (optional): [e.g. "reorganised in March"]

STEPS
1. Find our company by website; if the match isn't the company I meant, retry by name, show both and ask me.
2. List our 10 most common job families and search Draup's job-family names for the business unit's words; pick the 1–5 that match (an engineering unit usually spans several, e.g. software, embedded, systems, mechanical design), using Draup's exact family names (a misspelt or invented name returns zeros; none fits: ask me).
3. Monthly talent flow for those families, 24 months to the latest complete month (one lookup; main country unless global): hires, exits, net, tracked workforce. Sum by quarter (latest, previous, same quarter last year) and by 12 months (latest vs prior). Exit rate = 12-month exits ÷ average tracked workforce × 100.
4. Coverage: whole-company tracked people ÷ reported headcount.
5. Top 10 companies the function lost people to, latest 12 months. "Adjusted" exits leave out our subsidiaries, parent, former units and one-way bulk flows (a spike out, almost none back: usually a spin-off or transfer).
6. Resolve the roles; hiring difficulty (with drivers) and base pay for all in the country.
7. Top 15 employers posting for the roles in the country, last 12 months, job boards excluded, staffing, IT-services and outsourcing firms flagged; then ours, subsidiaries separate.
8. Status (editable defaults; first match wins):
   - Flow: under 30 exits in both 12-month windows = "Too few to rate"; adjusted net negative and exit rate up 10%+ (relative) = Red; either, or 12-month hires down 25%+ = Amber; else Green.
   - Each role: Very High difficulty or our pay 10%+ below market median = Red; High or 3–10% below = Amber; else Green. No pay: difficulty only; no difficulty: pay only; neither: Unknown, never Green.
   - Competition: largest named peer or in-house employer posts over twice our count = Red; more = Amber; else Green.

OUTPUT
- Bottom line: 2 sentences: the function's net talent position and the one worry for the BU leader.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Function scorecard": Measure | Latest quarter | Previous | Same quarter last year | 12 months vs prior. Rows: hires, exits, net; adjusted exits, adjusted net and exit rate (12 months only); status.
- "Critical roles": Role | Difficulty (0–10, band, driver) | Median base pay (local, USD, 10th–90th) | Our gap | Status.
- "Where our people went" (top 5, peers marked); "Who else is hiring" (top 5 in-house, then us).
- "Three asks": each tied to a Red or Amber line and the decision needed.
- Gaps: open reqs, time-to-fill, regretted attrition and real pay come from our systems.
- Detail: monthly flow, destinations, employers, coverage.

RULES
- Label quarters by months ("Jun–Aug 2026"); flow data lags about 3 months.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th = placeholder, never rated on.
- Postings: last 12 months; merge duplicate names.
- Talent flow counts job moves, not people: print the window. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Quarterly talent review for [Business unit] at [Our company]: hires, exits and net by quarter, where leavers went, difficulty and base pay for [Critical roles] in [Main country], who else is hiring, statuses and three asks.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which locations account for most of the function's exits over the last 12 months?
```

```text
For the Red critical role, show the employers posting most for it in [Main country] this year and last, and which are growing.
```

```text
Compare the function's hires and exits with the same job families at [Peer company] over the same 12 months.
```

```text
Turn the scorecard and the three asks into one slide for the BU leader's quarterly review.
```

## Tips for better results

- Agree the job families with the BU leader once and keep them fixed; changing them between quarters breaks the comparison.
- Add your own pay medians for the critical roles; without them the pay column shows only the market, not your position.
- A sudden spike of exits to one company in one month is often a spin-off or transfer, and a very quiet latest month may just be incomplete data; check both before they become an ask.
- Quarterly counts for one function are often small, so lead with the 12-month trend and use the quarter for colour.

## Related prompts

- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Quarterly centre report for leadership](../../prompts/17-executive-briefings/centre-quarterly-report.md): A fixed one-page quarterly report on a centre you already run: our tracked hires, exits and postings there against the same quarter last year, local market demand for the centre's roles, hiring difficulty and pay, new centres opening nearby, and a Green, Amber or Red call.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_workforce_trends_v3`, `get_account_details_v3`, `accounts_talent_flow_insights_companies_v3`, `search_talent_entities_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `exec-bu-quarterly-review`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
