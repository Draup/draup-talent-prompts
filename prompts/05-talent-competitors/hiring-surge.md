[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What's behind a rival's hiring surge

> **Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A rival suddenly floods the market with job ads, or before you plan a counter-campaign. Use "Is a rival growing or shrinking?" to see whether the postings turned into actual hires. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 4–6 min | Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival]` | cohobank.com |
| `[Location]` | Optional: India |
| `[Function]` | Optional: ER&D |
| `[Context]` | Optional: their ads are everywhere in our city this month |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. cohobank.com]
- Location (optional): [country or metro, e.g. India; default: global]
- Function (optional): [e.g. ER&D, Sales & Marketing, IT; default: all]
- Context (optional): [e.g. "their ads are everywhere in our city this month"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name (postings match only the exact name).
2. Pull its job postings by month for the last 12 months with my filters, plus the monthly average and spread. Flag surge months above the average plus 1 standard deviation (strong: plus 2) (editable default). The first and last months are partial: never call them a spike or a drop. If no month qualifies, say "no surge" and use the busiest 3 consecutive months as the surge window.
3. Pull the top 8 work areas in its postings with their monthly counts. For each, compare surge-month postings with its own monthly average to see what drove the surge.
4. For the surge window, pull the top 10 job titles and top 12 skills in its postings. Pull the top 10 titles for the same months a year earlier.
5. Pull postings by business function for the surge window and for the same window a year earlier; compute the change % for the top 6 functions and in total.
6. Pull the job titles Draup marks as rising in every quarter (top 5, with posting counts).

OUTPUT
- Bottom line: 2 sentences: is this a real increase on last year or a seasonal peak, which roles it is for, and what it means for our hiring.
- Recommended next step: one action with an owner and a date (e.g. "Recruiting lead speeds up offers for the most-contested title for the next 6 weeks") and the number behind it.
- "Surge months": Month | Postings | vs 12-month average.
- "What drove it": Function or title | Postings in surge window | Same months last year | Change %. Up to 8 rows.
- "Skills they asked for": one line, top 8 skills with posting counts.
- Gaps: postings show intent, not hires; postings carry no pay; Draup can't see roles filled without a public posting.
- Detail: full 12-month series; work areas with surge-month vs average; rising titles; the exact dates of each window.

RULES
- Call it growth only if surge-window postings beat the same window last year by 10% or more (editable default); a peak above this year's average alone is "seasonal or catch-up".
- Titles are Draup's normalised lowercase titles: merge seniority variants (senior, lead, II) when you summarise a role.
- Rising titles with fewer than 20 postings are early signals, not trends (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, function and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Jan–Mar [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this window vs the same window a year earlier, from two explicit windows. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Explain [Rival]'s hiring surge from Draup job postings, last 12 months: surge months vs average, the functions, work areas, titles and skills behind it, and whether postings beat the same months last year.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Is a rival growing or shrinking?" for the same rival to see whether the postings became hires.
```

```text
Which metros carry most of the surge postings? Show the top 5 with counts.
```

```text
Compare the skills in their surge postings with the skills in our open roles for the same title.
```

```text
Draft a two-paragraph competitor alert for our recruiting team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Many companies post heavily in the first quarter; the same-months-last-year check is what separates a real push from the calendar.
- If a few senior engineering titles dominate the surge, expect competition for experienced hires rather than graduates.
- Add a location when the rival is global; a local surge can be invisible in the worldwide series.

## Related prompts

- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Which cities a rival is growing in](../../prompts/05-talent-competitors/growth-by-city.md): The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.
- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
