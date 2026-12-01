[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# This week's talent moves in my city

> **A weekly read of one metro: which companies are releasing people and which are opening or growing teams there, each tagged release, demand or capacity, with recent postings for the biggest movers and the one event that matters most for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every Monday when you hire in one metro and want both sides of the local market: who is releasing people and who is starting to hire. Use "Weekly talent sweep of my competitors" instead when you track a named list of companies, "Layoff tracker for an industry or region" for a 90-day view of cuts only, and "Newly funded companies near my hubs" for a quarterly retention scan of new local employers. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 4–6 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Bengaluru |
| `[Functions we hire]` | Optional: ER&D, IT |
| `[Window]` | Optional: last 7 days |
| `[Our company]` | Optional: Contoso Retail |
| `[Context]` | Optional: we run a 900-person technology centre in Bengaluru |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my local talent-market watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one metro, e.g. Bengaluru]
- Functions we hire (optional): [e.g. ER&D (engineering and research), IT; default all]
- Window (optional): [default the last 7 days; up to 14]
- Our company (optional): [e.g. Contoso Retail; its own news is left out]
- Context (optional): [e.g. "we run a 900-person technology centre in Bengaluru"]

STEPS
1. Resolve City (and Functions) to Draup's exact names. If a search returns nothing for City, rerun it once for the country, keeping City items, and say so.
2. Run two news searches in City over the Window (up to 20 items each): (a) layoffs, phrased as a company cutting jobs or closing a site in City; (b) centre setups and expansions plus funding rounds, phrased as a company opening an office or raising money and hiring in City. If a search returns 20, say items may be missing.
3. Clean hard. Read the headline for who acts; tags can be wrong. One row per event (merge outlets). Drop hotel and shop openings, property and infrastructure tenders, government visits or "interest in expanding", temporary shutdowns where staff return, roundups (list named companies as "leads to check") and earlier-year stories.
4. Tag each kept event, first match wins:
   - Release: job cuts, a closure or an exit programme affecting staff in City; if the story names only the country, mark "city share not stated".
   - Demand: a new or expanded office or centre with stated hiring or functions, or a funding round to grow a team in City; work moving into City counts, even if the company cuts elsewhere.
   - Capacity: an office lease or site with no hiring stated.
5. For the biggest Release and up to 3 Demand events, find the company in Draup (pick the parent; if the name returned is not the company in the story, retry once by name; if still different, mark it "not matched" and use none of its figures). Pull its monthly postings in City (complete months): last 3 vs the 3 before. Say if postings lag the story's stated plan.
6. Flag events that name a function we hire for.

OUTPUT
- Bottom line: 2 sentences: whether talent pressure in City rose or eased, and the event that matters most for us.
- Recommended next step: one action with an owner and a date and the event behind it.
- "This week in City": Date captured | Company | Tag | What happened (jobs or seats, as reported) | Postings in City, last 3 vs prior 3 months. Up to 10; our functions first.
- "Net read": one line: Release, Demand and Capacity counts, with reported jobs.
- "Watch next week": up to 3 bullets.
- Gaps: news captures announced moves only; small cuts and quiet openings are often missing.
- Detail: leads to check; not matched; drops by reason (counts); window and searches.

RULES
- A story mentioning City only as background is not an event.
- Under 30 postings in either 3-month window: counts only, no percentages; write "too few to call" (editable default).
- Multi-year job targets are not this week's hiring; show them with their year.
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every place, function and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs, as reported, captured 14–28 Nov 2026"; "postings in Bengaluru, Aug–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (7 days by default here, up to 14). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup weekly sweep of [City], last [7] days: layoffs, new or expanded centres and funding rounds, each tagged release, demand or capacity, with recent postings for the top movers and what matters for our [Functions we hire] hiring.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Talent affected by recent layoffs" for Software Development Engineer in the same city's country, so we know when this week's affected employees are likely to be free.
```

```text
Run "Talent news on one company" for the top Demand company, focused on this city.
```

```text
Repeat this sweep for Hyderabad and show which events affect both cities.
```

```text
Write a short weekly note for our site leadership from this sweep. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Expect many raw items to be dropped: leases, hotels and government announcements fill these categories, so the cleaning step is where the value is.
- Run it on the same day each week and paste last week's answer if you want only what is new.
- A big opening next to your site is often a retention signal as much as a hiring one; share it with the site HR lead.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
