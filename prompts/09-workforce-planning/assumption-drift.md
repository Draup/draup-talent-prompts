[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which plan assumptions moved this quarter?

> **A quarterly drift check of the market assumptions behind your workforce plan: for up to 4 role-location lines, whether talent supply, its growth forecast, posting demand and base pay moved enough since your last sheet to reopen a plan line, with refreshed lines to paste next quarter.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter, when you re-forecast a multi-year workforce plan and need to know which market assumptions moved enough to reopen hire volumes, timing or budgets. Use "Market assumptions for our workforce model" for the annual first pull (including exit rates), "Track our critical pools quarter on quarter" for a deeper look at talent pools alone, and "Market pay movement since our last review" for pay ranges in the annual pay cycle. | Workforce Planner & People Analytics, HR Business Partner, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Talent supply, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Last assumptions]` | Machine Learning Engineer \| Bengaluru \| 6,900 (6,540–7,260) \| 8.2%/yr \| 2,400 \| INR 2,600,000 \| 30 Aug 2026 |
| `[Plan lines that depend on them]` | Optional: Bengaluru ML: 60 hires in 2027, budget at median |
| `[Context]` | Optional: the re-forecast goes to finance on 15 December |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst running the quarterly re-forecast. Use Draup for Talent for every fact.

INPUTS (edit these)
- Last assumptions: [the sheet from "Market assumptions for our workforce model", or per line: Role | Location | talent size (95% range) | growth/yr (projected) | postings, 12 months | median base pay | run date, e.g. "Machine Learning Engineer | Bengaluru | 6,900 (6,540–7,260) | 8.2%/yr | 2,400 | INR 2,600,000 | 30 Aug 2026"]
- Plan lines that depend on them (optional): [e.g. "Bengaluru ML: 60 hires in 2027, budget at median"]
- Context (optional): [e.g. "the re-forecast goes to finance on 15 December"]

STEPS (first pass: 4 lines in up to 2 locations, about 10–14 lookups; then offer the rest)
1. Resolve each role and location to Draup's exact names; say which (a name pasted from last quarter's "Paste next quarter" block is already exact: just check it comes back). A line now resolving to a different name is "not comparable": today's figures, no drift call.
2. Per location, one lookup each for all its roles: talent size (95% range, projected growth, refresh dates) and base pay (median, 10th–90th percentile, confidence, salaries, date updated).
3. Per line, monthly postings in its location for the 24 latest complete months; re-sort by date, a missing month is zero. Latest 12 months vs the 12 before, in %.
4. One call per measure (first match wins; editable defaults):
   - Supply: "Not sized" ("< 50" or masked); "No refresh" (unchanged and refresh date no later than the run date); "Moved" (outside the old 95% range, or 10%+ change with no old range); else "Held".
   - Growth: "Missing" (no figure now or then); "Revised" (moved 1+ point or changed sign); else "Held".
   - Demand: "Unknown" (under 30 postings in either window); "Moved" (12-month postings 15%+ off the pasted figure, or the trend call changed: Rising up 10%+, Cooling down 10%+, Flat between); else "Held".
   - Pay: "Indicative" (Low confidence, 10th percentile equal to the median or the 90th, 10th percentile under a third of the median, or under 30 salaries); "Moved" (median changed 3%+); else "Held".
5. Per line: "Reopen" if any measure is Moved or Revised; "Watch" if any is Not sized, Missing, Unknown or Indicative; else "Keep". Name the measure behind each Reopen.
6. For each Reopen line with a plan line, say which figure it touches (volume, timing or budget) and by how much.

OUTPUT
- Bottom line: 2 sentences: how many lines to reopen, the biggest move and what it does to the plan.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Assumption drift": Line | Supply | Growth/yr (projected) | Demand | Pay | Call. Reopen first; each cell: old → new and the call.
- "What to change": one line per Reopen.
- "Paste next quarter": one line per role and location in the input format, dated today.
- Gaps: market figures only; attrition, acceptance and time-to-fill come from your systems.
- Detail: 24-month postings per line; refresh dates; pay ranges.

RULES
- A change inside last quarter's 95% range is noise, never a trend; an "Indicative" pay figure never triggers Reopen.
- A pasted experience-band pay median is compared only with the same band, never the all-experience median.
- Never average changes across lines into one drift figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check each came back: a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Job postings: state both 12-month windows; call postings demand, not hires.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare my last workforce-plan assumptions [Last assumptions] (role, location, pool, growth, postings, median pay, date) with Draup today: which supply, growth, demand or pay figures moved enough to reopen a plan line?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun "Three-year talent gap for critical roles" for the Reopen lines with today's figures.
```

```text
For the lines whose demand moved, show which employers drove the change: top 10 posters in each window.
```

```text
Add hiring difficulty to each line and flag any that changed band since last quarter.
```

```text
Write a 150-word re-forecast note for finance listing what changed and why.
```

## Tips for better results

- Keep the "Paste next quarter" block with your plan file; the check is only as good as the baseline you paste back in.
- Talent-size figures often move only when Draup refreshes them, so read the refresh date before treating "Held" as stability.
- Pay drift of a few percent often matters more for a multi-year budget than for this year's offers; carry it into the out-years too.
- Where a line keeps coming back "Watch", put your own data in the model for it and use Draup as a sense-check only.

## Related prompts

- [Market assumptions for our workforce model](../../prompts/09-workforce-planning/model-assumptions.md): A paste-ready assumptions sheet for up to 4 role-location lines: talent pool and projected supply growth, two-window posting trend, base-pay median and range with a data-strength flag, plus Draup's exit rate for your function and company against one peer.
- [Track our critical pools quarter on quarter](../../prompts/01-talent-supply/quarterly-tracker.md): A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.
- [Market pay movement since our last review](../../prompts/03-pay-benchmarks/market-movement.md): How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.
- [Three-year talent gap for critical roles](../../prompts/09-workforce-planning/three-year-gap.md): For up to 8 role-location lines of a multi-year plan, each line's planned hires against today's talent pool and against the new talent Draup projects the pool will add each year, with hiring difficulty, a Red/Amber/Green gap rating and one lever per stretched line.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
