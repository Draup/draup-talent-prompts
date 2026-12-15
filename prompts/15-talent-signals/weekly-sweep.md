[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Weekly talent sweep of my competitors

> **A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every Monday, or before a TA leadership stand-up. Use the full sweep for every item across up to 8 competitors, and phone-screen mode when you track up to 4 rivals and want news and hiring numbers in one read. Use "What's new since last week" once you have last week's sweep, "Hiring pace alerts for my watch-list" for a monthly, function-level pace check, "Talent news on one company" for a deeper 90-day read of one company, "Leadership shake-ups at my watch-list" for a quarter's pattern of leadership changes, and "This week's talent moves in my city" when you watch one metro rather than a list of companies. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Competitors]` | relebio.com, lamnapharma.com, southridgebio.com, tailspinbio.com |
| `[Mode]` | Optional: phone screen, hiring pace in United States of America, Sales & Marketing |
| `[Window]` | Optional: last 14 days |
| `[Our locations]` | Optional: Boston, Hyderabad, Barcelona |
| `[Context]` | Optional: we are Northwind Health, competing for clinical research talent |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Competitors: [up to 8 websites, e.g. relebio.com, lamnapharma.com, southridgebio.com, tailspinbio.com — skip if you ran the start-here prompt]
- Mode (optional): [full sweep (default), or phone screen with hiring pace in a place and function, e.g. United States of America, Sales & Marketing]
- Window (optional): [default last 14 days; up to 30]
- Our locations (optional): [e.g. Boston, Hyderabad, Barcelona]
- Context (optional): [e.g. "we are Northwind Health, competing for clinical research talent"]

STEPS
1. Find each competitor by website and pick the parent, not a subsidiary or sister company. If the name returned isn't the company I meant, retry once by name.
2. Search Draup news for the window in two passes, naming the competitors in each question: (a) layoffs, centre setups and expansions; (b) leadership changes, mergers and acquisitions (5 companies per batch). Rephrase once if a pass is empty or brings back nothing of its own kind (for example no leadership or deal item in pass b).
3. Keep items where the competitor is the actor, named in the headline or highlights. Drop roundups, commentary, product launches, interviews, board seats and re-reported events; re-tag mis-filed items; merge outlets (earliest capture date). Under 3 items left (editable default): widen once to 30 days and say so.
4. Tag each item: Talent release (layoffs, restructuring, closures), Talent competition (new site, hiring plan), Leadership change (VP, function, business-unit or country head) or Deal (acquisitions and outsourcing contracts, including staff transfers: state the talent effect; property or financing: "no talent effect"). Status: confirmed (company or filing), reported (unnamed sources) or unverified (anonymous posts). Mark the last 7 days "New". An item "touches us" when it names one of Our locations or a function we hire for (editable default).
5. Phone screen only: pick each rival's top item (touching us first, then confirmed release or site, talent deal, leadership change). Hiring pace: monthly job postings (last 12 complete months), last 3 months vs the 3 before: Rising +15% or more, Falling −15% or less, else Steady (editable defaults); "spike" if the latest month tops the average plus one standard deviation; a fall after an earlier spike month is "back to normal", not Falling. Watch level, first match wins: Act = a confirmed release or new site that touches us; Watch = any other release or site, Falling, a C-level change or a deal; Quiet = the rest.

OUTPUT
- Bottom line: 2 sentences: the most important move and what it means for our hiring.
- Recommended next step: one action with an owner and a date and the item behind it.
- Full sweep: "Signals this period": Date | Competitor | Type | What happened (as reported) | So what for us; up to 6, releases and competition first. Then leadership counts (competitor, level, direction) and "Quiet" competitors.
- Phone screen: "This week's brief": Rival | Top item (date, status) | Hiring pace | Leaders hired/promoted/left | Watch level, Act first; then up to 2 "Act on this week" bullets.
- Gaps: news shows announced moves only; postings are ads, not hires.
- Detail: other and unverified items, denials, monthly counts, drops by reason.

RULES
- Reported and unverified items never set Act or the bottom line; show any denial.
- Under 30 postings a month: counts only, "too few to call"; no postings: "unknown".
- Multi-year targets carry their year.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and function to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number (e.g. "jobs cut, as reported, captured 16 Nov"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (14 days here, up to 365). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job cuts are "as reported"; if sources conflict, say so.
- Leadership news is counts only; never output individuals' names, profiles or contact details.
- Keep to about 450 words (350 in phone screen) including tables, at most 2 tables up front (5 columns, 10 rows). Show top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Weekly Draup sweep of [Competitors], last [14] days: layoffs, new sites, leadership changes (counts only) and deals, deduplicated, with a 'so what' for [Our locations]. Phone-screen mode: up to 4 rivals, hiring pace, watch level.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Turn a news item into actions" for the most important item in this sweep.
```

```text
Run this again in phone-screen mode for our top 4 rivals, with hiring pace for Sales & Marketing in the United States of America.
```

```text
Check the unverified items in this sweep with "Is this layoff rumour real?".
```

```text
Next Monday, paste this sweep into "What's new since last week" so I only see what changed.
```

```text
Turn this sweep into five bullets for our TA leadership email. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Save your talent competitors once with the start-here prompt, then this runs every Monday with no edits.
- A quiet fortnight is common for any one company; the value is in the pattern over several weeks.
- Phone-screen mode works best with four rivals; at technology companies most engineers sit under ER&D rather than IT, so pick the function where your competition really is.
- Rumours travel fast in big-company news; an item marked unverified is worth watching, not a campaign, until the company or an official filing confirms it.

## Related prompts

- [What's new since last week](../../prompts/15-talent-signals/whats-new.md): Paste last week's sweep or brief and get only what changed: new items, updates on open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire, so the weekly read stays short.
- [Hiring pace alerts for my watch-list](../../prompts/15-talent-signals/hiring-pace-alerts.md): For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
