[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is a rival growing or shrinking?

> **A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You hear a rival is cutting or on a hiring spree and want to see it in the numbers. Use "Which cities a rival is growing in" for the split by metro, and "Hiring and attrition rates vs rivals" to compare several companies on one line. | Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | Everyone | 2–4 min | Talent flow, Company workforce, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival]` | lamnapharma.com |
| `[Location]` | Optional: United States of America |
| `[Job family]` | Optional: Software Developers |
| `[Months]` | Optional: 24 |
| `[Context]` | Optional: we heard they cut field sales |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. lamnapharma.com]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Job family (optional): [e.g. Software Developers; default: all]
- Months (optional): [e.g. 24; up to 36]
- Context (optional): [e.g. "we heard they cut field sales"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name.
2. Pull its profile (reported headcount).
3. Pull its month-by-month talent flow for the [Months] ending about 3 months ago, with my filters: hires, exits, net change and tracked workforce per month. Split into the latest 12 months and the 12 before.
4. For each 12-month period compute hires, exits, net, tracked workforce at start and end, and growth %. Starting workforce = first month's tracked workforce minus that month's net change. Coverage = latest tracked workforce ÷ reported headcount, from an unfiltered pull if I set filters.
5. Flag stand-out months: exit spikes (exits at least 1.5× the median month) and hiring freezes (hires at most half the median month) (editable defaults). If one month's exits exceed 3× the median, check that period's top destinations: a spike landing mostly at a sister or parent company is an entity change, not a layoff.
6. Pull news from the last 365 days where the rival is the actor: layoffs, restructuring, closures, acquisitions.
7. Match each stand-out month with news dated within 2 months either side. News dated after the flow window has not reached the numbers yet: list it separately.

OUTPUT
- Bottom line: 2 sentences: growing, flat or shrinking, how fast, and what it means for recruiting from this rival.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Two-year view": Period | Hires | Exits | Net | Growth %. Rows: earlier 12 months, latest 12 months.
- "Months that stand out": Month | Hires | Exits | Likely cause (news match, or "no news found"). Up to 6 rows.
- "News not yet in the numbers": up to 4 bullets: date, what happened, as-reported job numbers.
- Gaps: what Draup can't see (which teams were cut) and what to check (your applicant flow from this rival).
- Detail: full month table: Month | Hires | Exits | Net | Tracked workforce; window; reported headcount; coverage.

RULES
- Call the rival "shrinking" only if tracked workforce fell 2% or more over the latest 12 months, "growing" if it rose 2% or more, otherwise "flat" (editable default).
- Never call a spike a layoff unless news supports it; otherwise write "unexplained exit spike".
- If coverage is under 30%, keep the direction but drop size claims.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, Mar [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never use months after it. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. A place filter keeps only moves with a recorded location: say what share of all exits it holds. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Rival] growing or shrinking? Draup monthly hires, exits and tracked workforce for 24 months to about 3 months ago, latest year vs prior year, spike months matched to layoff news, plus news not yet in the numbers.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Which cities a rival is growing in" for this rival to see where the cuts landed.
```

```text
Run "Where a rival's leavers go" for the same rival and window.
```

```text
Repeat the trend for Software Developers only and compare it with the company-wide line.
```

```text
Write a three-line note for our recruiting leads on what this means this quarter. Check your Draup licence before publishing Draup data externally.
```

```text
Add this rival to "Quarterly talent report on rivals" so the trend is tracked every quarter.
```

## Tips for better results

- Talent flow lags about 3 months, so a layoff announced last month usually shows up in the next refresh; the news section bridges the gap.
- If a big exit spike lines up with a spin-off or reorganisation, check where people went before calling it a layoff.
- Low coverage is common for companies with large frontline or field workforces; the direction is still useful, the size less so.

## Related prompts

- [Which cities a rival is growing in](../../prompts/05-talent-competitors/growth-by-city.md): The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
