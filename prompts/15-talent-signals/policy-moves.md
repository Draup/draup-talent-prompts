[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Workforce policy moves at my rivals

> **A 90-day read of rivals' people policies (office attendance, hiring or pay freezes, campus pauses, exit programmes, visa sponsorship, AI rules for staff), each with its status and what it means for your retention, recruiting pitch and employer brand.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, before an EVP or retention review, or when candidates start citing a rival's policy. Use "Weekly talent sweep of my competitors" instead for layoffs, sites, leaders and deals, and "Turn brand strengths into recruiting messages" to turn the result into messaging. | CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rivals]` | contosocloud.com, proseware.com, relecloud.com, cohosoftware.com |
| `[Window]` | Optional: last 90 days |
| `[Our policies]` | Optional: hybrid, 3 office days; campus hiring steady; visa sponsorship offered |
| `[Context]` | Optional: we hire cloud engineers in Seattle and Bengaluru |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-policy intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 5 company websites, e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com — skip if you saved talent competitors with the start-here prompt]
- Window (optional): [default the last 90 days; up to 180 for office-attendance rules]
- Our policies (optional): [e.g. "hybrid, 3 office days; campus hiring steady; visa sponsorship offered"]
- Context (optional): [e.g. "we hire cloud engineers in Seattle and Bengaluru"]

STEPS
1. Find each rival by website and pick the parent (not a subsidiary or sister company); if the name returned is not the company I meant, retry once by name.
2. Search Draup news in two passes, without a category filter (policy stories often have none), naming the rivals in each search question: (a) hiring and pay: hiring, pay or promotion freezes, campus hiring pauses or withdrawn offers, voluntary exit or retirement programmes, visa sponsorship changes, rehiring former staff; (b) ways of working: office-attendance rules, remote-work changes, rules tying AI use to roles or performance reviews, fewer management layers. Up to 20 items each.
3. Clean: keep only a rival's own policy for its own employees. Drop products sold to customers (e.g. attendance-tracking software), research or policy papers, pure layoff stories with no policy element, roundups and opinion. Keep a government action only when it changes the rival's practice (e.g. sponsorship suspended) and label it "external". Merge outlets; flag older policies re-reported now.
4. Code each item: rival, policy, direction for employees (tighter, looser, neutral), scope (countries, levels, teams), effective date and status: in effect, announced, reported (outlets citing their own sources) or unverified (anonymous posts only; show any clarification).
5. Write the implication for us; default readings: a tighter office rule → recruit people who want flexibility; a campus pause → less competition for graduates there; an exit programme → experienced, often senior, talent coming to market; sponsorship cut → candidates who need sponsorship look elsewhere; AI-linked performance rules → staff worried about job security; rehiring former staff → our own alumni are being approached.
6. If I gave Our policies, compare each rival move with ours: Advantage (ours is more attractive to the same candidates), Parity or Exposure.

OUTPUT
- Bottom line: 2 sentences: the policy move that matters most and what it means for our retention or recruiting pitch.
- Recommended next step: one action with an owner and a date (e.g. "Employer-brand lead adds a flexibility message to Seattle engineering ads this month") and the item behind it.
- "Policy moves": Date captured | Rival | Policy (scope) | Status | What it means for us. Up to 8, in effect and announced first.
- "Where we stand" (only if Our policies given): Policy area | Rivals' direction | Us | Advantage, Parity or Exposure.
- Gaps: news shows public policies only; team-level rules and quiet freezes are often missing.
- Detail: unverified items with any clarification; re-reported older policies; dropped items by reason.

RULES
- Unverified items stay out of the bottom line and never drive the next step.
- A policy for one team, level or country is not company-wide; say who it covers.
- Use neutral wording; never call a rival's staff unhappy on the strength of one article.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; list rivals with no kept item as "no policy news found". A missing row means Draup didn't recognise the name, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "office days per week, as reported, captured 21 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Never output individuals' names, quotes or profiles from articles.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup read of [Rivals]' workforce policy moves, last [90] days: office rules, hiring or pay freezes, campus pauses, exit programmes, visa sponsorship, AI rules for staff; status, implication for us, compared with [Our policies].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the Advantage rows into three recruiting messages with "Turn brand strengths into recruiting messages".
```

```text
Repeat this for office-attendance rules only, over the last 180 days.
```

```text
Which of these rivals are also cutting jobs? Run "Weekly talent sweep of my competitors" for them.
```

```text
Draft a half-page note for our CHRO on rivals' policy moves and where we are exposed. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Policy stories rarely carry a news category, which is why the search runs without one; expect to drop product and opinion pieces.
- Office-attendance rules are often announced once and re-reported for months; check the first-announced date before treating one as new.
- A rival's exit programme can be the best senior-hiring window of the year, but outreach usually works better when it leads with your offer, not their programme.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Turn brand strengths into recruiting messages](../../prompts/10-employer-brand/messaging.md): Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
