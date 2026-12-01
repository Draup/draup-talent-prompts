[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay by years of experience

> **A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're setting pay for levels, pricing a junior versus a senior hire, or explaining why a senior offer sits above the market median. Use "Pay range for one role and city" for the overall range, "Draft pay ranges for a job family" to build ranges for several roles at once, and "Check staff pay against market" to place employees against their experience band. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Mechanical Engineer |
| `[Place]` | Munich |
| `[Bands]` | Optional: 0–2, 3–5, 6–10, 11–20 years; default: Draup's junior, mid and senior split for this market |
| `[Context]` | Optional: we are hiring two juniors and one senior this quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Mechanical Engineer]
- Place: [city or country, e.g. Munich]
- Bands (optional): [e.g. 0–2, 3–5, 6–10, 11–20; default: Draup's junior, mid and senior split]
- Context (optional): [e.g. "hiring two juniors and one senior this quarter"]

STEPS
1. Resolve Role, Place and Place's country to Draup's exact names.
2. In one lookup, pull the all-experience benchmark for Role in Place and in the country: median, 10th and 90th percentiles, confidence, reported salaries and exchange rate.
3. Bands: if I gave Bands, use them. Otherwise pull Draup's experience split for Role in Place and make three bands that don't overlap: Junior = 0 to the lower cut-off, Mid = the next year to the upper cut-off, Senior = the next year to 20 (20 means 20+). State the cut-offs.
4. For each band, pull Draup's modelled median for Role in Place (one lookup per band).
5. If a band returns nothing for Place, or a median identical to the all-experience median, pull the same band for the country and label it "country"; if the country also returns nothing or an identical figure, write "no band figure" for that band. Then add a city estimate = country band median × city ÷ country all-experience median, labelled "estimate".
6. Floor and order check: a band median at, below or within 1% of the all-experience 10th percentile has hit the bottom of Draup's range: write "at or below" beside it. If the Junior median is above the all-experience median, or bands don't rise in order, also pull 0–2 years, show it as a "fresher check" row and say the wide band distorts the figure.
7. Step between bands = band median ÷ previous band median − 1.

OUTPUT
- Bottom line: 2 sentences: the junior-to-senior spread and what it means for pricing levels.
- Recommended next step: one action with an owner and a date, and the band figure behind it.
- "Experience ladder" table: Band | Years | Modelled median (local) | USD | Step vs previous band. Mark country and estimate rows.
- "All-experience benchmark" (kept separate): one line with median, 10th–90th percentile, confidence and salaries.
- How to use it: 3 bullets: level midpoints, the junior floor, the senior premium.
- Gaps: Draup bands are years of experience, not your job levels; check your recent offers by level.
- Detail: band cut-offs, country-level or estimate rows, exchange rate.

RULES
- Compare bands with bands: the all-experience median is not the mid-level median, and a band below it is normal when senior people pull it up.
- Use whole years; if my bands overlap or leave gaps, fix them and say how.
- Cap at 5 bands (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number (e.g. "modelled median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 350 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Junior-to-senior base pay for [Role] in [Place]: Draup's experience bands for this market, modelled median per band, step between bands, all-experience range kept separate. Local currency and USD, base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the ladder for [Second city] and show both side by side.
```

```text
Use these bands to set midpoints for our 4 levels, and show where each midpoint sits on the ladder.
```

```text
Run "Check staff pay against market" for my team in this role.
```

```text
How many people are in each band? Show Draup's talent size for each experience band in [Place].
```

## Tips for better results

- Leave Bands blank first: Draup's split shows how experience is really distributed in that market, which is often not how internal levels are drawn.
- Junior figures often sit at the bottom of the range; treat them as a floor, not a target.
- If the city has no experience figures, the country ladder scaled by the city premium is a reasonable starting point, as long as it stays labelled as an estimate.

## Related prompts

- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Draft pay ranges for a job family](../../prompts/03-pay-benchmarks/range-grid.md): A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.
- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
