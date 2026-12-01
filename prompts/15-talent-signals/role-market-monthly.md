[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What changed this month for my role

> **A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the start of each month for your top 2–3 roles, or before a monthly hiring review. Use "Is demand rising or falling?" instead for a 12-month trend without the employer moves, and "Who is hiring this role most" for a full ranked list of hirers. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | United Kingdom |
| `[Month]` | Optional: last complete month |
| `[Context]` | Optional: we are hiring 12 data analysts in Manchester and London |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Place: [a country or metro, e.g. United Kingdom]
- Month (optional): [default the last complete month]
- Context (optional): [e.g. "we are hiring 12 data analysts in Manchester and London"]

STEPS
1. Resolve Role to Draup's role name and Place to Draup's place name, and say which were used.
2. Pull monthly job postings for the role in Place for the last 15 complete months and put them in month order. Work out: the Month vs the month before; the Month vs the same month a year earlier; and the last 3 months vs the same 3 months a year earlier.
3. Pull the top 25 posting companies for two windows: the last 90 days and the 90 days before. Remove job boards, aggregators and community job sites; set staffing, search and recruitment firms aside in their own line; merge duplicate names and units of one group. From the in-house employers left, find (editable defaults): new entrants (in the top 10 now, not in the earlier top 25), climbers (+30% or more), fallers (−30% or more) and drop-outs (in the earlier top 10, not in the current top 25). If no in-house employer reaches 20 postings in either window, skip these labels and rank in-house employers by combined count; say what share of all postings the top 25 holds.
4. Staffing share: staffing and search firms' share of top-25 postings in each window.
5. Run one news search over the last 90 days (layoffs, centre setups and expansions, mergers and acquisitions) for up to 5 companies (top in-house hirers, then fallers) to explain the moves. Keep items where the company is the actor; merge duplicates.

OUTPUT
- Bottom line: 2 sentences: is the market for this role heating up or cooling, and what it means for our time to hire.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter targets the falling employer's analysts") and the number that justifies it.
- "The numbers": Measure | Value | Change. Rows: postings in the Month; vs the month before; vs a year earlier; last 3 months vs a year earlier.
- "Employers on the move": Company | Postings, last 90 days | Previous 90 days | Change | Why (news, if any). Up to 8 in-house employers.
- "Staffing and search firms": one line with their share in both windows and the top 3 names.
- Gaps: postings are ads, not hires; Draup has no applicant volumes or time-to-fill.
- Detail: the 15-month series; both top-25 lists before cleaning.

RULES
- Under 20 postings in either window, show the counts and no % change (editable default).
- The current part-month is never compared; say "to date" if you show it.
- A company that appears in only one window's top 25 is shown as "not in top 25" in the other, never as zero.
- A layoff at a hirer explains a fall only if dated inside the windows.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "postings, 30 Aug–27 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth comes from two explicit windows.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly Draup brief for [Role] in [Place]: postings last month vs prior month and a year ago, in-house employers stepping up or pulling back (last 90 vs previous 90 days), staffing-firm share, and the news behind the moves.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same brief for London only and tell me whether it differs from the national picture.
```

```text
For the biggest climber, run "Talent news on one company".
```

```text
Which skills are the climbers asking for that the fallers were not?
```

```text
Turn this into a four-line update for our hiring managers. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same day each month so the windows line up and the changes are comparable.
- In many markets job boards and staffing firms fill the top of the list; that's why the brief pulls 25 companies and cleans them before ranking.
- A big employer pulling back is often your best recruiting moment for that role; pair this with an outreach campaign in the same week.

## Related prompts

- [Hiring pace alerts for my watch-list](../../prompts/15-talent-signals/hiring-pace-alerts.md): For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- [Trigger events that create staffing demand](../../prompts/15-talent-signals/agency-triggers.md): For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
