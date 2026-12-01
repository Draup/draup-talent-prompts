[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which industries are hiring more

> **Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Annual planning, choosing which sectors to recruit from or build desks for (agencies), or showing leadership whether a slowdown is your industry or the whole market. Use "Which industries hire for a skill" when you start from one skill or role, "Industry talent snapshot" for a deep look at one industry, and "Industry hiring month by month" when you need one industry's monthly slope. | CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Market]` | India |
| `[Our industry]` | Optional: Insurance |
| `[Context]` | Optional: we are Northwind Health and want to know which sectors our engineers are being pulled into |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my labour-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [a full country name or a metro, e.g. India; or "worldwide"]
- Our industry (optional): [e.g. Insurance]
- Context (optional): [e.g. "we are Northwind Health and want to know which sectors our engineers are being pulled into"]

STEPS
1. Resolve [Market] and [Our industry] to Draup's exact names and say which were used.
2. Pull job postings by industry for the 12 most recent full months and for the 12 before, job portals excluded, narrowed to [Market]. In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards); Professional Services is still ranked as an industry.
3. For each industry work out: postings now, change on the year (%), change against the market (the industry's change minus the market's, in percentage points), share of industry-tagged postings now and the change in that share (percentage points).
4. Label each industry, checked in this order, first match wins (editable defaults): "Small base" if it held under 0.1% of the market's postings in the earlier window (kept out of the rankings); "Gaining" if it beats the market by 5 points or more; "Losing" if it trails by 5 points or more; "Holding" otherwise.
5. If [Our industry] is given: show its rank by size and by change against the market. Then pull the top 6 departments behind postings in [Our industry] and in the 2 largest "Gaining" industries (latest 12 months) and name the departments they share, where competition for our people will be hardest.

OUTPUT
- Bottom line: 2 sentences: is hiring in [Market] growing or shrinking overall, which industries are taking share, and what that means for my plan or desks.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Industries gaining share": Industry | Postings (last 12 months) | Change | vs market (pts) | Share now. Top 8 by change against the market.
- "Industries losing share": same columns, the 5 furthest behind the market.
- "Where we sit" (only if Our industry is given): rank by size, change, change against the market, and the shared departments with the top 2 gainers on 2 lines.
- Gaps: an industry here is the employer's main industry (a bank's technology team counts as banking); postings are demand, not hires; one large employer can swing a small industry.
- Detail: the full table for both windows; in a note, the unassigned share and the all-postings change.

RULES
- Unassigned postings are never ranked; if they are above 30% of all postings (editable default), say industry figures describe only part of the market.
- If more than half of the ranked industries come out "Gaining", say the baseline is unusually weak and name what drives it.
- Mark IT Services, Professional Services and Product Engineering Services as "supplier": their postings often staff work for clients in other industries.
- For any industry whose change is beyond ±25% (editable default), say a few employers may drive it and offer to check its top posters.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and city to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "change vs market, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank every industry in [Market] by job postings, last 12 months vs prior 12: change, change vs the industry-tagged market, share. Show gainers and losers, and where [Our industry] sits and who it competes with.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the top 5 posting employers in the fastest-gaining industry, with staffing firms flagged.
```

```text
Run "Industry talent snapshot" for the industry gaining most share.
```

```text
Repeat this league table for [Second market] and show which industries gain in both.
```

```text
Write a short note for our leadership team explaining whether our hiring slowdown is industry-specific or market-wide.
```

## Tips for better results

- A falling industry can still be gaining share when the whole market is cooling; the 'vs market' column is usually the one leaders need.
- Agencies: industries that are both large and gaining share are the safest new desks; fast growth on a small base is a test-and-learn bet.
- Run it for a country rather than worldwide when your hiring is local; industry mixes differ a lot between markets.

## Related prompts

- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Industry hiring month by month](../../prompts/14-industry-outlook/monthly.md): A 24-month view of one industry's job postings in one country: the trend by quarter, peak and low months, the latest 3 months against the same months a year earlier, a plain verdict on whether hiring has turned, and the departments and employers driving the turn.
- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
