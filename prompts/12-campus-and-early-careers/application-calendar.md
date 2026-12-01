[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# When to open graduate applications

> **A month-by-month read, per country, of when employers post graduate, intern and entry-level jobs for your role, so you can time application launches before the peak rather than after it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Each year before you fix graduate and intern launch dates, especially when you recruit in several countries with different cycles. Use "Internship and graduate-scheme postings" instead for who runs schemes and how big the internship market is, "Who is hiring entry-level talent" for the employers competing for juniors, and "When to time our hiring waves" to phase all-level hiring for one role in one place. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Graduate role]` | Software Development Engineer |
| `[Countries]` | United States of America, United Kingdom, India |
| `[Scheme words per country]` | Optional: US: new grad, intern, entry level; UK: graduate, intern, placement; India: fresher, trainee, intern |
| `[Our current timing]` | Optional: US September; UK October; India August |
| `[Context]` | Optional: Northwind Health hires 45 graduates a year across three countries |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [the role graduates or interns join, e.g. Software Development Engineer]
- Countries: [up to 3, e.g. United States of America, United Kingdom, India]
- Scheme words per country (optional): [words in graduate and intern titles, e.g. "US: new grad, intern, entry level; UK: graduate, intern, placement; India: fresher, trainee, intern"; blank = graduate, intern, internship, trainee]
- Our current timing (optional): [the month applications open, e.g. "US September; UK October; India August"]
- Context (optional): [skip if you ran the start-here prompt]

STEPS
1. Resolve the role and countries to Draup's exact names and say which were used. Window: the 24 most recent complete months, as explicit dates. First pass: 3 countries (about 10 lookups).
2. Per country, three monthly series for the role: (a) all postings; (b) postings asking for 0–1 years (editable default); (c) postings with the scheme words in the title. Re-sort each by month: Draup ranks months by count.
3. Each month: scheme share = (c) ÷ (a); entry share = (b) ÷ (a).
4. Season index per calendar month = its scheme share averaged over both years ÷ the 12-month average share. Repeat for entry share as a cross-check.
5. Label each country (editable defaults; first match wins):
   - "Too thin to call": scheme series under 50 postings a month on average; use the entry series instead, and stop if that is also under 50.
   - "Clear season": 2+ consecutive months at 1.25 or more.
   - "Mild season": any month at 1.15 or more.
   - "No posting season": otherwise.
   Peak window = consecutive months at 1.15+ around the highest month; quiet window = months at 0.85 or less.
6. A second run of months at 1.15+ at least 3 months from the peak window is a "second peak": show both. If the highest month differs by more than one month between the two years and no second peak explains it, call the season "unstable".
7. If I gave Our current timing, compare it with the nearest peak: "Ahead" (1–2 months before it starts), "On time" (its first month), "Late" (later inside it) or "Off-season".
8. Volume: scheme postings, latest 12 months vs the 12 before, as growth %, beside all-posting growth.

OUTPUT
- Bottom line: 2 sentences: when each country's graduate posting season peaks and whether our launch dates catch it.
- Recommended next step: one action (who moves which launch date, by when) and the index behind it.
- "Posting season by country": Country | Peak window(s) (highest index) | Quiet window | Label | Our timing.
- "Volume": one line per country: scheme postings, latest 12 months, growth vs prior 12, against all-posting growth.
- Gaps: posting dates show when adverts go live, not deadlines, assessment centres or offers. A flat profile can mean hiring runs through campus drives without public adverts. Check your application volumes and career-service calendars.
- Detail: monthly series and shares per country, in month order; both index tables.

RULES
- Rank months on shares, never raw counts.
- Title words can catch unrelated titles; if a month's scheme count spikes 50%+ above both neighbours, pull that month's top titles once and drop the noise.
- A month with data in only one year is marked "one year only".
- Never turn the index into a number of hires.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check that every role and country came back in each answer. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 420 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Graduate role] in [Countries], show by month over 24 months when graduate, intern and 0–1-year postings peak as a share of all postings, label each country's season and compare it with [Our current timing].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the country with the clearest season, list the top 10 employers posting graduate and intern roles in its peak months, leaving out job boards.
```

```text
Repeat the calendar for our second graduate track, Data Analyst, and say whether its season differs from software.
```

```text
Turn the result into a one-page campus calendar for the early-careers team with launch, close and assessment dates per country. Check your Draup licence before publishing Draup data externally.
```

```text
Rerun with the entry band set to 0–2 years and say whether the peak months move.
```

## Tips for better results

- Launching applications a month before the posting peak often catches strong candidates before rival deadlines close.
- Agree scheme words per country with local recruiters first; the words employers use for graduate roles differ a lot between markets.
- A flat profile does not mean there is no season: it often means hiring runs through university career services, so ask campus partners for their calendars.
- Rerun each year; posting seasons can shift when large employers move their own dates.

## Related prompts

- [Internship and graduate-scheme postings](../../prompts/12-campus-and-early-careers/intern-postings.md): How much of a role's hiring in a place is internships, which employers run the most internships and graduate schemes, and the intern titles they use, with job boards and training providers separated out.
- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [When to time our hiring waves](../../prompts/09-workforce-planning/hiring-wave-timing.md): A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
