[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Leadership shake-ups at my watch-list

> **Counts of senior leadership appointments, promotions and departures announced at up to 8 companies over the last quarter, by function and level, with the patterns worth acting on (for example a new technology or HR head) and what each may mean for their hiring. No names.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, or before a talent strategy review. Use "Leader moves in my function at rivals" instead to count leader moves in one function (HR and talent acquisition, for example) from Draup's leadership-profile data, and "Weekly talent sweep of my competitors" for this week's items across all signal types. | CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | southridgeservices.com, wingtipservices.com, treyservices.com, litwareservices.com, proseware-services.com |
| `[Window]` | Optional: last 90 days |
| `[Functions to watch]` | Optional: technology, HR, finance and business-unit heads |
| `[Context]` | Optional: we compete with these firms for delivery and engineering talent |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my leadership-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [up to 8 websites, e.g. southridgeservices.com, wingtipservices.com, treyservices.com, litwareservices.com, proseware-services.com — skip if you saved talent competitors with the start-here prompt]
- Window (optional): [default the last 90 days; up to 365]
- Functions to watch (optional): [default C-level, technology, HR and talent, finance, sales, and business-unit or country heads]
- Context (optional): [e.g. "we compete with these firms for delivery and engineering talent"]

STEPS
1. Find each company by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. List any you could not match.
2. Search Draup news for leadership changes at the companies over the window, in batches of 5 companies (up to 20 items per batch). If a batch returns the full 20, split it once and say so; any company still without a kept item gets one search of its own.
3. Clean: merge the same appointment from several outlets; drop posts below vice-president or function-head level (directors only if they head a business, country or function); drop items where the watch-list company is only mentioned (e.g. a former employee joining an unrelated firm) and check each move's direction; keep sister companies, joint ventures and separately listed units out of the parent's counts; drop re-reported announcements, interviews, commentary, speaker lists and board (non-executive) appointments.
4. Code each kept change: company, level (C-level; function, business-unit or country head; vice-president), function, direction (hired from outside, promoted internally, departed, executive-committee reshuffle, not stated), interim or permanent, capture date. Note any new unit created (e.g. a new capability-centre or AI business line).
5. Count by company and by function, and flag patterns: two or more senior changes in one function at one company; a C-level change; a new HR, talent or learning head; a new unit; several outside hires from the same industry, or several senior departures to one company.
6. For each pattern add a short reading labelled "interpretation" (e.g. a new technology head often precedes a reorganisation or hiring push; a finance-led change alongside cost programmes can precede cuts; a new HR head often changes recruiting partners).

OUTPUT
- Bottom line: 2 sentences: where leadership is changing most and what that may mean for competition for our talent.
- Recommended next step: one action with an owner and a date (e.g. "TA lead tracks this company's technology postings for 8 weeks") and the count behind it.
- "Leadership changes": Company | Senior changes | Hired from outside | Promoted | Departed. One row per company, window totals.
- "Patterns worth acting on": Company | Pattern | Date(s) | What it may mean (interpretation). Up to 5, Functions to watch first.
- Gaps: news covers announced moves only.
- Detail: changes by function per company; sister-unit and joint-venture items kept apart; dropped items with counts by reason.

RULES
- The pattern thresholds in step 5 are editable defaults.
- Promotions are internal mobility, not turnover; keep them out of departure counts.
- If any search hit the 20-item cap, call that company's counts "at least".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "senior changes, 30 Aug–28 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company with no items is listed as "no announced changes found", not dropped.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. If sources conflict, say so.
- Leadership news is aggregate only: counts by level, function and direction. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup count of senior leadership changes at [Companies], last [90] days: appointments, promotions and departures by function and level (no names), patterns worth acting on, and what each may mean for their hiring.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Leader moves in my function at rivals" for HR and talent acquisition at the two companies with the most HR changes.
```

```text
For the company with a new technology leader, run "Hiring pace alerts for my watch-list" next month to see whether postings move.
```

```text
Repeat this for the last 12 months and show which companies changed leadership in the same function twice.
```

```text
Summarise the patterns in three bullets for our CHRO. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Leadership news is full of repeats from different outlets; the counts are only meaningful after duplicates are merged.
- Big groups have many separately listed units and joint ventures that share the parent's name; keeping them apart avoids overstating churn.
- A pattern is a prompt to watch, not a conclusion: check the company's postings over the following months before acting.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Leader moves in my function at rivals](../../prompts/05-talent-competitors/function-leader-moves.md): Counts of leadership hires, exits and promotions in one function (HR and talent acquisition, engineering, product or any other) at up to 3 rivals over the last year, where departing leaders went, whether their teams followed, and what the pattern may signal. No names.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
