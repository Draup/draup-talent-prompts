[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Draft pay ranges for a job family

> **A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're building or refreshing pay ranges for a job family: the annual range cycle, a new job architecture or a new country. Use "Pay by years of experience" for one role's full ladder in one place, "Audit our pay ranges against market" when ranges already exist and you want to test them, and "Structure increase by country" to decide how far existing structures move in each country. | Total Rewards & Compensation, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner |
| `[Places]` | United Kingdom, Mexico |
| `[Levels]` | Optional: L1 = 0–3, L2 = 4–7, L3 = 8–12 years of experience |
| `[Range spread]` | Optional: 50% (maximum ÷ minimum − 1) |
| `[Market position]` | Optional: midpoint at the market median; median + 5% for Data Engineer |
| `[Context]` | Optional: next year's ranges for Contoso Retail's new analytics and planning team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles in one family, e.g. Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner]
- Places: [up to 2 cities or countries, e.g. United Kingdom, Mexico]
- Levels (optional): [years per level; default L1 = 0–3, L2 = 4–7, L3 = 8–12]
- Range spread (optional): [maximum ÷ minimum − 1; default 50%]
- Market position (optional): [default: Draup's level median, e.g. "median + 5% for Data Engineer"]
- Context (optional): [e.g. "next year's ranges, Contoso Retail analytics team"]

STEPS
1. Resolve every role and place to Draup's exact names.
2. Per place, one lookup for all Roles: all-experience median, 10th and 90th percentiles, confidence, salaries and exchange rate.
3. Per place and level, one lookup for all Roles: Draup's modelled median for that level's years. No city figure: use the country, labelled "country". A role still missing, or a level figure identical to the all-experience median, has no level curve: write "no level figure" and build that role's levels as policy steps around the all-experience median, labelled "policy step, not Draup".
4. Checks, in order: "floored" = level median at, below or within 1% of the all-experience 10th percentile; "flat" = under 5% above the level below (editable default), or top level below the all-experience median; "thin" = under 100 salaries.
5. Midpoint = level median, adjusted by Market position. Floored L1: use the all-experience 10th percentile. Flat level: the level below's midpoint + 10% (editable default), labelled "policy step, not Draup".
6. Minimum = midpoint × 2 ÷ (2 + spread); maximum = minimum × (1 + spread). At 50%: 80% and 120% of the midpoint.
7. Guardrail for the whole role: say if the L1 minimum is below the all-experience 10th percentile or the top maximum above the 90th.

OUTPUT
- Bottom line: 2 sentences: whether the family can share one structure, and what needs its own treatment.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Draft ranges" table, one per place: Role | Level | Minimum | Midpoint | Maximum (local). Mark floored, flat, thin and policy-step rows.
- "Evidence" table: Role | Place | All-experience median (10th–90th) | Salaries | Confidence.
- How to use it: 3 bullets: solid midpoints, policy steps, roles that could share a range.
- Gaps: years are not your job levels; test each range against incumbents and recent offers before publishing.
- Detail: level medians as returned, midpoint steps between levels (%), range overlaps, USD equivalents, exchange rates.

RULES
- Minimum and maximum come from the spread, never from Draup.
- Never mix places in one range.
- Round to the nearest 500 in local currency (editable default).
- First pass: 4 roles, 3 levels, 2 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draft salary ranges for [Roles] in [Places]: minimum, midpoint and maximum per [Levels] from Draup's experience-level medians at a [Range spread] spread, with floored or flat levels flagged and policy steps labelled. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Third place] to the grid with the same levels and spread.
```

```text
Re-run with a 40% spread for L1 and 60% for L3 and show how the overlaps change.
```

```text
Run "Audit our pay ranges against market" with our current ranges for these roles so I can see the gap to this draft.
```

```text
Turn the grid into a one-page note for the pay committee, with the policy-step rows called out.
```

## Tips for better results

- Use the same levels across the family; mixed level definitions make roles hard to compare.
- Where Draup's model is flat between levels, a clear policy step is usually easier to defend than a figure that barely moves.
- Run one place first, check the grid with an HRBP, then add the second place.

## Related prompts

- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
