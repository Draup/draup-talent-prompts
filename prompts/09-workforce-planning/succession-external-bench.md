[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# External bench for a succession plan

> **A succession-cover verdict (Build internally, Build with an external pipeline, Plan an external search, or Critical on both sides) for up to 3 key positions, setting your internal bench against the outside market's experienced pool, hiring difficulty, settledness, leader pay and the employers recruiting that layer now.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the annual talent review or succession calibration, or when a key leader resigns and you need to know whether the outside market could cover the gap. Use "Critical-role risk register" for the wider risk across engineer-level roles, and "Market map for a leadership search" once you have decided to run an external search and need the employer-by-employer map. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Talent pool profiles, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Key positions]` | Embedded Software Manager, Powertrain Engineering Manager |
| `[Title words on profiles]` | Optional: embedded software manager, director embedded software, head of embedded software |
| `[Feeder role]` | Optional: Embedded Software Engineer |
| `[Place]` | Detroit |
| `[Minimum experience]` | Optional: 12 years |
| `[Internal bench]` | Optional: Embedded Software Manager: 0 now, 2 in 1–2 years |
| `[Context]` | Optional: incumbent retires in 2028 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my succession-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Key positions: [up to 3, e.g. Embedded Software Manager, Powertrain Engineering Manager]
- Title words on profiles (optional): [per position, e.g. "embedded software manager, director embedded software, head of embedded software"]
- Feeder role (optional): [where successors usually come from, e.g. Embedded Software Engineer]
- Place: [city or country where the successor must sit, e.g. Detroit]
- Minimum experience (optional): [total years; default 12]
- Internal bench (optional): [per position, ready now and in 1–2 years, e.g. "Embedded Software Manager: 0 now, 2 in 1–2 years"]
- Context (optional): [e.g. "retiring 2028"]

STEPS
1. Resolve each position to Draup's closest role (search the title's core words), the feeder role and the place; say which names were used.
2. One lookup, all positions: talent pool in the place, all experience (95% range, projected growth per year); then again with the minimum-experience band (your minimum up to Draup's top band of 20+ years): the experienced pool.
3. One lookup: hiring difficulty with top two drivers.
4. One lookup, positions and feeder role together: median base pay. A leader median at or below the feeder role's median is a placeholder: say so.
5. How settled: years at current employer for profiles with the title words (none given: the position's name plus "director" and "head of" with its core words), place and minimum experience: median; counts under 2, 2–5, 6–8 and over 8 years.
6. Who is recruiting this layer: top 15 employers posting the role in the place, last 12 months; drop job boards and "confidential" posters, merge duplicates, mark staffing and engineering-services firms, flag out-of-place names "check postings"; keep 5 in-house.
7. Verdict per position, first match wins (editable defaults):
   a. Ready now 1+ and ready in 1–2 years 1+ → Build internally; the market is the fallback.
   b. Ready now 0, and experienced pool under 50 or difficulty Very High (7+) → Critical on both sides: start development now and keep an external watch.
   c. Ready now 0, ready in 1–2 years 0 and experienced pool 50+ → Plan an external search; name step 6's in-house employers.
   d. Otherwise → Build with an external pipeline.
   No bench given: rate the market only (experienced pool 200+ Deep, 50–199 Workable, under 50 Thin). A missing measure can't trigger a rule: write "not checked".

OUTPUT
- Bottom line: 2 sentences: positions covered and the biggest exposure.
- Recommended next step: one action (who, what, by when) and its number.
- "Succession cover": Position | Internal bench | Experienced pool (95% range) | Difficulty (0–10, band) | Verdict.
- "Outside market": Position | Median base pay (USD, salaries) | Median years at employer | Top 3 in-house employers recruiting.
- Gaps: no readiness, performance, mobility or intent-to-move data; profiles are a sample.
- Detail: all-experience pools with growth; tenure counts; staffing and services firms posting.

RULES
- Experienced pools are modelled and profile counts are a sample: never divide one by the other.
- Counts, not percentages, on fewer than 30 profiles or postings; say the sample is thin.
- Difficulty scores within 0.3 points are a tie, even across a band line: say "no meaningful difference" rather than ranking the positions.
- Difficulty scores within 0.3 points are a tie, even across a band line: say "no meaningful difference" rather than ranking the positions.
- No names and no single-profile titles that could identify someone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base in local currency with USD at Draup's rate, 10th–90th percentile, confidence and salary count (under 30 = indicative; Low confidence or 10th = 90th = placeholder, never ranked). Base pay only: not bonus, equity or total compensation.
- People data is aggregate only; never infer ethnicity, nationality, age or other protected traits.
- Job postings cover about the last 12 months; leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Key positions] (up to 3) in [Place], size the experienced outside pool ([Minimum experience], default 12+ years), difficulty, leader pay, tenure and who is recruiting that layer, then set it against my [Internal bench] for a succession-cover verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the position rated Critical, list the development moves that would make one internal candidate ready in 18 months, using "Skills by level for one role".
```

```text
Repeat the outside-market check in our second site and tell me where an external successor is easier to find.
```

```text
Which of the in-house employers recruiting this layer are also where our engineers go? Use "Who we lose to and hire from".
```

```text
Turn the succession cover table into one slide for the talent review.
```

## Tips for better results

- Leader pay often rests on a handful of salaries; treat it as a direction and check your own grade data before quoting it.
- A long median time at the current employer usually means a settled market: plan longer external searches and earlier internal development.
- Run it a few months before the talent review so verdicts can shape development plans, not just record them.
- Use the same title words each year so the tenure counts stay comparable.

## Related prompts

- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [Three-year talent gap for critical roles](../../prompts/09-workforce-planning/three-year-gap.md): For up to 8 role-location lines of a multi-year plan, each line's planned hires against today's talent pool and against the new talent Draup projects the pool will add each year, with hiring difficulty, a Red/Amber/Green gap rating and one lever per stretched line.
- [Market map for a leadership search](../../prompts/07-recruiting-and-sourcing/leadership-market-map.md): A counts-only market map for a senior search: how many people hold the leadership title in a country or metro, which employers and metros hold most of them, how settled they are, which employers are recruiting that layer now, and the senior pay band, with no names.
- [Skills by level for one role](../../prompts/08-skills-and-roles/by-level.md): For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
