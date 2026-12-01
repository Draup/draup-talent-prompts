[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay quote sheet for my hubs

> **One sheet of Draup base pay for up to 5 roles in up to 3 hub cities, at the experience level you hire, in local and one reporting currency, with every thin or placeholder figure flagged before a recruiter quotes it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You recruit the same roles in several cities and candidates or hiring managers ask what each hub pays, or you are refreshing the quick-reference pay figures your recruiters use on calls. Use "One role's pay across cities" for one role across up to 8 places with a geo index, "Recommend an offer range for a req" to build floor, target and stretch for a live req, and "Draft pay ranges for a job family" when total rewards needs min–mid–max ranges. | Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Data Scientist, Machine Learning Engineer, Backend Engineer, Site Reliability Engineer |
| `[Hubs]` | London, Berlin, Lisbon |
| `[Level to quote]` | Optional: 6–10 years |
| `[Reporting currency]` | Optional: EUR |
| `[Context]` | Optional: candidates keep asking how Berlin pay compares with London |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 5, e.g. Data Engineer, Data Scientist, Machine Learning Engineer, Backend Engineer, Site Reliability Engineer]
- Hubs: [up to 3 cities, e.g. London, Berlin, Lisbon — skip if you ran the start-here prompt]
- Level to quote (optional): [years of experience, e.g. 6–10; default: all experience]
- Reporting currency (optional): [e.g. EUR; default: local currency plus USD]
- Context (optional): [e.g. "candidates keep asking how Berlin pay compares with London"]

STEPS
1. Resolve roles and hubs (see standard rules). A common title may not be a Draup role (e.g. Software Engineer → Backend Engineer): use the nearest role and say so. First pass: 5 roles × 3 hubs.
2. Per hub, one lookup for all roles: median, 10th and 90th percentiles, confidence, salaries, refresh month, exchange rate.
3. With a Level, per hub one more lookup for all roles in that band: Draup's modelled median.
4. Missing from the first lookup: pull that role for the hub's country once, labelled "country". Missing only from the Level lookup: write "no level figure" and quote the all-experience median.
5. Flag each cell, first match wins (editable defaults): "Placeholder" = Low confidence, a 10th equal to the median or the 90th, or one median repeated across roles; "Thin" = under 30 salaries; "Level suspect" = a Level starting at 5+ years with a median below the all-experience median (model flat: show both); "Floored" = a Level median within 1% of the 10th; else "OK".
6. USD = local ÷ Draup's exchange rate. Reporting currency = USD × Draup's rate for it (GBP to EUR goes through USD).
7. Hub gap per role: each hub's figure, in one currency, as a % of the dearest hub's; OK cells only, all on one basis (Level medians only if every hub has one, else all-experience).

OUTPUT
- Bottom line: 2 sentences: the dearest-to-cheapest hub spread, and the figure most likely to be misquoted.
- Recommended next step: one action (who updates which quote, by when) and the figure behind it.
- "Quote sheet": Role | Hub 1 | Hub 2 | Hub 3 | Flags. Each cell: Level median if given, else all-experience median; local currency, reporting currency in brackets.
- "Ranges": Role | Hub | 10th–90th percentile (local) | Salaries | Confidence. Flagged cells first.
- How to quote: 3 bullets: "base pay only"; a range, not a point; never a Placeholder or Thin cell as "the market".
- Gaps: no bonus, equity, pension or allowances; years are not your levels; no employer pay; check your recent offers and acceptances.
- Detail: exchange rates, refresh months, country cells, hub gaps.

RULES
- Placeholder and Thin cells keep their flag and stay out of the Bottom line and hub gaps.
- Compare hubs in one currency; never add or average local amounts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data, and say which name was used.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup median base pay for [Roles] in [Hubs] at [Level to quote] years, local and [Reporting currency], with the 10th–90th range, salaries and confidence, flagging thin or placeholder figures. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add Draup's hiring-difficulty score for each role in each hub so I can see where pay pressure is highest.
```

```text
Re-run the sheet at 2–4 years of experience for our graduate and junior hires.
```

```text
Turn the OK cells into a one-page quote card for my recruiters. Check your Draup licence before publishing Draup data externally.
```

```text
For the Thin and Placeholder cells, show the country-level figure instead and label it.
```

## Tips for better results

- Quote the all-experience median only when you don't know the candidate's experience; the level figure is usually closer to what they expect.
- Smaller hubs often have thin pay data for niche roles; the country figure is a safer reference there.
- Re-run the sheet each quarter: Draup shows a refresh month for every figure, so you can see when it last moved.
- Base pay only: not bonus, equity or total compensation.

## Related prompts

- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
