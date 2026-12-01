[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Revenue per employee against peers

> **A board-ready page comparing revenue and EBITDA per employee with up to 2 peers (a third on request), next to each company's revenue growth and workforce growth, with a verdict on whether headcount is growing faster than the business.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an annual operating-plan or headcount-budget discussion, or when the board or CFO asks "are we carrying more people than our peers?". Use "Board workforce scorecard against peers" for hiring, exit and brand measures, and "How fast are peers growing this function?" when the question is one function's growth rather than the whole company. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 2–4 min | Company workforce, Business context, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Peers]` | litwarehealth.com, cityhospitalgroup.org |
| `[Context]` | Optional: our HR system shows 38,500 employees incl. contractors; we sold a regional unit in January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics lead preparing a board page on workforce productivity. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites in the first pass, e.g. litwarehealth.com, cityhospitalgroup.org — skip if you saved talent competitors; offer a third peer at the end]
- Context (optional): [e.g. "our HR system shows 38,500 employees incl. contractors; we sold a regional unit in January"]

STEPS
1. Find each company by website; if the match is a subsidiary, brand or different organisation, retry once by name, show both and ask me.
2. Per company: reported headcount and sub-industries; latest revenue and EBITDA with year-on-year growth, financial year and rate to USD.
3. Per company: monthly talent flow for the 12 months ending about 3 months ago: starting tracked workforce (first month minus its net change), ending, and the largest month of exits.
4. Compute: revenue and EBITDA per employee (USD thousands, ÷ reported headcount); tracked workforce growth %; growth gap = revenue growth − workforce growth (points); coverage = ending tracked ÷ reported headcount.
5. If one month's exits exceed 3 times the company's median month (editable default), check where they went: a one-way move to one organisation (sale, transfer, outsourcing) is shown separately, with growth given with and without it; the verdict uses "without".
6. Verdict per company (editable defaults), checked in this order, first match wins:
   - "Data gap" if revenue or reported headcount is missing, or coverage is under 30% (common for mutual and privately held insurers: offer to use figures I give in Context, labelled "user-supplied"), or its financial year is more than one year older than the others';
   - "Contracting" if revenue growth is below 0;
   - "Adding people faster than revenue" if the growth gap is −3 points or lower;
   - "Scaling efficiently" if the growth gap is +3 points or higher;
   - otherwise "In step".
7. Rank revenue per employee; within 5% (relative) = same rank, "in line"; Data gap = unranked.

OUTPUT
- Bottom line: 2 sentences: where we sit on revenue per employee and growth discipline against these peers, and what it means for next year's headcount plan.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Productivity and growth": Company (rank) | Revenue per employee (USD k, FY) | EBITDA per employee (USD k, FY) | Revenue growth vs tracked workforce growth (%, FY / 12 months to [month]) | Verdict. Us first.
- "So what": 3 bullets: fact → implication for the board.
- Gaps: contractors and outsourced staff are outside reported headcount (outsourcing raises revenue per employee); business mix changes staffing needs; workforce cost and our HR-system headcount are internal.
- Detail: per company headcount (reported, tracked start and end), coverage, revenue and EBITDA (local and USD), largest exit month, any one-way move.

RULES
- Revenue per employee mixes a financial year with a headcount of unstated date, and tracked growth covers a different 12 months: print the year or window in every column header and never present the growth gap as exact.
- When peers' sub-industries differ from ours, say so beside the table and treat a revenue-per-employee gap under 15% (editable default) as explained by mix, not efficiency.
- Coverage under 30%: show that company's workforce growth as "directional" and give it no verdict beyond "Data gap".
- Keep our HR-system figures (from Context) out of the table; mention them once under Gaps.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; a missing company means Draup didn't recognise it or has no data, not zero: retry once, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Talent flow counts job moves, not people: print the window. Financial figures follow each company's fiscal calendar; convert to USD at Draup's own rate.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare revenue and EBITDA per employee for [Our company] and [Peers] (up to 2), with each company's revenue growth against its tracked workforce growth, and say who is adding people faster than revenue.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a third peer and keep the same windows and verdict rules.
```

```text
For the peer with the highest revenue per employee, show which functions' job postings rose or fell over the last 12 months.
```

```text
Turn this into one slide for the board: one headline, the table and three bullets.
```

```text
Show how many people each peer's workforce gained or lost to us over the same 12 months.
```

## Tips for better results

- Revenue per employee is most useful against peers with a similar business mix; a reinsurer or a health plan often staffs very differently from a property insurer.
- Pair this page with your own HR-system headcount, including contractors, before drawing conclusions about efficiency.
- Run it once a year with the same peers so the growth gap becomes a trend the board recognises.

## Related prompts

- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Assemble the quarterly board talent pack](../../prompts/17-executive-briefings/board-talent-pack.md): A two-page quarterly board pack on fixed windows: a scorecard of you against 2 peers (hiring, exits, growth, postings), a market call, three rated talent risks, the quarter's events and three asks, under a single Bottom line.
- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [Workforce moves at two peer companies](../../prompts/13-company-workforce/peer-moves.md): A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
