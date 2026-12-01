[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Workforce moves at two peer companies

> **A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A leader asks what two peers are doing with their workforces, before a people-strategy review or a briefing on a sector's moves. Use "One-page company talent profile" for one company in more depth, "Quarterly talent report on rivals" for a recurring quarter-close report that includes moves between each rival and you, and "Hiring and attrition rates vs rivals" for a rates-only benchmark. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics | Everyone | 6–10 min | Company workforce, Talent flow, Hiring demand, Business context, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | proseware-bank.com, fabrikambank.com |
| `[Why I'm looking]` | briefing HR leadership on peers |
| `[News window]` | Optional: 90 days |
| `[Context]` | Optional: we compete with both in Pune |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR business-partnering analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2 websites, e.g. proseware-bank.com, fabrikambank.com]
- Why I'm looking: [e.g. "briefing HR leadership on peers"]
- News window (optional): [default 90 days]
- Context (optional): [e.g. "we compete with both in Pune"]

STEPS (first pass: 2 companies, about 13 lookups; then offer the third)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. For each: reported headcount and monthly talent flow for the latest window: hires, exits, net change, people Draup tracks at the start and end. Net % = net change ÷ tracked at the start. Coverage = tracked at the end ÷ reported headcount.
3. For each: postings by business function, last 12 months (top 6), with monthly counts. Direction = last 3 complete months vs the first 3: Rising at +15% or more, Falling at -15% or less, else Flat. Under 50 postings = "light hiring", no direction.
4. For each: up to 8 Human Resources priorities; re-sort by date (earnings-call items are listed first); keep the newest, with source and date.
5. News in my window, company as actor: one cuts search per company, one openings search for both. Empty? Retry without the company filter, keeping stories naming it. Count a repeated story once; drop stories about another company and openings that add no jobs (customer hubs, office moves).
6. Verdict per company (first match wins; material cuts = a reported number of 1%+ of headcount, or naming a top-6 function):
   - "Cutting": material cuts in the window and more than half of the top 6 functions Falling.
   - "Growing but slowing": net % above +2% and half or more of the top 6 Falling.
   - "Growing": net % above +2%; under 30% coverage, more than half of the top 6 Rising or openings reported, with no material cuts.
   - "Shrinking": net % below -2%.
   - "Steady": everything else.
   Under 30% coverage, skip net % tests. Add "with cuts" for any other reported cut.

OUTPUT
- Bottom line: 2 sentences: each company's verdict and the one difference that matters for me.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Side by side": Measure | one column per company. Rows: verdict; people tracked (coverage %); hires / exits / net (flow window); net %; top 3 functions with direction; newest HR priority (source, date); cuts reported (date, as reported).
- "What it means for us": 3 bullets, each tied to one number.
- Gaps: flow lags recent cuts; check your own exit data.
- Detail: function and flow tables; news kept and dropped.

RULES
- All thresholds above are editable defaults.
- If postings and flow disagree, say so in the verdict; postings are more recent.
- Compare percentages and directions, not raw counts, and only functions in both top 6 lists.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and function to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window and never report months after it. If the last one or two months show hires under half the window's monthly average, they are still filling in: mark them incomplete and keep them out of the growing, steady or shrinking call. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Company postings cover about 12 months; edge months are partial; no pay.
- News: state the window; job-cut numbers are "as reported".
- Priority quarters follow the fiscal calendar; date a quarter by its last month.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare workforce moves at [Companies]: hires, exits and net (latest flow window) with coverage, postings direction by top function (12 months), newest HR priority, cuts or openings in the news, a verdict each, one action, for [Why I'm looking].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Third company] to the side-by-side and re-check which functions all three are cutting.
```

```text
For the function both companies are cutting, which metros are they posting less in? Compare the last 3 complete months with the first 3.
```

```text
Run "Who we lose to and hire from" for our company, limited to these two peers.
```

```text
Turn this into a five-bullet briefing for our HR leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Read the verdict and the flow numbers together: a company can still show net growth in talent flow months after it has announced cuts, because flow lags about 3 months.
- Coverage often differs a lot between peers; directions and percentages travel better than raw counts.
- A function that both peers are cutting is often your best near-term source of experienced candidates.
- Frontline-heavy employers (retail, hospitality, care) are thinly covered in talent flow, so their verdict leans on postings and news; announced openings are often the clearest signal.

## Related prompts

- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.
- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
