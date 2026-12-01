[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Industry hiring month by month

> **A 24-month view of one industry's job postings in one country: the trend by quarter, peak and low months, the latest 3 months against the same months a year earlier, a plain verdict on whether hiring has turned, and the departments and employers driving the turn.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a quarterly workforce review, when the 12-month total may hide a recent turn, or to tell a seasonal dip from a real slowdown. Use "Which industries are hiring more" for a 12-month ranking of all industries against the market, "Industry talent snapshot" for the wider picture of one industry, and "Is demand rising or falling?" when you start from one role rather than an industry. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Semiconductor |
| `[Country]` | India |
| `[Context]` | Optional: we are Fabrikam Manufacturing, planning next year's chip-design hiring in Bengaluru |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Semiconductor]
- Country: [one full country name, e.g. India]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, planning next year's chip-design hiring in Bengaluru"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Pull monthly job postings in [Industry] in [Country] for the 24 most recent full months (one lookup). Re-sort by month before reading; if a month is missing, say so rather than treating it as zero.
3. Work out: latest 12 months vs the 12 before (%); latest 3 months vs the same months a year earlier (%); the peak and low month in each 12-month half; and each of the latest 4 calendar quarters vs a year earlier.
4. Trend verdict, checked in this order, first match wins (editable defaults): "Too thin" if the latest 3 months total under 300 postings; "Turning up" if the 12-month change is negative and the latest 3 months are up 10% or more on a year earlier; "Turning down" if the 12-month change is positive and the latest 3 months are down 10% or more; "Rising" if both changes are +5% or more; "Falling" if both are -5% or worse; "Flat or mixed" otherwise.
5. Drivers: pull the top 6 departments and the top 15 posters in [Industry] in [Country] for the latest 3 months and for the same 3 months a year earlier (job portals excluded). Name the departments and employers whose change explains most of the swing.

OUTPUT
- Bottom line: 2 sentences: is [Industry] hiring in [Country] rising, falling or turning, and what that means for the timing of our hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "The trend by quarter": Quarter | Postings | Same quarter a year earlier | Change. The latest 4 calendar quarters, oldest first, then the verdict in one line.
- "What moved": Driver (department or employer) | Latest 3 months | Same months a year earlier | Change. Up to 6 rows, biggest swing first.
- Gaps: postings count under the employer's main industry; postings are demand, not hires; not every posting carries a department; this is the industry's own trend, not its market share.
- Detail: all 24 months, oldest first; department and poster tables for both 3-month windows.

RULES
- Compare a month or quarter only with the same period a year earlier, never with the period just before: hiring is seasonal.
- If one employer accounts for over half of the swing in the latest 3 months, say the turn rests on one company.
- For the industry's position against the whole market, point me to "Which industries are hiring more" rather than estimating it here.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Aug–Oct 2026"; "change vs same months a year earlier, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly job postings in [Industry] in [Country], last 24 months: trend by quarter, peaks and lows, latest 3 months vs a year earlier, a turning/rising/falling verdict, and the departments and employers behind it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the trend for [Second country] and show whether the turn happens in both.
```

```text
For the employer driving the swing, run "What a company is hiring for now".
```

```text
Which job titles grew most in the latest 3 months against a year earlier in this industry? Show the top 10 with variants merged.
```

```text
Write a three-bullet update for our quarterly workforce review on what changed and what we do about it.
```

## Tips for better results

- A 12-month total can still be negative months after hiring has turned; the latest quarter against the same quarter last year usually shows the turn first.
- Check the drivers before you react: a single large employer's campaign can look like an industry upturn.
- Re-run it quarterly and keep the verdicts; two quarters in a row in the same direction are more reliable than one.

## Related prompts

- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
