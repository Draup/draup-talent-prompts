[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Turn a headcount target into hires

> **From today's and target headcount per role, the hires you actually need (growth plus backfill for attrition), a first Green/Amber/Red check of each line against its talent pool and hiring difficulty, the base-pay cost at market median, and plan lines ready to paste into a stress test.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Finance or a business leader gives you headcount targets ("customer service flat at 120, data analysts from 40 to 55") and you must turn them into a hiring number before anyone can test it. Use "Stress-test our hiring plan" once you already have hires and budgets per line, and "Best, base and worst hiring cases" to see how far each line can stretch. | Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Headcount plan]` | Data Analyst \| Minneapolis \| 40 \| 55 \| 12%; Customer Service Representative \| Minneapolis \| 120 \| 120 \| 30%; Data Engineer \| Bengaluru \| 20 \| 45 |
| `[Timeframe]` | 12 months |
| `[Our company website]` | Optional: contosoretail.com |
| `[Context]` | Optional: customer service target may fall 10% if the new self-service channel launches |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Headcount plan: [Role | Location | Today | Target | Attrition % (optional), e.g. "Data Analyst | Minneapolis | 40 | 55 | 12%; Customer Service Representative | Minneapolis | 120 | 120 | 30%"]
- Timeframe: [e.g. 12 months]
- Our company website (optional): [e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "service target may fall 10%"]

STEPS
1. Resolve every role and location; say which names were used. First pass: 4 lines, up to 2 locations.
2. Attrition: use mine. Lines without it: if I gave our website, find our company (not ours, a subsidiary or a loose name match: retry once by name, show both, ask me) and use its company-wide exit rate from Draup's talent-flow data, labelled "Draup proxy"; else backfill is "not calculated". A proxy above 25% a year (editable default) or driven by a spin-off, sale or layoff wave is likely distorted: show it, don't use it, ask me.
3. Per line: backfill = average of today and target × attrition × months ÷ 12. Total = (target − today) + backfill, rounded up, never below 0 (on a shrinking line leavers absorb the cut first).
4. Per location, one lookup per measure for its roles: talent size, difficulty with drivers, base pay.
5. Rate each line (editable defaults; first match wins): Red = over 5% of pool or Very High difficulty; Amber = over 2% of pool or High difficulty; Green = everything else. Scale pool cut-offs by months ÷ 12 (18 months: ×1.5) and say so. A missing measure: rate on the rest, adding "(difficulty not checked)" or similar. No hires: "No hiring".

OUTPUT
- Bottom line: 2 sentences: total hires (growth vs backfill), riskiest line.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Hires needed": Line | Today → target | Growth | Backfill (attrition, source) | Total.
- "First check": Line | % of pool | Difficulty (0–10, band) | Base cost = hires × median (local, USD) | Rating. Red first.
- Lines to paste into "Stress-test our hiring plan": Role | Location | Total hires | Draup median as budget.
- Gaps: your attrition by role, internal moves, time-to-fill.
- Detail: per role: size range, growth/yr (projected), pay 10th–90th percentile, confidence, salaries.

RULES
- Shrinking line: also show the months attrition takes to absorb the cut: (today − target) ÷ (today × attrition ÷ 12).
- Backfill over half the total: say the plan is mostly replacement, so retention moves it most.
- Never guess attrition. The Draup proxy covers people Draup tracks and often under-represents frontline staff: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, next 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Exit rates count job moves over the 12 months ending about 3 months ago: print the window; no percentage on under 30 moves.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Turn my [Headcount plan] (role | location | today | target | attrition %) over [Timeframe] into hires (growth plus backfill), check each line against pool and difficulty, cost it at median base pay, and give paste-ready plan lines.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the hires calculation with attrition 5 points higher and 5 points lower for every line, and show which lines change colour.
```

```text
Pull our exit rate in [Location] only, from Draup's talent-flow data, and redo the backfill for the lines there.
```

```text
Take the paste-ready lines and run "Stress-test our hiring plan" with our approved budgets: [Budgets].
```

```text
Turn the hires-needed table into a one-slide summary for finance: growth vs backfill hires and the base-pay cost by location.
```

## Tips for better results

- Backfill is often the bigger number, even in a growth year; showing it separately helps leaders see why a flat headcount still needs recruiters.
- Give your own attrition per role where you have it: company-wide rates hide the gap between frontline and corporate roles.
- Count internal promotions as exits from the role you are planning; each one opens a backfill.

## Related prompts

- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Best, base and worst hiring cases](../../prompts/09-workforce-planning/plan-scenarios.md): For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Workforce plan memo for a new capability](../../prompts/17-executive-briefings/new-capability-memo.md): A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
