[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hiring pace alerts for my watch-list

> **For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly, in the first week of the month, for your talent competitors or key clients. Use "What's behind a rival's hiring surge" for a deep dive on one company, and "Weekly talent sweep of my competitors" for weekly news (its phone-screen mode adds a quick pace read for up to 4 rivals). | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 2–4 min | Company workforce, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | lamnapharma.com, relebio.com, litwareservices.com |
| `[Location]` | Optional: India |
| `[Function]` | Optional: Sales & Marketing |
| `[Context]` | Optional: we hire field sales staff in the US |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my hiring-market monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [up to 6 websites (the first pass checks 4, then offers the rest), e.g. lamnapharma.com, relebio.com, litwareservices.com — skip if you saved a watch-list with the start-here prompt]
- Location (optional): [a country or metro, e.g. India; default all locations]
- Function (optional): [e.g. Sales & Marketing, ER&D (engineering and research, where most software engineers sit), IT, Finance & Accounting, Human Resources; default all]
- Context (optional): [e.g. "we hire field sales staff in the US"]

STEPS
1. Find each company by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Resolve Location and Function to Draup's exact names. Say which names were used.
2. For each company, pull its monthly job postings for the last 12 months (narrowed to Location and Function if given), with the company's own monthly average and spread (standard deviation). Use complete calendar months only; never compare the part-months at each end.
3. Set an alert for each company:
   - Surge: the latest complete month is above the 12-month average plus one standard deviation.
   - Slowdown: it is below the average minus one standard deviation.
   - Trend: the last 3 complete months against the 3 before: Rising at +15% or more, Falling at −15% or less, otherwise Steady. If the earlier 3 months include a month above average plus one standard deviation, call a fall "back to normal", not Falling.
4. For every company with a Surge, Slowdown, Rising or Falling flag, pull its postings by business function (Location only, not Function) with the monthly trend, and name the 1–2 functions whose last 3 months moved most against the 3 before (count and %).
5. For flagged companies only, run one news search over the last 90 days (layoffs, centre setups and expansions, mergers and acquisitions) to find a likely reason. Keep items where the company is the actor; merge duplicates.
6. Write one line per company: the alert, the driver and the likely reason (or "no reason found in Draup news").

OUTPUT
- Bottom line: 2 sentences: which companies changed pace and what that means for competition for our talent.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead targets the slowing company's sellers") and the number that justifies it.
- "Pace alerts": Company | Latest month postings (vs monthly average) | Alert | 3-month trend | Driver (function or news). All companies, flagged first.
- "What's behind the moves": up to 4 bullets, each fact → implication for us.
- Gaps: postings are job ads, not hires; reposts inflate counts; check offer declines and applicants from these companies.
- Detail: each flagged company's monthly counts, average, spread and function table; the current month to date.

RULES
- Thresholds are editable defaults: one standard deviation for Surge and Slowdown, ±15% for the 3-month trend.
- A single-month spike that reverses the next month is noise unless the 3-month trend agrees; say so.
- Under 30 postings a month on average, show counts only: no percentages, no Surge, Slowdown or trend label; write "too few to call".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "postings, Aug–Oct vs May–Jul"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover the last 12 months, carry no pay and are not headcount. Growth uses complete months from two explicit windows.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly Draup pace check for [Companies] (optional [Location], [Function]): last complete month's postings vs each company's 12-month normal, 3-month trend, the function driving it and any news explaining it; flag surges and slowdowns.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the company with the biggest slowdown, run "Turn a news item into actions" on its most recent layoff story.
```

```text
Show the same alerts for India only and tell me which companies behave differently there.
```

```text
Which job titles is the surging company posting most in the last 90 days?
```

```text
Turn the pace table into a one-slide summary for our monthly talent review. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same watch-list every month; a company's own normal is a better yardstick than comparing big and small employers.
- Add a Function when you only compete for one kind of talent; whole-company totals can hide a sharp drop in, say, sales hiring.
- A slowdown alongside layoff news often marks a good moment to recruit from that company; a surge often means you'll meet them on candidates' shortlists.
- At technology companies most engineers sit under ER&D rather than IT; check ER&D before concluding a rival has stopped hiring engineers.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [What's behind a rival's hiring surge](../../prompts/05-talent-competitors/hiring-surge.md): Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
