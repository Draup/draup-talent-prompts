[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What's new since last week

> **Paste last week's sweep or brief and get only what changed: new items, updates on open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire, so the weekly read stays short.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every Monday after your first sweep, when you already have last week's "Weekly talent sweep of my competitors" (either mode). Use that prompt instead for a fresh full list, and "Is this layoff rumour real?" to dig into one disputed item. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Last week's sweep]` | the signals table from last Monday's sweep, pasted |
| `[Competitors]` | Optional: contosocloud.com, proseware.com, relecloud.com, cohosoftware.com |
| `[Since]` | Optional: the date of last week's sweep |
| `[Our locations]` | Optional: Seattle, Dublin, Bengaluru |
| `[Context]` | Optional: we compete for cloud engineers and enterprise sellers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Last week's sweep: [paste last week's answer from "Weekly talent sweep of my competitors" (either mode), or its signals table]
- Competitors (optional): [up to 8 websites, e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com; default the companies in the pasted sweep]
- Since (optional): [default the date of the pasted sweep, or 7 days ago]
- Our locations (optional): [e.g. Seattle, Dublin, Bengaluru]
- Context (optional): [e.g. "we compete for cloud engineers and enterprise sellers"]

STEPS
1. Read the pasted sweep into an open-items list: company, type, what happened, figure as reported, status (read labels in the text if there is no status column) and date. Say how many items you found; if nothing is pasted, ask for it.
2. Use the company names in the pasted sweep; look up only new companies by website, picking the parent; if the name returned is not the company I meant, retry once by name.
3. Search Draup news from Since to today in two passes, naming the companies in each search question: (a) layoffs plus centre setups and expansions; (b) leadership changes plus mergers and acquisitions (up to 20 items each; batches of 5 companies). Rephrase once if empty.
4. Clean: keep items where the company is the actor; merge outlets; drop roundups, stock commentary, interviews, property and financing deals, and earlier events re-reported.
5. Match every kept item to the open-items list:
   - Repeat: the same event with nothing new (drop it, count it).
   - Update: the same event with a new fact: a company confirmation or denial, a new number, sites or functions named, a date set, a deal closed or blocked, exit terms.
   - New: an event not on the list. A same-week claim and denial: one New row, "disputed".
6. Mark open items to retire, first match wins: an unverified item the company has denied with no confirming report; a property or financing deal, or a closed deal with no people effect; any item with no new coverage for 30 days (editable default).
7. Flag items touching Our locations or a function we hire for.

OUTPUT
- Bottom line: 2 sentences: what changed since last week and whether it changes any action we took.
- Recommended next step: one action with an owner and a date, and the update or new item behind it.
- "New this week": Date captured | Company | Type | What happened (as reported) | So what for us. Up to 6, items touching us first.
- "Updates to open items": Company | Item | Last week | Now | Change to our action. Up to 6; if none, write "No updates".
- "Retire": one line each, with the reason.
- Gaps: news shows announced moves only; silence is not confirmation.
- Detail: repeats dropped (count), other drops by reason, window, companies.

RULES
- An update needs a new fact, not a new outlet.
- Anonymous-post items stay "unverified" until a company statement, an official filing or an outlet citing its own sources confirms them; show any company denial.
- A figure carried by one outlet only is "single source".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; list companies with no new items as "nothing new". A missing row means Draup didn't recognise the name, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut, as reported, captured 24 Nov"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (since the pasted sweep; 7 days by default here). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Leadership news is reported as counts by level, function and direction only. Never output individuals' names, profiles or contact details.
- Keep to about 350 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Here is last week's talent sweep: [Last week's sweep]. Using Draup news since then, show only new items, updates to open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Is this layoff rumour real?" on the most important unverified item that is still open.
```

```text
Run "Turn a news item into actions" on the most important new item.
```

```text
Merge this week's changes into a clean open-items list I can paste next Monday.
```

```text
Write three bullets on this week's changes for our TA leadership channel. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Paste the whole answer, including Detail and any "unverified" or "single source" labels; the update check depends on knowing what was unverified last week.
- Run it on the same weekday each week so the windows neither overlap nor leave gaps.
- A quiet week is useful information: it often means last week's stories are settling, not that nothing is happening.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Is this layoff rumour real?](../../prompts/15-talent-signals/rumour-check.md): For one layoff claim from a forum, a social post or the grapevine: a Confirmed, Partly confirmed, Disputed or Unverified verdict from Draup news and any company statement, the company's hiring trend in that team and place, and what would settle it.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.
- [News that could hurt our employer brand](../../prompts/10-employer-brand/news.md): A 90-day read of layoffs, restructuring, centre openings, hiring plans and HR leadership news about you and up to two talent rivals, with the stories candidates are most likely to raise and an honest recruiter answer for each.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
