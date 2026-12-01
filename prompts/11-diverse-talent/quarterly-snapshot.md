[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Quarterly representation snapshot for key roles

> **One table of women's share (inferred) for up to 4 key roles in 1–2 sites, with movement since last quarter and your own figures against the market, ready for a DEI council pack.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You report to a DEI council or leadership team every quarter and want the external market view for your key roles in one table. Use "Compare gender mix across cities" instead for one role across up to 5 cities, and "Gender mix of a talent pool" for a deep look at one role in one place. | DEI & Early Careers, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Talent supply, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Data Scientist, Product Manager |
| `[Sites]` | Toronto, Austin |
| `[Last quarter's figures]` | Optional: paste last quarter's table from this prompt |
| `[Our figures]` | Optional: Data Engineer Toronto 21%; Product Manager Toronto 35% |
| `[Context]` | Optional: for the Q1 DEI council pack |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI reporting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 Draup roles, e.g. Data Engineer, Data Scientist, Product Manager]
- Sites: [1–2 cities or metro areas, e.g. Toronto, Austin]
- Last quarter's figures (optional): [paste last quarter's table from this prompt; blank = first baseline]
- Our figures (optional): [our women % per role and site from HR data, e.g. "Data Engineer Toronto 21%"]
- Context (optional): [e.g. "Q1 DEI council pack" — skip if you ran the start-here prompt]

STEPS
1. Resolve roles (one search each) and sites to Draup's exact names; say which were used and keep any nearest-role substitute every quarter. First pass: 3 roles × 2 sites (editable default); offer the fourth.
2. For each role and site (one of each per pull), get Draup's gender split: % women, men, unknown. If two sites return an identical split for a role, pull it worldwide once: a match means the site wasn't applied; retry once.
3. For each site, pull Draup's talent estimate for all its roles in one request, for profile counts and refresh dates.
4. Per row: women among known = women ÷ (women + men), and the unknown share.
5. If last quarter's figures are pasted, movement per row in points, first match wins:
   - "Not comparable" if the row's role, site or measure changed, or either quarter is directional;
   - "Up" if +1.0 point or more; "Down" if −1.0 or less (editable defaults);
   - "Steady" otherwise.
6. If our figures are given: ours minus the market, in points.

OUTPUT
- Bottom line: 2 sentences: where the market is most and least balanced, what moved since last quarter (or "first baseline"), and what it means.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Snapshot": Role · Site | Women among known % | Unknown % | Change (pts) | Ours vs market (pts). "–" where an input is missing; * marks directional rows.
- "For the council": 3 bullets: the biggest site gap for one role, the largest move (first run: the least balanced row), and where we sit furthest below the market.
- Gaps: Draup describes the external market, not our workforce, and moves can come from Draup refreshing its profiles. Report our hires, exits and promotions from HR data.
- Detail: profile counts, men %, worldwide checks, refresh dates, and a paste-ready copy of this table.

RULES
- A row under 200 profiles or above 15% unknown (editable defaults) is directional: mark it and give it no movement verdict.
- Never attribute a market move to our programmes; if the refresh date is newer than last quarter's, say the move may partly reflect it.
- Keep the same roles, sites and order every quarter.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "points vs last quarter"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and site I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Sites], show women's share (inferred, among known gender) from Draup in one table, with change since [Last quarter's figures] and [Our figures] against the market; mark thin rows and data refreshes.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the snapshot into one slide for the DEI council with three talking points. Check your Draup licence before publishing Draup data externally.
```

```text
For the row where our figure sits furthest below the market, run "Set a realistic representation goal" for next year's hires.
```

```text
Add a third site, [Site], to the snapshot and keep the same roles.
```

```text
For the least balanced role, run "Women's share by career stage" to see where the share drops.
```

## Tips for better results

- Save each quarter's table where the council can find it; pasting it back next quarter is what makes movement visible.
- Market shares usually move slowly; a steady market with a moving internal figure is often the more interesting story.
- Keep role names and sites identical each quarter; a renamed role breaks the comparison.

## Related prompts

- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.
- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- [Quarterly brand tracker snapshot](../../prompts/10-employer-brand/tracker.md): One dated, paste-ready table of the employer-brand score, review count, five pillars and top "Fix first" theme for you and up to five peers, with the change since the snapshot you last saved.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
