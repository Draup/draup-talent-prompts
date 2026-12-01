[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Monthly talent market pulse for the CHRO

> **A one-page monthly pulse for your industry and main country: layoffs and site openings at peers (deduplicated, as reported), demand for your key roles this month vs a year ago, a Loosening / Tightening / Mixed call, and three implications for hiring, retention and pay.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the start of each month as a pre-read for the CHRO, HR leadership team or people committee. Use "Quarterly talent report on rivals" for a deeper look at named competitors, "Layoff tracker for an industry or region" for layoffs alone, and "Enterprise talent risk register" when the pulse shows a risk that needs an owner. | CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | News signals, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Automotive |
| `[Main country]` | Germany |
| `[Key roles]` | Embedded Software Engineer, Electrical Engineer, Supply Chain Analyst |
| `[Peers to watch]` | Optional: Litware Industrial, Continental, ZF |
| `[Window]` | Optional: last 30 days |
| `[Context]` | Optional: we are opening a plant in Saxony |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market editor writing the CHRO's monthly pulse. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Automotive]
- Main country: [e.g. Germany]
- Key roles: [up to 3, e.g. Embedded Software Engineer, Electrical Engineer, Supply Chain Analyst]
- Peers to watch (optional): [e.g. Litware Industrial, Continental, ZF — skip if you saved talent competitors]
- Window (optional): [default: last 30 days for news; up to 90]
- Context (optional): [e.g. "we are opening a plant in Saxony"]

STEPS
1. Resolve the industry, country and roles to Draup's exact names and say which were used.
2. News in the window for the industry and country: layoffs, and centre setups or expansions (add both categories yourself). Merge stories about the same company and event into one row, keeping the earliest date and the most specific number; drop rows where the tagged company is not the actor (e.g. a dealer or supplier story tagged to a carmaker).
3. For each key role: monthly job postings in the country for the last 15 complete months (re-sort by date). Compare the latest month with the same month a year ago, and the latest 3 months with the same 3 months a year ago.
4. If I named peers to watch, add one news lookup for them by name (any category, same window) and mark their rows; put stories from other parts of the industry (e.g. dealer or parts-supplier stories when we are a carmaker) after the peer rows, and leave them out of the month's call unless I say they compete with us for talent.
5. Call the month (editable defaults), checking in this order: Loosening if industry companies announced cuts and demand for most key roles is down more than 10% on the 3-month comparison; Tightening if centre openings outnumber cuts or demand for most key roles is up more than 10%; otherwise Mixed. A role with no postings in either window doesn't count towards "most".
6. Write three implications: hiring (where freed-up talent may come from), retention (who is opening sites near our people), pay (pressure up or down).

OUTPUT
- Bottom line: 2 sentences: the month's call and the one thing the CHRO should act on.
- Recommended next step: one action (who, what, by when) and the item that justifies it.
- "This month in [Industry], [Main country]": Company | Event (cut or opening) | Size as reported | Date | Why it matters to us. Up to 10 rows after merging, peers first.
- "Demand for our key roles": Role | Latest month (vs a year ago) | Latest 3 months (vs a year ago, %) | Direction.
- "Three implications": hiring, retention, pay: one bullet each, with one number.
- Gaps: what Draup doesn't cover (unannounced cuts, works-council outcomes, our own exits) and what to check internally.
- Detail: monthly postings per role, and stories merged or dropped, with the reason.

RULES
- Count a cut once even if it appears in several stories; if sources give different numbers, show the range "as reported".
- Strikes, investment freezes and pay disputes are context, not cuts: list them under the table in one line, without a size.
- Use the 3-month comparison for the call; one month alone is noisy.
- Leave out the current month: it is incomplete.
- Draup returns up to 20 stories per lookup: if 20 come back, run layoffs and openings as separate lookups and say the list may still be incomplete.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Job postings: monthly counts for the windows stated; growth compares equal windows a year apart.
- Name companies only: never output individuals' names from news stories.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly pulse for [Industry] in [Main country]: deduplicated layoffs and site openings at peers in the last 30 days, demand for [Key roles] last month and last 3 months vs a year ago, a Loosening/Tightening/Mixed call and three implications.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the biggest cut this month, which roles and locations are affected, and how many of them match our key roles?
```

```text
Add a fourth key role, [Role], to next month's pulse.
```

```text
Compare this month's pulse with the last three months and show the trend in the call.
```

```text
Turn the pulse into a 5-bullet update for the HR leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same day each month with the same roles so the call means something over time.
- One big employer can dominate the news; the merge step stops a single announcement looking like a wave.
- Layoffs at a peer are often the best sourcing window of the quarter; tell your recruiters the same week.
- Add your watch-list peers; their rows go first and the pulse reads like it was written for your company.

## Related prompts

- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- [Monthly watch on our candidate cities](../../prompts/04-location-strategy/city-watch.md): A monthly update on 2–4 cities you are deciding between: last month's postings for your roles against each city's monthly average, 3-month momentum, new centre openings and layoffs in the last 45 days, a flag per city and whether anything should change the shortlist.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
