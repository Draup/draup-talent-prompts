[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Plan a seasonal frontline hiring peak

> **For high-volume frontline roles (store, warehouse, contact centre), the months the market's hiring peaks in both of the last two years, how much temporary and part-time hiring the market uses, your peak as a share of the pool and of peak postings, base pay with an hourly estimate, and a month-by-month hiring calendar.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a seasonal or event-driven peak (holiday trading, a distribution-centre launch, open enrolment) when you must hire frontline staff in volume and on time. Use "When to time our hiring waves" to phase a professional hiring plan across a year, and "Hourly equivalents for frontline roles" when you only need the pay. | Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner | Everyone | 4–6 min | Hiring demand, Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles and locations]` | Warehouse Associate \| Columbus, Ohio; Customer Service Representative \| Columbus, Ohio |
| `[Peak hires]` | Warehouse Associate 300, Customer Service Representative 80, starting by 1 November |
| `[Context (optional)]` | people need 2 weeks of training before the peak; we use seasonal temporary contracts |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my high-volume recruiting planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles and locations: [Role | Location, up to 2 lines, e.g. "Warehouse Associate | Columbus, Ohio; Customer Service Representative | Columbus, Ohio"]
- Peak hires: [per line, with the date people must start, e.g. "Warehouse Associate 300, Customer Service Representative 80, starting by 1 November"]
- Context (optional): [e.g. "2 weeks' training before the peak; seasonal temporary contracts"]

STEPS
1. Resolve every role and location; say which names were used. First pass: 2 lines; offer the rest.
2. Per line, monthly job postings for the 24 most recent complete months. Months arrive sorted by count: re-sort by date; a missing month is zero. Month index = postings ÷ that 12-month window's monthly average × 100. A peak month scores 120+ in both windows; the ramp starts at the first earlier month scoring 110+ in both (editable defaults). No repeat = no clear season: say so.
3. Per line, the work-type mix of postings, last 12 months: temporary-plus-contract and part-time shares of postings that state a type, plus the unstated share of all postings.
4. Per location, one lookup per measure: talent size (95% range, projected growth per year) and base pay (median, 10th–90th percentile, confidence, salaries). Hourly estimate = annual median ÷ 2,080 (editable), labelled an estimate.
5. Per line: peak hires as % of pool, and as % of peak-quarter postings (the 3 consecutive months with most postings in the latest window).
6. Rate (editable defaults; first match wins): Red = over 5% of pool or over 50% of peak-quarter postings; Amber = over 2% of pool or over 20%; Green = everything else. Missing measures are "not checked", never greener.
7. Calendar back from my start date: offers before my training lead time; sourcing a month before the market's ramp.

OUTPUT
- Bottom line: 2 sentences: when to start and whether each peak is realistic.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Peak readiness": Line | Peak months (both years) | Ramp starts | % of pool / of peak-quarter postings | Rating.
- "Hiring calendar": Month | Action (source, offer, train, start) | Why.
- Gaps: your past fill rates, no-shows and early quits, shift premiums, agency capacity.
- Detail: monthly postings; work-type mix; pay 10th–90th percentile, confidence, salaries.

RULES
- Temporary-plus-contract at 25%+ of typed postings (editable): recommend an agency partner for part of the peak.
- Check each role is frontline work: if its pay or Draup role looks like office or business-to-business work, say so and offer a nearer role before rating.
- Postings count ads, not people: read peak shares as pressure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, October, last 2 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings are counted by posting month; state both 12-month windows. Leave out job boards and aggregators and flag staffing firms. Treat work-type shares as shares of postings that state a type, with the unstated share beside them.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Plan [Peak hires] for [Roles and locations]: the market's repeat peak months from 24 months of postings, temporary and part-time share, peak as % of pool and of peak postings, base pay with an hourly estimate, and a hiring calendar.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which employers post most for [Role] in [Location] during the peak months, and which of them are staffing firms?
```

```text
Run the same peak check for [Second location] and show which site should take more of the peak.
```

```text
What shift premiums and sign-on terms do job ads for [Role] in [Location] mention most?
```

```text
Write a short brief for our staffing agency with the peak volumes, start dates and market pay. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Open sourcing before the market ramps: once the big employers start their peak drives, frontline candidates often take the first offer they get.
- Plan for no-shows and early quits on top of the peak number; your own past seasons are the best guide.
- A high part-time share in postings often means candidates expect flexible shifts; say what you offer in the ad.

## Related prompts

- [When to time our hiring waves](../../prompts/09-workforce-planning/hiring-wave-timing.md): A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.
- [Hourly equivalents for frontline roles](../../prompts/03-pay-benchmarks/hourly-frontline.md): Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market.
- [Industry hiring month by month](../../prompts/14-industry-outlook/monthly.md): A 24-month view of one industry's job postings in one country: the trend by quarter, peak and low months, the latest 3 months against the same months a year earlier, a plain verdict on whether hiring has turned, and the departments and employers driving the turn.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_job_post_ym`, `talent_demand_visualize_work_type`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `planning-seasonal-peak`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
