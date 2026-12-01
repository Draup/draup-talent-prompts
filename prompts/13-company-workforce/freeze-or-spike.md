[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Spot a hiring freeze or spike

> **A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You hear a company has paused hiring or is on a hiring spree, or before planning a campaign around a rival's slowdown. Use "What a company is hiring for now" for the roles and places behind its hiring, "What's behind a rival's hiring surge" for one surge, "Is a rival growing or shrinking?" for a 24-month hires-and-exits view, and "What a peer's restructuring really cuts" when cuts have already been announced. | Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | Everyone | 2–4 min | Company workforce, Hiring demand, Talent flow, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | adatum.com |
| `[Function]` | Optional: ER&D (engineering and R&D) |
| `[Country]` | Optional: United States of America |
| `[News window]` | Optional: 12 months |
| `[Context]` | Optional: we want to know whether to keep sourcing from them this quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatum.com]
- Function (optional): [e.g. ER&D (engineering and R&D); default: all]
- Country (optional): [e.g. United States of America; default: all]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "offers put on hold"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Monthly postings, last 12 months, my filters, with the complete months' average and standard deviation. Flag spikes (above average + 1 SD; strong above + 2 SD) and dips (below average - 1 SD). Skip the partial first and last months.
3. Year on year: postings in the last 12 complete months vs the 12 before (two explicit date windows).
4. By function: postings by business function (top 6, country filter only), monthly; flag any whose last 3 complete months moved 25%+ vs the 3 before.
5. Hires and exits: monthly talent flow, 24 months ending about 3 months ago (my country if given; flow covers all functions, so say so). Compare the latest 6 months with the same 6 a year earlier (hires, exits, net); note tracked people at both ends.
6. News in my window, company as actor: layoffs, freezes, restructuring (empty? retry without the company filter, keeping stories that name it). Count a repeated story once, at its earliest date; drop roundups and opinion pieces; keep date and job numbers as reported.
7. Verdict (editable defaults; first match wins; add "with cuts" if there is layoff news in the last 6 months and it isn't the verdict):
   - Freeze: last 3 months of postings 25%+ below the 12-month average and hires down year on year, or a reported freeze.
   - Spike: a strong spike month, or the last 3 months 25%+ above average with hires up year on year.
   - Cutting while hiring: material layoff news (with job numbers, or naming my function or country) in the last 6 months while postings hold within 25% of average.
   - Recovering: postings up year on year and net change turned positive after a negative year.
   - Steady: none of the above.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for us (a window, harder competition or a wait).
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Signal check": Signal | Reading | Evidence and window. Rows: monthly postings, year-on-year postings, functions moving, hires and exits vs a year ago, news.
- "Functions on the move": Function | Last 3 months | Previous 3 | Change %. Moves of 25%+ only.
- Gaps: postings are intent, not headcount; flow lags.
- Detail: monthly postings with flags; 24-month flow; deduplicated news.

RULES
- Under 30 hires a month is too thin for a year-on-year call: write "thin data". Under 20 postings a month on average, call any spike or dip "small base".
- If postings and flow disagree, name the conflict in the verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Company job postings carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- News: state the window (12 months unless I change it); drop duplicates, re-dated and mis-tagged items; job-cut numbers are "as reported"; flag conflicts.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Company] freezing or spiking its hiring (optional [Function], [Country])? Monthly postings with spikes and dips, year-on-year postings, functions moving, hires and exits vs a year ago, 12 months of layoff news, one verdict and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which job titles fell the most in the function with the biggest drop? Compare the last 3 months with the same months last year.
```

```text
Where are the people who left in the last 6 months going? Top 10 destinations, own subsidiaries removed.
```

```text
Run the same check for [Rival 1] and [Rival 2] and rank the three by hiring momentum.
```

```text
Turn the verdict into a 100-word note for our recruiting team with the one action to take this month.
```

## Tips for better results

- A company can announce layoffs and still post steadily: cuts often hit one unit while another keeps hiring, which is why "cutting while hiring" is a separate verdict.
- Add a function or country when the company is large; a freeze in one division is easily hidden in the company-wide total.
- Postings react within weeks, while talent flow lags about 3 months: a fresh freeze shows up in postings first.

## Related prompts

- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.
- [What a peer's restructuring really cuts](../../prompts/13-company-workforce/restructuring-decode.md): What a company's announced job cuts actually hit: reported numbers and dates, which functions' postings fell, which job families and metros lost people, where the leavers are going, and which of your roles are exposed.
- [What's behind a rival's hiring surge](../../prompts/05-talent-competitors/hiring-surge.md): Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
