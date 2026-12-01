[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Stress-test our hiring plan

> **A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At annual or quarterly planning, once the hiring plan is drafted and before it's approved, to find the lines most likely to slip. Use "Can we hire this many here?" to go deep on a single line with rival hirers and fallback locations, and "Best, base and worst hiring cases" to test volumes and timeframes rather than budgets. If you only have headcount targets, run "Turn a headcount target into hires" first. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hiring plan]` | Data Scientist \| Bengaluru \| 40 \| INR 2,600,000; Product Manager \| Toronto \| 6 \| CAD 150,000; Data Scientist \| Toronto \| 10 \| CAD 100,000 |
| `[Timeframe]` | 12 months |
| `[Context]` | Optional: Toronto lines are backfills; Bengaluru is a new team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [one line per role and location: Role | Location | Hires | Budgeted annual base pay (optional), e.g. "Data Scientist | Bengaluru | 40 | INR 2,600,000; Product Manager | Toronto | 6 | CAD 150,000; Data Scientist | Toronto | 10 | CAD 100,000"]
- Timeframe: [e.g. 12 months]
- Context (optional): [e.g. "Toronto lines are backfills; Bengaluru is a new team"]

STEPS
1. Resolve every role and location and list Draup's names. Group the lines by location; if the same role appears twice in one location, add the hires together. Cap the first pass at 8 lines in up to 3 locations and offer to continue.
2. For each location, one lookup per measure covering all its roles: talent size (95% range, projected growth per year), hiring difficulty with drivers, and base pay (median, 10th–90th percentile, confidence, number of salaries). If a pool looks implausibly small for a large city, say so and check the country's top locations.
3. For each line, calculate share of pool (hires ÷ talent size), the difficulty band and the budget position (vs the 10th percentile, median and the 90th percentile, local currency).
4. Rate every line, then propose three fixes, each tied to a line: move hires to a location in the plan where the role is easier, phase hires across quarters, or raise the budget to the median.

OUTPUT
- Bottom line: 2 sentences: how many lines are Red, Amber and Green, and the single biggest risk to the plan.
- Recommended next step: one action (who, what, by when) and its justification.
- "Plan check": Line (role, location, hires) | % of pool | Difficulty (0–10, band) | Budget vs market (% vs median) | Rating. Red lines first; within a colour, largest budget gap first.
- "Three fixes": each with the line it fixes and the number that justifies it.
- Gaps: your time-to-fill, offer data, approved pay bands.
- Detail: per location: Role | Talent size (95% range) | Growth/yr (projected) | Median base (10th–90th percentile, local and USD, confidence, salaries).

RULES
- Share of pool: Green up to 2%, Amber 2–5%, Red over 5% (editable defaults); halve the thresholds for timeframes under 12 months; for timeframes over 12 months test the yearly rate (hires × 12 ÷ months) and suggest "Three-year talent gap for critical roles".
- Budget: below the 10th percentile = Red; between the 10th percentile and the median = Amber (expect to lose candidates on pay); at, above or within 5% below the median = Green; above the 90th percentile = flag as possible overpay or mis-levelled role (editable defaults). No budget, no Draup pay or placeholder pay for the line = "not checked".
- Difficulty: High makes a line at least Amber; Very High makes it Red. A line's rating is the worst of pool, difficulty and budget; "not checked" never lowers it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the median or to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Stress-test my hiring plan [Hiring plan] (role | location | hires | budgeted base) over [Timeframe]: per line, plan as % of the talent pool, hiring difficulty and budget vs Draup's base-pay range; rate Red/Amber/Green and give 3 fixes.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the plan check with the three fixes applied and show what changes colour.
```

```text
For every Red line, find the two easiest locations in the same country for that role.
```

```text
Add up the plan's annual base payroll at Draup's median pay, by location, in USD.
```

```text
Turn the plan check into a one-slide summary for the CHRO with the three fixes.
```

## Tips for better results

- Paste the plan straight from your spreadsheet as Role | Location | Hires | Budget; one line per row works best.
- Use budgets in local currency: converting first adds exchange-rate noise to the comparison.
- Backfills and new roles have different risks; say which is which in Context so the fixes make sense.

## Related prompts

- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [Best, base and worst hiring cases](../../prompts/09-workforce-planning/plan-scenarios.md): For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
