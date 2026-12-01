[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Quarterly TA review with market context

> **A quarterly page for the CHRO and finance that sets your hires, days to fill and agency share for up to 4 roles against what the market did in the same quarter, so every result is read as a market headwind, a market tailwind, a real gain or a process issue.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| In the first two weeks after a quarter closes, before the TA business review with the CHRO, CFO or operations leaders. Use "Monthly scorecard for my critical roles" for the monthly look forward, "Market problem or our process?" to dig into one slow req with its funnel, and "Monthly talent market pulse for the CHRO" for an industry news view without your own results. | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Hiring demand, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Denver, Colorado |
| `[Quarter]` | July–September 2026 |
| `[Our results]` | Registered Nurse: 210 hires, 47 days, 18% agency (last year 240, 41 days, 22%) |
| `[Context]` | Optional: nurse pay up 4% in April; a new hospital opened nearby in June |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my TA analyst preparing the quarterly review for the CHRO and finance. Use Draup for Talent for every market fact; the TA results are mine.

INPUTS (edit these)
- Place: [one metro or country, e.g. Denver, Colorado]
- Quarter: [last complete quarter, e.g. July–September 2026]
- Our results: [up to 4 roles, each with hires, median days to fill and agency share of hires, this quarter and the same quarter last year, e.g. "Registered Nurse: 210 hires, 47 days, 18% agency (last year 240, 41 days, 22%); Medical Coder: 14, 39 days, 0% (12, 44 days, 0%)"]
- Context (optional): [e.g. "nurse pay up 4% in April; a new hospital opened nearby in June"]

STEPS
1. Resolve the place and roles; map job families to the nearest Draup role, flagging approximate matches. Over 4 roles: take the 4 with most hires and offer to continue.
2. Per role, one lookup: monthly postings in the place from the start of the same quarter last year to the end of this quarter, re-sorted by month. Market change = this quarter vs the same quarter last year; also vs the previous quarter. Print windows.
3. Hiring difficulty for all roles in one lookup (on Draup's 0–10 scale), band and top driver.
4. For the 2 roles with the highest agency share: the quarter's postings, job portals excluded, all industries summed (unassigned included), and the same for Draup's "Recruitment & Staffing Services" sub-industry. Market staffing share = staffing ÷ all, shown as "at least X% of postings, not hires": staffing firms without an industry tag sit in the unassigned bucket, so print that bucket's share too.
5. Our change vs the same quarter last year; under 10% (3 points for shares) = "steady" (editable defaults).
6. Days-to-fill read (first match wins; editable defaults):
   - Too thin: under 50 market postings in either quarter.
   - Steady: our days steady (step 5).
   - Market headwind: our days worse, market postings up 10%+.
   - Our process: our days worse, market postings flat or down.
   - Market tailwind: our days better, market postings down 10%+.
   - Real gain: our days better, market postings flat or up (flat = within 10% either way).
7. Agency read (editable default): our agency share 5+ points above the market staffing share = "room to convert"; otherwise "in line with the market". If the unassigned bucket is over 30% of postings (editable default), add that "room to convert" may be overstated.

OUTPUT
- Bottom line: 2 sentences: which results the market explains and which are ours to own or claim.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Our results against the market": Role | Our days (change) | Market postings (change vs last year) | Difficulty (band) | Read.
- Table "Agency use": Role | Our agency share (change) | Market staffing share (at least) | Read.
- "For finance": 3 bullets, one number each.
- Gaps: postings are not hires and include reposts; Draup has no time-to-fill, offer or agency-spend data: those come from your ATS and invoices.
- Detail: monthly postings and drivers.

RULES
- Never credit the team with a gain the market explains: "Market tailwind" stays labelled as such.
- A month 40%+ above the window's monthly average is a spike: say whether the read changes without it.
- Name any context I give beside the rows it may explain; never treat it as proven.
- Missing difficulty or postings: read "unknown", never a verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check that every role I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Leave out job boards and aggregators, flag staffing firms. Growth comes from two explicit windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 points are a tie. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Our results] in [Place], [Quarter]: set our days to fill and agency share against market postings vs a year ago, hiring difficulty and staffing share, and read each as headwind, tailwind, real gain or process.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn this review into three slides for the CFO: results, what the market explains, and what we will change next quarter.
```

```text
For each role read as "Our process", list the funnel stages to check first and the Draup figure that shows the market loosened.
```

```text
Rerun the review against the previous quarter instead of the same quarter last year.
```

```text
For the role with "room to convert", show whether a direct hire or an agency hire makes sense for the next openings.
```

```text
Write a 120-word note to the CHRO summarising which results we can claim and which the market gave us.
```

## Tips for better results

- Bring the same four roles every quarter so the trend in the reads, not just one quarter, shows up in the review.
- A "Market tailwind" quarter is a good time to bank process changes: when the market tightens again, the gain you made yourselves is the part that stays.
- Agency share of hires is usually best taken from vendor invoices rather than the ATS source field, which is often left blank.

## Related prompts

- [Monthly talent market pulse for the CHRO](../../prompts/17-executive-briefings/monthly-pulse.md): A one-page monthly pulse for your industry and main country: layoffs and site openings at peers (deduplicated, as reported), demand for your key roles this month vs a year ago, a Loosening / Tightening / Mixed call, and three implications for hiring, retention and pay.
- [Quarterly talent review for my business unit](../../prompts/17-executive-briefings/bu-quarterly-review.md): A fixed-layout quarterly talent pack for one business unit: the function's hires, exits and net by quarter and year, where its leavers went, external difficulty and pay for its 3 critical roles, who else is hiring them, a status per section and three asks for the BU leader.
- [Monthly scorecard for my critical roles](../../prompts/06-hiring-demand/critical-roles-scorecard.md): One monthly page for up to 4 critical roles in one market: posting momentum against a year ago, hiring difficulty, your pay against the median, who is hiring now and an Act now / Watch / Hold priority for each role.
- [Market problem or our process?](../../prompts/02-hiring-difficulty/market-or-process.md): A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
