[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Track our critical pools quarter on quarter

> **A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter, for the handful of pools your plans depend on, or before a quarterly business or site review. Use "Supply risk at our existing sites" for a one-off Red/Amber/Green risk read with your headcount, "Size several roles across several places" for a first sizing with no history, and "Quarterly representation snapshot for key roles" for the gender view. | Workforce Planner & People Analytics, Location Strategy & GCC, HR Business Partner | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Pools to track]` | Data Engineer in Lisbon; Data Scientist in Lisbon; Cyber Security Engineer in Pune; Data Engineer in Poland |
| `[Last quarter's figures]` | Optional: Data Engineer, Lisbon: 2,400 (2,270–2,530), 9.1%/yr, 30 Aug |
| `[Context]` | Optional: Northwind Health reviews its Lisbon and Pune hubs every quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Pools to track: [4–6 role and place pairs, e.g. Data Engineer in Lisbon; Cyber Security Engineer in Pune; Data Engineer in Poland]
- Last quarter's figures (optional): [last run's "Paste next quarter" lines, or per pair: estimate, 95% range, growth/yr (projected), run date, e.g. "Data Engineer, Lisbon: 2,400 (2,270–2,530), 9.1%/yr, 30 Aug"]
- Context (optional): [e.g. "Northwind Health reviews its Lisbon and Pune hubs every quarter"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. A pair whose name resolves differently from last quarter is "not comparable". First pass: 6 pairs, up to 5 places; offer the rest.
2. Pull the talent estimate once per place for all its roles (never two places in one lookup; a combined pull adds them): estimate, 95% range, projected supply growth, relative standard error, profiles, and Draup's refresh dates for the estimate and the growth forecast.
3. Match each pair to last quarter's figures. With none pasted, call this the baseline run and skip to the "Paste next quarter" lines.
4. Change = new − old estimate, in people and %.
5. One call per pair; first match wins:
   a. "Not sized" ("< 50" or masked); say if it was sized last quarter.
   b. "No refresh": estimate unchanged and Draup's refresh date no later than last quarter's run.
   c. "Real rise" or "Real fall": new estimate outside last quarter's 95% range.
   d. No old range pasted: a 10%+ change is "Possible change", less is "Within noise (unverified)" (editable default).
   e. Otherwise "Within noise".
6. Forecast revision: growth/yr (projected) moved 1 percentage point or more, or changed sign: "Forecast revised up" or "down" (editable default). If Draup's growth refresh date hasn't moved, say so. Missing growth is "unknown", never zero.

OUTPUT
- Bottom line: 2 sentences: which pools really moved, which only wobbled, and what that means for our plans.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Quarter on quarter": Pool (role, place) | Now (95% range) | Change vs last quarter | Call | Growth/yr now (vs last). Real changes first.
- "Paste next quarter": one line per pair, ready to copy: role | place | estimate | 95% range | growth/yr (projected) | today's date | Draup refresh month.
- Gaps: what Draup doesn't show (why a pool moved; growth is a forecast) and what to check internally (your attrition and time-to-fill for the same pools).
- Detail: each pair's relative standard error, profiles and refresh dates.

RULES
- If every pair in one country moves the same way after the same refresh, say it may be a data refresh, not a market shift.
- Mark low precision (relative standard error above 20% or under about 100 profiles; editable defaults), e.g. "Real fall (low precision)".
- Compare like with like: same role name, place level and filters as last quarter.
- Never add pools across roles or places.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year, projected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Track [Pools to track] against [Last quarter's figures]: each pool's change with a real-change-or-noise call (outside last quarter's 95% range), growth-forecast revisions and Draup's refresh dates, plus lines to paste next quarter.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the pool that really fell, split it into junior, mid and senior bands to see which level is thinning.
```

```text
For every Real fall, check whether hiring difficulty for that role and place has moved too.
```

```text
Add [Role] in [Place] to the tracker as a baseline row and give me the updated paste block.
```

```text
Turn this into a five-line note for our quarterly workforce review.
```

## Tips for better results

- Keep the paste block with your quarterly pack; the read is only as good as last quarter's figures.
- A pool that moves inside its old range is usually noise; resist re-planning on it.
- When many pools move together straight after a Draup refresh, a methods or source update is often the cause; check one pool against your own data before acting.

## Related prompts

- [Supply risk at our existing sites](../../prompts/01-talent-supply/site-risk.md): A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Quarterly representation snapshot for key roles](../../prompts/11-diverse-talent/quarterly-snapshot.md): One table of women's share (inferred) for up to 4 key roles in 1–2 sites, with movement since last quarter and your own figures against the market, ready for a DEI council pack.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
