[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Board workforce scorecard against peers

> **A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter, as the standing people-KPI page in a board or people-committee pack, with the same peers and layout each time. Use "Quarterly talent report on rivals" for the quarter's events and the talent flow between you and named rivals, and "Hiring and attrition rates vs rivals" for a deeper rates analysis corrected for internal and acquisition moves, and "Assemble the quarterly board talent pack" to combine a shorter scorecard with the market call and risk ratings in one pack. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 6–10 min | Talent flow, Company workforce, Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Peers]` | cvshealth.com, elevancehealth.com, centene.com |
| `[Previous scorecard (optional)]` | paste last quarter's table |
| `[Context (optional)]` | our HR system shows 9% voluntary attrition |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my people-analytics lead building the board's standing workforce scorecard. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [2–3 websites, e.g. cvshealth.com, elevancehealth.com, centene.com — skip if you saved talent competitors]
- Previous scorecard (optional): [paste last quarter's table to show movement]
- Context (optional): [e.g. "our HR system shows 9% voluntary attrition"]

STEPS
1. Find each company by website; if a match is a subsidiary, fund, brand or different organisation, retry by name, show both and use the parent. First pass: us and 2 peers; then offer the third.
2. Per company: reported headcount, then the month-by-month talent flow for the default window. Sum hires and exits. Starting workforce = first month's tracked workforce minus that month's net change; ending = last month's. If one month's exits are more than 3 times that company's median month (editable default), check where those people went: a one-way move to one organisation (a sale, transfer or outsourcing deal) is shown below the table, and exit rate and growth are given with and without it; rank on the "without" figures.
3. Per company: hiring rate = hires ÷ average of starting and ending workforce × 100; exit rate = exits ÷ the same base × 100; workforce growth = (ending − starting) ÷ starting × 100; coverage = ending ÷ reported headcount.
4. Postings for all companies together, last 12 complete months and the 12 before (two lookups). Keep only rows exactly matching a Draup name; list similar names dropped (regional units, agents).
5. Employer-brand score per company: keep only the 0–10 index, the review count and the lowest-scoring pillar.
6. Rank exit rate (lowest = 1), brand score (highest = 1) and postings change (highest = 1); show hiring rate and growth unranked, as context.
7. With a previous scorecard, add an arrow per cell (up, down, or flat within the tie rules).

OUTPUT
- Bottom line: 2 sentences: where we lead and lag these peers (an unranked measure may lead), and the one measure the board should watch.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Scorecard": Measure | Us (rank) | Peer 1 | Peer 2 | Peer 3. Fixed rows: hiring rate %; exit rate %; workforce growth %; postings, last 12 months (change %); employer-brand score (reviews).
- "So what": 3 bullets, one per biggest gap: fact → implication.
- Gaps: tracked rates are for comparing companies; they don't replace our HR-system attrition (voluntary, regretted), aren't corrected for acquisitions or internal transfers, postings aren't hires, and brand scores can include reviews of agents or similarly named organisations.
- Detail: per company hires, exits, starting and ending tracked workforce, reported headcount, coverage; postings in both windows; names dropped; windows.

RULES
- Keep measures, order and peers fixed each quarter; flag any change above the table.
- Ties (editable defaults), each company against the leader: rates within 10% (relative), growth within 1 point, brand scores within 0.3, postings changes within 5 points: same rank, "in line".
- Coverage under 30%: show that company's rates as "directional", unranked.
- Latest month's hires under half the five-month average: say recent months are still filling in. A month with hires over twice that company's median month is usually a graduate or intern intake: name it under the table and keep it in the rate.
- A missing measure: "Not in Draup", unranked; never rank it first.
- Keep our HR-system figure (from Context) out of the table; mention it once with the Gaps caveat.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage (people tracked at the whole company ÷ reported headcount); warn under 30%. No percentages on fewer than 30 moves.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Board scorecard for [Our company] vs [Peers]: tracked hiring rate, exit rate, workforce growth, postings (12 months, year-on-year change) and employer-brand score with reviews; same layout every quarter, ranks, movement and three so-whats.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Peer] as the third peer and re-rank every measure on the same rules.
```

```text
For the measure where we lag most, show the month-by-month hires and exits behind it for us and the best peer.
```

```text
Correct the hiring and exit rates for internal and acquisition moves using the companies we gain from and lose to.
```

```text
Turn the scorecard into one board slide with a 60-word commentary. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick peers you actually compete with for people, not only industry rivals; the exit-rate comparison is sharper that way.
- Paste last quarter's table each time; directors often care more about the arrows than the levels.
- Tracked rates and your HR-system attrition measure different things; show both, but never in the same column.
- If a peer's coverage is low, keep it on the page for continuity but don't let it drive the message.

## Related prompts

- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Assemble the quarterly board talent pack](../../prompts/17-executive-briefings/board-talent-pack.md): A two-page quarterly board pack on fixed windows: a scorecard of you against 2 peers (hiring, exits, growth, postings), a market call, three rated talent risks, the quarter's events and three asks, under a single Bottom line.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `talent_demand_top_companies_v3`, `Account_Candidate_Attraction`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `exec-peer-scorecard`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
