[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hiring and attrition rates vs rivals

> **A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a board slide or business review on attrition, or when a leader asks whether your attrition is high for your industry. Use "Is a rival growing or shrinking?" for one rival's month-by-month story, "Which rivals are growing in our city" for one location, "Quarterly talent report on rivals" for a recurring quarter-close one-pager, and "Board workforce scorecard against peers" for a fixed board layout. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Rivals]` | litwarehealth.com, cityhospitalgroup.org, alpineskihealth.org |
| `[Job family]` | Optional: Software Developers |
| `[Location]` | Optional: United States of America |
| `[Context]` | Optional: our HR system shows 14% voluntary attrition |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Rivals: [up to 3 websites, e.g. litwarehealth.com, cityhospitalgroup.org, alpineskihealth.org — skip if you saved talent competitors]
- Job family (optional): [e.g. Software Developers; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "our HR system shows 14% voluntary attrition"]

STEPS
1. Find each company by website; pick the parent if a brand or subsidiary also matches. More than 3 rivals: do 3 and offer the rest.
2. For each company, pull the profile (reported headcount).
3. For each company, pull the month-by-month talent flow for the default window with my filters. Sum hires and exits. Starting workforce = the first month's tracked workforce minus that month's net change; ending workforce = the last month's tracked workforce.
4. For each company, pull its top 10 companies by total moves. Rows flagged as its parent or subsidiaries are internal moves: subtract them from the totals and say how many. Keep an unflagged one-way inflow (hundreds of hires, almost no exits) in, labelled "possible acquisition or transfer, unconfirmed": a rival cutting jobs looks the same. Flag a recently spun-off former unit.
5. Compute for each company, on external moves: hiring rate = hires ÷ average of starting and ending workforce × 100; attrition rate = exits ÷ the same base × 100; net growth = (ending − starting − net internal moves) ÷ starting × 100; coverage = whole-company tracked workforce in the last month ÷ reported headcount (with filters, pull that unfiltered figure once per company); 100–150% = "about full"; above 150% = "reported headcount looks wrong, often a local unit's figure: check it", and leave that company unranked until I confirm.
6. Note each company's peak exit and hiring months, with counts.

OUTPUT
- Bottom line: 2 sentences: where our attrition and hiring rates sit against these rivals, and what it means for our plans.
- Recommended next step: one action with an owner and a date, plus the number behind it.
- "Rates side by side": Company | Hiring rate % | Attrition rate % | Net growth % | Coverage %. Our company first, then rivals by attrition rate, highest first.
- "What stands out": 3 bullets, fact → implication (e.g. an exit spike; never call it a layoff without news).
- Gaps: rates use profiles Draup tracks, for comparing companies, not your HR system's attrition.
- Detail: (1) hires, exits, internal moves removed, peak exit and hiring months; (2) tracked workforce at start and end, reported headcount; window, filters.

RULES
- Rank companies with 30% coverage or more; show others as "low coverage, directional" (editable default). If our own coverage is under 30%, list our flagged subsidiaries from step 4 and offer to add the largest as rows.
- Call a difference meaningful only when rates differ by 2 percentage points or more (editable default); otherwise say "in line".
- Mention our HR-system rate (from Context) once, outside the table, with that caveat.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "attrition rate, % of tracked workforce, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks at the whole company ÷ reported headcount, both unfiltered and labelled ("about full" at 100–150%; above 150%, check the reported headcount); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Our company] with [Rivals] on Draup talent flow, latest tracked 12 months: hiring rate, attrition rate, net growth and coverage per company, internal moves removed, rivals sorted by attrition, plus each company's peak exit month.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run the same comparison for Software Developers only.
```

```text
For the rival with the highest attrition rate, show its month-by-month hires and exits and any layoff news from the last 90 days.
```

```text
Repeat for our India workforce against the same rivals in India.
```

```text
Turn the table into a one-slide summary with a one-line takeaway per company. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Compare rates between companies, not with your own HR-system attrition: Draup's base is the profiled workforce, which is defined differently.
- Acquisitions inflate hiring rates; the internal-moves step is what keeps an acquirer from looking like a hiring machine.
- A June or July hiring peak is often a graduate or analyst intake rather than a growth push.
- Each company's figures come from its own side, so one pair of companies can show slightly different counts in each view; compare rates, not individual exchanges.

## Related prompts

- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- [Find all our company's Draup profiles](../../prompts/00-start-here/our-profiles.md): Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
