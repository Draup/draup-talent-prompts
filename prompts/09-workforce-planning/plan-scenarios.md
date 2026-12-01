[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Best, base and worst hiring cases

> **For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Leaders debate how big or how fast a hiring plan should be, or finance wants a range rather than one number. Use "Can we hire this many here?" for a deep check of one fixed number with rival hirers and fallback cities, and "Stress-test our hiring plan" to test budgets across many lines. | Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner | Everyone | 2–4 min | Talent supply, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hiring lines]` | Embedded Software Engineer 40; Functional Safety Engineer 12 |
| `[Location]` | Pune |
| `[Scenarios]` | Optional: best 70%, base 100%, worst 150% of plan |
| `[Timeframes]` | Optional: 12 months and 6 months |
| `[Context]` | Optional: worst case = a second vehicle programme is approved |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-scenario planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring lines: [up to 3 roles with base-case hires, e.g. "Embedded Software Engineer 40; Functional Safety Engineer 12"]
- Location: [one city or country, e.g. Pune]
- Scenarios (optional): [volumes as % of base; default: best 70%, base 100%, worst 150%]
- Timeframes (optional): [two; default: 12 months and 6 months]
- Context (optional): [e.g. "worst case = a second vehicle programme is approved"]

STEPS
1. Resolve the roles and location.
2. For all roles in the location, one lookup per measure: talent size (95% range, projected growth per year, profile count) and hiring difficulty with drivers. If a size is masked (e.g. "< 50") or implausibly small, say so and use the area holding the pool.
3. For each role, total job postings in the location over the last 12 months (add up all industries, including unclassified). If postings are under 5% of talent size, retry once by common job titles; say which count you used.
4. For each line, scenario and timeframe, with yearly rate = hires × 12 ÷ months: share of pool = hires ÷ talent size; share of yearly growth = yearly rate ÷ (talent size × projected growth per year); share of postings = yearly rate ÷ 12-month postings.
5. Rate each case (editable defaults; check in this order, first match wins):
   - Red: share of pool over 5% (2.5% under 12 months), share of postings over 25%, share of yearly growth over 100% or zero/negative growth, or Very High difficulty.
   - Amber: share of pool over 2% (1% under 12 months), share of postings over 10%, share of yearly growth 50–100%, or High difficulty.
   - Green: everything else.
   A measure Draup lacks is "not checked" and never makes a case greener.
6. Tipping points per line and timeframe: the hires at which the first of the three share tests crosses its Amber cut-off, and its Red cut-off. If difficulty alone makes a line Amber or Red, say no volume turns it Green.

OUTPUT
- Bottom line: 2 sentences: the largest plan that stays out of Red in each timeframe, and the line that breaks first. If difficulty fixes every rating, lead with the tipping points.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Scenario grid": Line | Timeframe | Best | Base | Worst (each case: hires · rating).
- "Tipping points": Line | Timeframe | Amber at (hires) | Red at (hires) | What breaks first (pool, postings, growth or difficulty).
- Gaps: your time-to-fill, offer acceptance, internal mobility and backfill share.
- Detail: per role: talent size (95% range), growth/yr (projected), postings (last 12 months), difficulty (0–10, band, top drivers).

RULES
- Round hires to whole people and print the scenario volumes used.
- Share of yearly growth is a pressure gauge, not people available to hire; say so beside it.
- When the worst case is Red only because of the 6-month timeframe, say that phasing, not volume, is the fix.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Job postings cover about the last 12 months unless I give dates; call them postings, not hires.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Test [Hiring lines] in [Location] at best, base and worst volumes over two timeframes: plan as % of pool, yearly supply growth and postings, plus difficulty; rate each case and show where each line turns Amber and Red.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Phase the base case by quarter so every quarter stays Green on share of pool.
```

```text
For the line that breaks first, find the two largest other pools in the same country and re-run its worst case there.
```

```text
Add a fourth scenario at [Volume] and show its tipping point.
```

```text
Turn the scenario grid into a one-slide range for the planning committee: best, base and worst, with the tipping point for each line.
```

## Tips for better results

- Tie each scenario to a business trigger in Context (a programme approval, a site opening) so leaders see what moves the plan between cases.
- Tipping points are usually more useful than the grid itself: they turn a debate about one number into a ceiling everyone can see.
- Short timeframes often turn a safe volume Red; phasing is usually cheaper than moving the work.

## Related prompts

- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Workforce plan memo for a new capability](../../prompts/17-executive-briefings/new-capability-memo.md): A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
