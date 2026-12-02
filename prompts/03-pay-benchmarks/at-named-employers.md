[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay for a role at named employers

> **Base pay for one role at up to five named employers in one place, each with the salaries behind it, set against the market median and an experience ladder that stands in for job levels Draup does not hold.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A candidate, hiring manager or client quotes what specific employers pay, often "at L5" or "at senior level", and you need what Draup can and cannot say about each one. Use "Who pays most for this role" for the market-wide ranking of employers, "Counter a competing offer" when one candidate holds a named offer, "Pay by years of experience" for the full experience ladder, and "Turn our job levels into experience bands" to map your own levels to years. | Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Place]` | New York |
| `[Employers]` | Woodgrove Bank, Fabrikam, Contoso Retail |
| `[Experience bands]` | Optional: 0–3, 4–8, 9–20 |
| `[Context]` | Optional: a candidate says Woodgrove pays 20% more at the same level |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- Place: [one city or country, e.g. New York]
- Employers: [up to 5 companies, e.g. Woodgrove Bank, Fabrikam, Contoso Retail]
- Experience bands (optional): [years of experience; default: 0–3, 4–8 and 9–20]
- Context (optional): [e.g. "a candidate says Woodgrove pays 20% more at the same level"]

STEPS (about 8 lookups)
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Market benchmark, one lookup: Role in Place and in Place's country: median, 10th and 90th percentiles, confidence, salaries behind it, refresh date and exchange rate.
3. Pull Draup's employer pay list for Role in Place, with the salaries behind each employer. It can run to hundreds of employers: read only my Employers' rows and say if it was cut short.
4. Match each Employer to a row; say which name matched. A separately listed unit of the same group (e.g. a cloud arm) gets its own line. Absent means not in Draup's list, not zero: retry once with the parent or main brand.
5. Fewer than 5 employers in total, or none of mine? Try the country once, labelled "national" and compared with the national median. Empty too: write "Not in Draup" for employer pay and carry on.
6. vs market = employer median ÷ market median − 1, city with city and national with national.
7. Experience ladder: for each band, pull Draup's modelled market median for Role in Place (one lookup per band).
8. Nearest band: for each employer with 30+ salaries, name the band whose median is closest to the employer's median, or "above the top band" or "below the bottom band".

OUTPUT
- Bottom line: 2 sentences: where my named employers sit against the market median, and how solid the evidence is.
- Recommended next step: who does what, by when, and the number behind it.
- "Named employers" table: Employer | Median base pay (local; USD) | vs market (%) | Salaries behind it | Evidence (solid 30+, indicative 3–29, anecdotal under 3; editable default). Solid rows first.
- "Market and experience ladder" table: Row | Median (local) | USD | Note. Rows: market median; 10th percentile; 90th percentile; one row per band (modelled).
- "Reading it by level": one line per solid employer with its nearest band, then one sentence that Draup has no internal job levels.
- Gaps: no job levels (L5, L6, grades) and no level split by employer; reported salaries, not offers; no bonus or equity; check offer conversations and any survey you license.
- Detail: employers not found, units listed separately, national figures, exchange rate.

RULES
- State plainly, once: Draup holds pay by role, place and years of experience, not by an employer's internal level; the nearest band is a stand-in, not that employer's level.
- An employer median far above the market can mean higher pay or a more senior mix: say both.
- Employer rows have no range: compare medians only. A figure exactly equal to the market median, 10th or 90th percentile is a filled-in value: mark it "not employer-specific".
- The salary count shown with a band is the all-experience count, not the band's.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup base pay for [Role] in [Place] at [Employers]: each employer's median with the salaries behind it and % against the market median, plus the market 10th–90th percentile and modelled medians by years of experience. Say plainly that Draup has no internal job levels (L5, L6) and show the nearest experience band instead. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Who pays most for this role" in [Place] to see where these employers rank in the whole market.
```

```text
Repeat for [Second role] at the same employers and show which role has the wider gap to market.
```

```text
Our band for this role is [Min]–[Max]: place it against the market, the ladder and each solid employer.
```

```text
Write a three-line talking point for the recruiter on how our offer compares. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Enter employers by the name candidates use; if a group reports a technology or cloud arm separately, the answer shows both lines rather than blending them.
- A large city often returns a long employer list while a smaller one returns a handful; when the city is thin, the national figure is usually the more honest comparison.
- Employers known for large bonus or equity awards can look close to market on base pay alone; say so before anyone reads the gap as the whole story.

## Related prompts

- [Who pays most for this role](../../prompts/03-pay-benchmarks/by-employer.md): Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.
- [Counter a competing offer](../../prompts/03-pay-benchmarks/counter-offer.md): A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
