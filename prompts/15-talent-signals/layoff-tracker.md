[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Layoff tracker for an industry or region

> **A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly, or when layoff headlines in your sector pile up and leadership asks what is going on. Use "Talent affected by recent layoffs" instead when you are filling a specific role and want sourcing targets or the timing of each release, and "Industry shifts that change our plan" for a full planning view. | CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Optional: IT Services |
| `[Place]` | Optional: India |
| `[Window]` | Optional: last 90 days |
| `[Our company]` | Optional: Contoso Retail |
| `[Context]` | Optional: we run a technology centre in Bengaluru |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my labour-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry (optional): [e.g. IT Services; give an Industry, a Place or both]
- Place (optional): [a country, region or metro, e.g. India]
- Window (optional): [default the last 90 days; up to 365]
- Our company (optional): [e.g. Contoso Retail; its own news is left out]
- Context (optional): [e.g. "we run a technology centre in Bengaluru"]

STEPS
1. Resolve Industry and Place to Draup's exact names and say which were used.
2. Search Draup news for layoffs in the window, filtered by Industry and Place (up to 20 items), phrased as single-company job cuts or layoff notices. If roundups fill half the rows, run one more search phrased as a company filing a layoff notice at a named site. If fewer than 5 events survive step 3 (editable default), widen once (drop the Industry, or extend the window to 180 days) and say which.
3. Clean before counting. One event = one company's announcement: merge outlets, keeping the earliest capture date. Drop multi-company roundups and "layoff tracker" articles (list the companies they name as uncounted "leads to check"), recaps of earlier-year cuts, stories where the tagged company is not the one cutting, and commentary. List performance-improvement plans, hiring freezes and redeployment-only stories separately as "soft signals".
4. For each event note: jobs cut as reported (number or % of staff), functions, sites, timing (immediate, phased to a stated year, voluntary), reason (cost, AI, restructuring, closure, deal) and capture date. If outlets differ, show the range.
5. For the 4 biggest cutters (rank undisclosed cuts by company size), find the company (parent; if the name returned differs, retry by name) and pull its monthly job postings in Place (or globally), complete months only. Compare the latest month with the average: "still hiring" (at or above average), "holding" (up to 20% below), "hiring slowed" (more than 20% below; editable default), or "no postings data". If one month is above average plus one standard deviation, say it inflates the average.
6. Themes: functions cut most, most common reasons, cities named.

OUTPUT
- Bottom line: 2 sentences: how heavy the cutting is in this market and what it means for our hiring and retention.
- Recommended next step: one action with an owner and a date (e.g. "TA lead opens a talent community for affected engineers") and the event that justifies it.
- "Layoff ledger": Date | Company | Jobs cut, as reported | Functions and sites | Timing. Top 10 by size.
- "Cutting but still hiring?": Company | Postings, latest month vs monthly average | Read.
- "Themes": 3 bullets (functions, reasons, cities).
- "What it means for us": 2 bullets: talent becoming available, and any retention or brand risk for our staff.
- Gaps: news gives no structured layoff counts; announced cuts are plans, not exits; check applications from these companies and our attrition.
- Detail: soft signals; leads to check; dropped items by reason (counts); window and filters.

RULES
- Never add events up into a market total unless every figure is distinct and confirmed; label any sum "sum of reported figures".
- Voluntary schemes and multi-year plans release people slowly: mark them "slow release" (editable default: phased beyond 6 months).
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, industry and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut, as reported, captured Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup layoff tracker for [Industry] in [Place], last [90] days: deduplicated ledger with jobs cut as reported, functions, sites and timing, whether the top cutters are still hiring, themes, and what it means for our plan.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Talent affected by recent layoffs" for Data Engineer in the same place, using the top three cutters.
```

```text
Extend the ledger to the last 12 months and show which companies cut more than once.
```

```text
Which functions in our own company overlap with the functions being cut here?
```

```text
Turn the ledger and themes into a half-page note for our CHRO. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give both an industry and a place when you can; a place alone pulls in every sector and makes the ledger noisy.
- Cutting and hiring at the same time is common: companies often cut one skill set while recruiting another, so read the functions, not just the totals.
- Phased programmes mean most affected employees may still be in post for months; time outreach to the phases, not the headline.

## Related prompts

- [Hiring pace alerts for my watch-list](../../prompts/15-talent-signals/hiring-pace-alerts.md): For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- [Turn a news item into actions](../../prompts/15-talent-signals/signal-to-action.md): For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
