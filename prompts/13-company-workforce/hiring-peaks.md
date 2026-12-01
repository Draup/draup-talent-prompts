[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# When a client's hiring peaks

> **A 24-month posting calendar for up to 4 roles you fill at one client: repeating peak months, one-off bursts with their likely cause, quiet months and a surge factor, so you can time a pitch and plan recruiter capacity.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning recruiter capacity for an account, timing a proposal before the client's busy season, or explaining a volume swing. Use "When to time our hiring waves" for a market-wide calendar for one role and place, "Spot a hiring freeze or spike" for a company's overall hiring direction, and "Client hiring brief for a staffing pitch" for a full pitch pack. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 2–4 min | Company workforce, Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | contosoretail.com |
| `[Roles]` | grocery clerk, assistant store leader, warehouse supervisor |
| `[Country]` | Optional: United States of America |
| `[Context]` | Optional: we are pitching their seasonal store hiring |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my account-planning analyst at a staffing and RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Roles: [up to 4 job titles as the client posts them, e.g. grocery clerk, assistant store leader, warehouse supervisor]
- Country (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "we are pitching their seasonal store hiring"]

STEPS (first pass: 4 roles, about 8 lookups; then offer more)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Check the titles: pull the client's top titles containing each role's key words (last 12 months) and show which titles each role covers; drop titles that are clearly a different job. No match: say so and offer the client's 10 most common titles.
3. For each role: monthly postings at the client for the last 24 complete months (the 12 months to last month and the 12 before), in my country if given. Re-sort by month; a month with no row counts as 0.
4. The client's monthly postings overall for the same 24 months, as the baseline.
5. For each role and year: the monthly average. A "peak month" runs 30%+ above that year's average, a "quiet month" 30%+ below (editable defaults). A peak in the same calendar month (give or take one) in both years is a "repeating peak"; in one year only, a "one-off burst". Under 10 postings a month on average: "too few to read", no labels.
6. Compare each role with the baseline: if the client's overall postings peak in the same months, call it company-wide seasonality; if not, the role has its own cycle.
7. For each one-off burst in the last 12 months, check news (company as actor, openings and expansions, last 12 months) for a cause such as new sites or a hiring drive; otherwise say "no cause found".
8. Capacity: for each role, the peak-month postings ÷ the average month = the surge factor for recruiter capacity. Ramp month = the month before the next repeating peak (editable default).

OUTPUT
- Bottom line: 2 sentences: when this client's hiring for my roles peaks and what to do before it.
- Recommended next step: one action with an owner and a date (before the next ramp month), and the number behind it.
- "Hiring calendar": Role | Repeating peaks | One-off bursts | Quiet months | Surge factor. One row per role.
- "Ramp plan": the next 12 months, quarter by quarter: pitch, build pipeline, add recruiters or hold.
- Gaps: two years can't fully separate a habit from a coincidence; postings are requisitions, not hires; check your own fill data and the client's forecast.
- Detail: monthly counts per role and overall (24 months); titles covered; news kept.

RULES
- One base per series: never put counts from title matching and company totals in one ratio; step 6 compares months, not counts.
- Leave out the partial current month.
- If a role's two years differ by more than half in total volume, say so: the trend then matters more than the peaks.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, title and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings a month, Nov 2024 – Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings carry no pay; seasonality comes from explicit date windows.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
24-month hiring calendar for [Roles] at [Client] in [Country]: monthly postings per role vs the company baseline, repeating peaks, one-off bursts with news causes, quiet months, surge factor and a quarter-by-quarter ramp plan.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Split the busiest role's monthly postings by the client's top 5 metros.
```

```text
Compare the client's peak months with two competitors' postings for the same titles.
```

```text
Turn the ramp plan into a recruiter-capacity table: recruiters needed per month at our usual requisitions per recruiter.
```

```text
Draft a short note to the client's talent-acquisition lead proposing support before the next peak. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Two years show a pattern, not a law; confirm a repeating peak with the client's own forecast before committing recruiters.
- One-off bursts often come from new sites or a hiring drive; they make good pitch openers even when they won't repeat.
- Pitch a month or two before the ramp month: budgets and partner choices are usually set before the volume arrives.

## Related prompts

- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [When to time our hiring waves](../../prompts/09-workforce-planning/hiring-wave-timing.md): A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
