[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay brief for the remuneration committee

> **A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a remuneration or people committee that must approve pay moves for critical roles. Use "Audit our pay ranges against market" for the full working review of up to 10 ranges, and "Check staff pay against market" when the question is individual employees' pay rather than roles. | CHRO & HR Leadership, Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Critical roles]` | Actuarial Analyst, Underwriter, Cyber Security Analyst, Data Scientist, Claims Adjuster |
| `[Locations]` | Toronto, Montreal |
| `[Our pay]` | Actuarial Analyst, Toronto: CAD 78,000 range midpoint, 40 staff |
| `[Context]` | Optional: market-adjustment budget is 1.5% of base payroll |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards adviser writing a paper for the remuneration committee. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Critical roles: [up to 5, e.g. Actuarial Analyst, Underwriter, Cyber Security Analyst, Data Scientist, Claims Adjuster]
- Locations: [1–2 cities or countries, e.g. Toronto, Montreal]
- Our pay: [per role and location: range midpoint or median base pay, and headcount, e.g. "Actuarial Analyst, Toronto: CAD 78,000 range midpoint, 40 staff"]
- Context (optional): [e.g. "market-adjustment budget is 1.5% of base payroll"]

STEPS
1. Resolve roles and locations to Draup's exact names. If a role is broad (its Draup description spans sectors, e.g. underwriting for both insurance and mortgage lending), use the specialised Draup role that matches ours (e.g. Property Underwriter, Commercial Underwriter) and say so, provided it rests on 30+ salaries; keep the broad role in Detail for reference.
2. Per location, one lookup for all roles: median base pay, 10th and 90th percentile, confidence, reported salaries, date updated, exchange rate.
3. Per location, one lookup for all roles: hiring difficulty with its top driver.
4. For each role and location: our pay as a percentage of the market median, and where it sits against the 10th and 90th percentile.
5. Position (editable defaults), in this order, first match wins: "Market unclear" if the market figure is indicative, a placeholder, or far out of line with the role's other location or more senior roles; "Not given" if I gave no pay; "Below range" if under the 10th percentile; "Lag" if under 95% of the median; "Lead" if over 105%; otherwise "Match".
6. Priority, in this order: "Fix first" if Below range (any difficulty) or Lag at High or Very High difficulty; "Watch" if Lag at Moderate or Low; otherwise "No action".
7. Cost to close for Fix-first roles: (market median − our pay) × headcount, per year, local and USD; total it, and as a share of any budget I gave.

OUTPUT
- Bottom line: 2 sentences: how our pay for critical roles sits against market and what the recommended fix costs.
- Recommended next step: the decision to request, as one sentence starting "We ask the committee to…", with the annual cost.
- "Position against market": Role (location) | Our pay as % of median | Position | Difficulty (0–10, band) | Priority. Fix-first rows first.
- "Cost to close": Role | Headcount | Annual cost (local; USD), with a total row.
- "What the committee should know": 3 bullets: fact → implication.
- Gaps: bonus, equity, benefits, allowances, pay compression and internal equity are not in Draup; check them internally.
- Detail: Role | Location | Market median (local; USD) | 10th–90th percentile | Confidence (salaries; date updated).

RULES
- Say whether I gave range midpoints or actual median pay; both are compared with the market median.
- Never recommend moving above the market's 90th percentile; if closing a gap needs that, say the role needs a non-pay answer (scope, location, sourcing).
- Cost is annual base pay only: no on-costs, bonus or equity.
- Percentage gaps, not currency gaps, decide positions, so roles and locations compare fairly.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Remuneration-committee brief: our base pay for [Critical roles] in [Locations] against Draup's median and 10th–90th percentile, Lag/Match/Lead, hiring difficulty, annual cost to fix hard-to-hire laggards, and the decision to request.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the cost if we moved every Lag role to 100% of the median, not only the Fix-first roles.
```

```text
For the Fix-first roles, compare the cost of moving to the median with moving halfway between the median and the 90th percentile.
```

```text
Add [Location] and show whether any role would be cheaper to grow there instead of paying up here.
```

```text
Draft the one-page committee paper text from this brief. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give range midpoints and actual median pay separately if you have both; committees often ask which one lags.
- Hard-to-hire roles that lag the market are usually where a modest fix buys the most; lead with them.
- Bring your own offer-decline and regretted-attrition data for the Fix-first roles; it turns a market gap into a business case.
- Base pay only: not bonus, equity or total compensation. Say so on the paper so no director reads it as total reward.

## Related prompts

- [Workforce plan memo for a new capability](../../prompts/17-executive-briefings/new-capability-memo.md): A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.
- [Board Q&A prep for a talent paper](../../prompts/17-executive-briefings/board-qa-prep.md): The 8 questions directors are most likely to ask about your talent paper, each with a one-line answer backed by a re-checked Draup number (window and unit) or a clear "internal data needed" marker, plus the 2 questions the paper should answer before it goes out.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Check staff pay against market](../../prompts/03-pay-benchmarks/staff-market-check.md): For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
