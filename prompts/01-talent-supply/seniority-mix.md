[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Junior, mid and senior availability

> **How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting the level for a requisition, planning a pyramid, or a hiring manager insists on 'senior only'. Use "How big is the talent pool?" instead when you only need the overall size and growth, and "Compare the senior bench across cities" to compare senior depth across a shortlist of places. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[Place]` | Bengaluru |
| `[Level I need]` | Optional: 5–8 years |
| `[Hiring need]` | Optional: 25 hires this year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Product Manager]
- Place: [city, metro area or country, e.g. Bengaluru]
- Level I need (optional): [years of experience, e.g. 5–8 years]
- Hiring need (optional): [e.g. 25 hires this year]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Pull Draup's experience cut-offs for the role in the place: a lower and an upper cut-off, in years. Set Junior = 0 to (lower cut-off − 1) years, Mid = lower cut-off to (upper cut-off − 1), Senior = upper cut-off and above (use 40 years as the top so people past 20 years count). Print the cut-offs; they differ by role and place. If I gave a Level, add it as a fourth row.
3. Pull the all-experience talent estimate: estimate, 95% range, projected supply growth.
4. Pull the talent estimate filtered to each band's years, one lookup per band. These come with a range but no growth figure.
5. Pull the experience mix: % of Draup profiles by year of total experience, median experience and median tenure at current employer.
6. Work out each band's share of the total estimate. The bands should add up to the total; show any difference as "not banded" (rounding between separate estimates).

OUTPUT
- Bottom line: 2 sentences: which level is easiest and which hardest to find, and what that means for how I set this requisition or team pyramid.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Availability by level": Band (years) | Talent (95% range) | Share of pool | Verdict. Rows: Junior, Mid, Senior, my Level, Not banded.
- "Shape of the pool": median experience, median tenure, share of profiles with 20+ years, and the year where profiles peak; one line on what this means (a pool that peaks early has plenty of people to grow; one that peaks late has a deep bench but fewer juniors).
- Gaps: what Draup doesn't have (pay by level, promotion speed, how titles map to your grades) and what to check internally (leveling guide, internal bench, offer declines by level).
- Detail: the year-by-year experience mix.

RULES
- Call a band scarce if it holds under 15% of the pool or fewer than 300 people (editable defaults).
- If my Level is scarce and the band below it is at least twice as large, suggest hiring one band lower and building, and say how many more people that opens up.
- If Hiring need is set, show it as a share of my Level's estimate (or the closest band's); above 10% is a stretch (editable default).
- Band estimates come from the same model as the total; present them as an estimated split, never as independent counts, and never mix them with profile counts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Split the Draup talent pool for [Role] in [Place] into junior, mid and senior bands (Draup's cut-offs) plus [Level I need]: people and share per band, median experience and tenure, and which level is scarce.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
What does each band earn? Show modelled median base pay by experience band in [Place].
```

```text
Compare the senior band in [Place] with [City 2] and [City 3].
```

```text
If we hire one band lower, which skills should we test for and which can we train?
```

```text
Show the same split for [Second role] so I can plan a mixed team.
```

## Tips for better results

- Draup's band cut-offs move with the role and city, so quote levels in years rather than in level names when you brief hiring managers.
- Senior scarcity is common; hiring one band lower and building is often faster than waiting for the perfect profile.
- Map Junior, Mid and Senior to your own grades before sharing; the same years can mean different titles at different employers.

## Related prompts

- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Compare the senior bench across cities](../../prompts/01-talent-supply/senior-bench.md): For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
