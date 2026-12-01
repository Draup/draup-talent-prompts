[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Are we losing early-career women faster?

> **Women's share (inferred) among early-career people who have left your company in one place, set against your current early-career staff and the market, with a clear verdict and the types of employers women leavers work for now, so you know whether retention or intake is the bigger lever.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run a graduate or early-careers programme and want an outside-in check on whether early-career women leave at a different mix than they stay, before a DEI council, a programme review or a retention fix. Use "Women's share by career stage" instead for a snapshot of the whole market by level, and "Where a rival's leavers go" for all-level talent moves at a company over the last 12 months. | DEI & Early Careers, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent pool profiles, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Place]` | Bengaluru |
| `[Experience band]` | Optional: 0–4 years |
| `[Job title]` | Optional: software engineer |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI and early-careers analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Place: [city, metro area or country, e.g. Bengaluru]
- Experience band (optional): [total years; default 0–4 years (editable default)]
- Job title (optional): [as people write it on profiles, e.g. software engineer; blank = all roles]

STEPS
1. Resolve Place to Draup's exact name. Find my company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Current staff: count Draup profiles at my company now, in the place, with the band (and title), by inferred gender (women, men, unknown).
3. Early-career leavers: count profiles in the place, same band and title, that list my company as an earlier employer and work elsewhere now, by inferred gender. People back with us after an earlier stint (converted interns, returners) are excluded.
4. Market baseline: the same band and title in the place, all employers, by inferred gender.
5. Per group: women among known = women ÷ (women + men), and the unknown share. Gap = leavers' share minus current share, in points.
6. Verdict (first match wins; editable defaults): (a) either group under 30 known-gender profiles → "Too thin to read", counts only; (b) both 100+ known → gap +5 points or more "Watch: women over-represented among leavers", −5 or less "Women under-represented among leavers", else "In line"; (c) otherwise the same labels at ±8 points, marked "directional", else "No clear difference".
7. Pull the current employers of women leavers. Merge variants and a company's units; keep the top 15. Sort every row into a type: big tech and product; startups (include "stealth"); banks, finance and fintech; consulting, IT services and advisory; back to study (universities, student societies); other. Merge "X via agency" into X; blank employer = "unknown". If no employer has 3 or more (editable default), call the list fragmented and read types, not names.

OUTPUT
- Bottom line: 2 sentences: the verdict with both shares, and what it means for early-career retention or intake.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Staying vs left": Group | Profiles | Women among known % | Unknown % | Gap vs current (pts). Rows: current staff, leavers, market.
- "Where women leavers went": Type | Women leavers | Share % | Top names.
- Gaps: profiles carry no leaving date, so leavers are everyone who ever left, not a 12-month rate; earlier stints include internships, so many leavers may be unconverted interns; people who moved away are not counted; no exit reasons. Check exit and intern-conversion data by gender internally.
- Detail: raw counts, merged names, top 15 employers.

RULES
- Never divide leavers by current staff or call any figure an attrition rate: the groups cover different time spans.
- Use snapshot language about shares, never claims about why people left.
- If current staff sit 3+ points below the market (editable default), say intake may matter too. With no title, the market row mixes all occupations: rerun with our main graduate title before concluding.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the basis and unit on every number (e.g. "% of known gender, Draup profiles, 0–4 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve the place and company to Draup's exact names and say which were used. Check both came back in each answer: a missing row means Draup didn't recognise the name or has no data there, not zero; retry once with the closest spelling, then write "Not in Draup"; never silently drop an item.
- Shares are of Draup profiles, not official headcount or the estimated talent pool. People data is aggregate only. Never output individuals' names, profiles or contact details. Gender is inferred and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Our company] in [Place], compare women's share (inferred, among known) of current staff with 0–4 years' experience against early-career people who left us, and the market; give a verdict and where women leavers work now, grouped by type.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [Rival website] in the same place and band so we can see whether our pattern is unusual.
```

```text
Repeat it with the job title [Job title, e.g. software engineer] so we compare like with like inside our biggest graduate track.
```

```text
Run it for our other graduate cities, [City 2] and [City 3] (e.g. Greater London and Austin), and put the three verdicts in one table.
```

```text
Draft a one-paragraph note for our DEI council on what this does and doesn't show. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- The job title filter matches people's current titles, so leavers who changed field drop out; run it once with and once without a title.
- A large 'back to study' group often means interns and placement students returning to university, not early-career exits; read it alongside your intern-conversion numbers.
- Small graduate programmes often land in 'directional' or 'too thin'; widening the band to 0–6 years or using the whole country usually gives a firmer read.
- Pair it with your HR system's exit data by gender: Draup shows where people went, your data shows when and why.

## Related prompts

- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.
- [Benchmark gender mix against rivals](../../prompts/11-diverse-talent/rival-benchmark.md): Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Where early-career talent works now](../../prompts/12-campus-and-early-careers/early-career-employers.md): The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
