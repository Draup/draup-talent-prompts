[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# One-page company talent profile

> **A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a business review, a client meeting or a talent-competitor discussion, when you need the whole picture of one employer in two minutes. Use "What a company is hiring for now" when you only need its open roles, "Who we lose to and hire from" for talent-flow detail, and "Workforce moves at two peer companies" to set two employers side by side. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 4–6 min | Company workforce, Talent flow, Hiring demand, Business context, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | relebio.com |
| `[Why I'm looking]` | a business unit I support benchmarks against them |
| `[Location]` | Optional: Switzerland |
| `[Context]` | Optional: we compete with them for clinical data talent |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. relebio.com]
- Why I'm looking: [e.g. "a business unit I support benchmarks against them"]
- Location (optional): [country or metro, e.g. Switzerland; default: global]
- Context (optional): [e.g. "we compete with them for clinical data talent"]

STEPS
1. Find the company by website. If the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Location set? Filter steps 4, 6 and 8 to it; the rest stays company-wide.
3. Profile: reported headcount, HQ, industry and Draup's Talent Opportunity Index (0-10).
4. Hiring: postings and metro areas, last 12 months; then postings by business function (top 6) with monthly counts. Direction = last 3 complete months vs the first 3 complete months (±15% = rising or falling; editable default).
5. Workforce: month-by-month talent flow for the latest window (12 months ending about 3 months ago): hires, exits, net change and people Draup tracks at the start (first month less its net change) and end. Coverage = people tracked at the end ÷ reported headcount.
6. Where it adds people: talent flow by metro, same window, top 6 by hires, with exits and net.
7. HR agenda: pull up to 8 Human Resources priorities, re-sort by date (earnings-call items come first; date a fiscal quarter by its last calendar month) and keep the newest 3, with source and date.
8. Employer brand: employer-brand score, review count, and the strongest and weakest sub-pillar, skipping thin sub-pillars.

OUTPUT
- Bottom line: 2 sentences: growing, steady or shrinking; hiring for what, where; what it means for my reason for looking.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "At a glance": Measure | Value | Window or basis. Rows: reported headcount; people Draup tracks (coverage %); postings and metros (12 months); hires / exits / net (flow window); Talent Opportunity Index; employer-brand score (reviews).
- "Where the hiring is": Function | Postings (12 months) | Direction. Top 6, then one line giving their share of all postings (many postings carry no function).
- "Where it adds people": one line, top 6 metros as hires / exits / net.
- "HR agenda": up to 3 bullets: priority, source, date.
- Gaps: no pay, internal transfers or unposted roles; what to check internally.
- Detail: monthly hires and exits.

RULES
- Growing = net change above +2% of people tracked at the start; shrinking = below -2%; otherwise steady (editable defaults).
- Under 50 postings in 12 months for a function is "light hiring", not a trend (editable default).
- If postings and talent flow point different ways, say so in the Bottom line; postings are the more recent signal.
- Coverage under 30%: name subsidiaries that may hold the rest; offer to run the largest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage. Company job postings carry no pay; they cover about the last 12 months and the first and last months are partial.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window and never report months after it. If the last one or two months show hires under half the window's monthly average, they are still filling in: mark them incomplete and keep them out of the growing, steady or shrinking call. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0-10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
One-page Draup talent profile of [Company] (optionally in [Location]): reported vs tracked headcount, postings by function (12 months), hires, exits and top metros (latest flow window), 3 HR priorities, employer-brand score with reviews, one action for [Why I'm looking].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "What a company is hiring for now" for [Company], narrowed to the function with the most postings.
```

```text
Run "Workforce moves at two peer companies" for [Company] and [Rival company] so I can brief on both at once.
```

```text
Which metros did [Company] lose the most people in over the same window, and to which companies?
```

```text
Turn this profile into a five-bullet briefing for my business-unit leader. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use the company website rather than its name; it is the surest way to land on the parent company rather than a brand or subsidiary.
- Groups that run units as separate companies often show low coverage: the people usually sit in subsidiaries, so run the largest one before drawing conclusions.
- Read hiring and talent flow together: postings show intent over the last 12 months, while flow shows moves that actually happened up to about 3 months ago.
- Direction compares the first and last 3 complete months of the 12-month window, so a holiday dip or a seasonal hiring burst at either end can make it read "rising" or "falling" for seasonal reasons; glance at the monthly counts before quoting it.

## Related prompts

- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.
- [Workforce moves at two peer companies](../../prompts/13-company-workforce/peer-moves.md): A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
