[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Quarterly talent report on rivals

> **A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At each quarter close, for the ExCo or people committee. Use "Board workforce scorecard against peers" for the standing KPI page with rates and brand scores, "Hiring and attrition rates vs rivals" for a one-off 12-month benchmark, and "Enterprise talent risk register" when you need to turn rival moves into owned risks. For a centre you run, use "Quarterly centre report for leadership". | CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 6–10 min | Hiring demand, Talent flow, News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Rivals]` | pg.com, unilever.com, colgatepalmolive.com |
| `[Quarter (optional)]` | last 3 complete months |
| `[Context (optional)]` | we are opening a second R&D site in Cincinnati next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-intelligence lead writing the quarterly rivals report. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rivals: [up to 3 websites, e.g. pg.com, unilever.com, colgatepalmolive.com — skip if you saved talent competitors]
- Quarter (optional): [default: the last 3 complete months for postings]
- Context (optional): [e.g. "we open a second R&D site next year"]

STEPS
1. Find each company by website and check the name returned is the one I meant; if it is a subsidiary, fund, brand or different organisation, retry by name, show both and use the parent's exact Draup name. More than 3 rivals: do 3 and offer the rest.
2. Rivals and us: monthly postings, last 15 complete months, re-sorted by date: this quarter, last quarter and the same quarter a year ago, with both changes.
3. Each rival: reported headcount; monthly talent flow for the 6 months ending about 3 months ago: hires, exits and net per 3-month block, and coverage.
4. Our talent flow for the default 12 months, filtered to the rivals: moves each way and net; keep only the named rivals.
5. News for the rivals, last 90 days: layoffs, centre setups and expansions, leadership changes, acquisitions. If 20 come back or a rival has none, run one lookup per missing rival.
6. Signal per rival (editable defaults), in this order, first match wins: Accelerating if postings rose more than 10% on last quarter and net tracked change is positive; Pulling back if postings fell more than 10% or it announced job cuts; otherwise Steady. No flow data: judge on postings and news; say so. Add "below last year" if over 25% under a year ago.

OUTPUT
- Bottom line: 2 sentences: which rival moved most this quarter and what it means for our hiring or retention.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rival scorecard": Rival (signal) | Postings this quarter (vs last quarter; vs a year ago) | Tracked hires – exits = net | Net moves with us, 12 months | Biggest event. Our company last, for reference (postings and moves only).
- "What changed this quarter": one line per rival: event (date, numbers as reported) → what it means for us.
- "Watch next quarter": 2 bullets.
- Gaps: what to check internally (exits to these rivals, offers lost to them, pay gaps).
- Detail: monthly postings, hires and exits per company; coverage.

RULES
- Postings and talent flow cover different months: name them in every column header.
- Set aside the latest month if its hires are under half the five-month average (incomplete), and treat a month with over twice the average hires as a seasonal graduate or intern intake: say so and judge net change without its excess.
- A flow of hundreds one way and almost none back is usually a transfer, deal or layoff wave: flag it, not competition.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ reported headcount; warn under 30%. No percentages on fewer than 30 moves.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- People data is aggregate only: report leadership changes as counts, roles and levels. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Quarterly report on [Rivals] vs [Our company]: postings this quarter vs last quarter and a year ago, tracked hires and exits, 12-month talent flow with us, layoffs, openings and leadership changes; scorecard plus what changed.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Accelerating rival, which functions and locations are behind the jump in postings this quarter?
```

```text
Show the same scorecard for the previous quarter so I can see the direction of travel.
```

```text
Which of our locations lose most people to [Rival] over the last 12 months of talent flow?
```

```text
Draft the ExCo summary paragraph for this report. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Keep the same 3 rivals every quarter; the report earns its value when people can compare quarter to quarter.
- Postings move within weeks of a decision while talent flow lags by about a quarter; read them together, not as the same signal.
- A rival cutting jobs while still posting heavily is often reshaping, not shrinking; check which functions the postings sit in.
- Add your own exit-interview counts to Context so the 'net moves with us' column can be checked against your HR data.

## Related prompts

- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Workforce moves at two peer companies](../../prompts/13-company-workforce/peer-moves.md): A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `talent_demand_visualize_job_post_ym`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_talent_flow_insights_companies_v3`, `build_news_filters_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-quarterly-rival-report`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
