[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# When to time our hiring waves

> **A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring plan is approved and you need to phase it across quarters, or your drives keep colliding with competitors' peaks. Use "Is demand rising or falling?" for the overall market trend, and "Best, base and worst hiring cases" to settle the plan's size first. For a seasonal peak of frontline roles, use "Plan a seasonal frontline hiring peak". | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Embedded Software Engineer |
| `[Location]` | Pune |
| `[Planned hires]` | 40 over the next 4 quarters |
| `[Peers]` | Optional: fabrikammotors.com, cohoservices.com |
| `[Context]` | Optional: our financial year starts in April; notice periods are 90 days |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruitment-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Embedded Software Engineer]
- Location: [one city or country, e.g. Pune]
- Planned hires: [e.g. "40 over the next 4 quarters"]
- Peers (optional): [up to 3 websites, e.g. fabrikammotors.com, cohoservices.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "our financial year starts in April; notice periods are 90 days"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used. Find each peer by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me.
2. Pull monthly job postings for the role in the location for the 24 most recent complete months (leave out the current part-month). Months arrive sorted by count: re-sort them by date, and treat a missing month as zero.
3. Split the series into two 12-month windows. In each, month index = the month's postings ÷ that window's monthly average × 100; a calendar quarter's index = the average of its three months' indices. A quarter is a repeat peak if its index is 110 or more in both windows and a repeat lull if it is 90 or less in both (editable defaults); otherwise "no clear pattern".
4. Trend: postings in the last 12 months vs the 12 before, to show whether the whole market is heating or cooling.
5. For each peer, pull its monthly postings for the role in the location's country over the same 24 months and find its busiest quarter in each window. Under 30: retry once with its unit in that country (often a subsidiary), saying which; still under 30 = indicative, not used for phasing.
6. Phase the plan (editable defaults): give repeat lulls up to 1.5× the even share (plan ÷ quarters), hold repeat peaks to 0.75× the even share, and avoid quarters where 2 or more peers peak in both windows. Spread what a held peak gives up evenly across the other quarters. If no quarter repeats, phase evenly and say timing gives no edge. With a notice period, apply this to the quarter offers go out, not start dates.

OUTPUT
- Bottom line: 2 sentences: the best and worst quarters to hire in and how the plan is phased.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Market rhythm": Quarter | Postings, window 1 | Postings, window 2 | Index (window 1, window 2) | Pattern.
- "Phased plan": Quarter | Planned hires | Offers out by | Why (market or peer evidence).
- Gaps: your requisition approvals, campus calendars and budget cycles; postings show demand, not hires.
- Detail: the 24-month series by month; each peer's postings by quarter.

RULES
- Use calendar quarters unless my Context gives a financial year. If it starts in January, April, July or October, relabel the quarters; otherwise rebuild them from the financial-year months.
- If I give a notice period, say when offers must go out for each wave.
- A pattern needs the same quarter in both windows; never call one busy month a pattern.
- If the market is cooling by more than 15% (editable default), say so: lulls may deepen and the plan can lean earlier.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings are counted by posting month; state the two 12-month windows you compare and call postings demand, not hires. Company postings carry no pay.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Phase [Planned hires] [Role] in [Location] by quarter: 24 months of postings to find quarters that peak or lull in both years, when [Peers] post most, and a phased plan with the reason for each quarter.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add our own past hiring by quarter from [Our numbers] and show where we hired against the market's peaks.
```

```text
Run the same rhythm for [Second role] so both campaigns don't peak in the same quarter.
```

```text
For the quietest quarter, which employers still post most for this role in the location?
```

```text
Turn the phased plan into a short note for recruiting operations with the offer dates for each wave.
```

## Tips for better results

- Lulls in postings often mean less competition for the same people, but also fewer people actively looking; pair a lull quarter with direct sourcing rather than job ads alone.
- Peer patterns at city level are often too thin to read; the country view usually shows the rhythm more clearly, and a company's tech centre may post under a subsidiary name.
- Plan offers, not start dates: long notice periods push every wave a quarter later than the posting calendar suggests.

## Related prompts

- [Best, base and worst hiring cases](../../prompts/09-workforce-planning/plan-scenarios.md): For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- [Plan a seasonal frontline hiring peak](../../prompts/09-workforce-planning/seasonal-peak.md): For high-volume frontline roles (store, warehouse, contact centre), the months the market's hiring peaks in both of the last two years, how much temporary and part-time hiring the market uses, your peak as a share of the pool and of peak postings, base pay with an hourly estimate, and a month-by-month hiring calendar.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [When a client's hiring peaks](../../prompts/13-company-workforce/hiring-peaks.md): A 24-month posting calendar for up to 4 roles you fill at one client: repeating peak months, one-off bursts with their likely cause, quiet months and a surge factor, so you can time a pitch and plan recruiter capacity.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
