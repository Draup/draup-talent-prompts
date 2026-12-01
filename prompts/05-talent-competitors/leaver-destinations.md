[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where a rival's leavers go

> **The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A rival is restructuring or losing people and you want to recruit from it, or as a staffing or search firm sizing a candidate pool. Use "Head-to-head with one rival" when you only care about the flow between you two, "Talent risk after a rival's acquisition" after an acquisition, and "Which rivals are cutting, and who gains" to sweep up to 3 rivals at once. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | Talent flow, Company workforce, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival]` | adatum.com |
| `[Our company]` | Optional: fabrikam.com |
| `[Job family]` | Optional: Computer Hardware Engineering |
| `[Location]` | Optional: United States of America |
| `[Context]` | Optional: we need 40 verification engineers this year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. adatum.com]
- Our company (optional): [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Computer Hardware Engineering; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "we need 40 verification engineers this year"]

STEPS
1. Find the rival (and our company) by website; pick parents, not subsidiaries; use exact Draup names. Check a job family against the families Draup tracks at the rival.
2. Pull the rival's exits and attrition rate for the default window, with my filters. Average people tracked = exits ÷ attrition rate × 100; for coverage, compare the unfiltered figure (one more lookup if I set filters) with its reported headcount.
3. Pull the rival's top 15 destinations by exits, same window and filters.
4. Clean: drop the rival's own parent and subsidiaries; flag a recently spun-off former unit (people moving there may not have changed jobs); drop "Self Employed" and unnamed rows; merge one group's entries.
5. Find our row in the rival's flow using our exact Draup name in quotes (retry once with the plain name; read only our row): their exits to us and our moves back to them. Our share = their exits to us ÷ their total exits; give our rank among destinations.
6. Group destinations: same-industry, large tech, services and consulting, other.
7. Pull news from the last 90 days (up to 365) where the rival is the actor: layoffs, restructuring, closures. Flag items dated after the flow window.

OUTPUT
- Bottom line: 2 sentences: where the rival's people go, whether we get our share, and the opening for us.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Where they go": Company | Exits from rival | Moves back to rival | Net for rival. Top 10.
- "Our share": one line: our count of their exits, our share %, our rank, and our moves to them (net for us).
- "News that widens the pool": up to 3 bullets: date, what happened, as-reported numbers.
- Gaps: Draup can't see who is open to a move now; check your applicant data.
- Detail: window; filters; total exits; attrition rate; people tracked; reported headcount; coverage; top-10 share of exits; destination groups; removed rows.

RULES
- Call a destination "out-recruiting us" when it takes at least twice our number from the rival and 30 or more (editable default).
- Give our share as a percentage only if the rival's total exits are 30 or more.
- Never present moves into a spin-off as people choosing a competitor.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where do [Rival]'s leavers go? Draup talent flow, latest tracked 12 months: top 10 destinations, our share of their exits and rank, who takes twice our number, plus layoff news from the last 90 days.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat this for Computer Hardware Engineering only and show how the destinations change.
```

```text
Run "Which cities a rival is growing in" for the same rival to see where its exits are concentrated.
```

```text
For the two companies out-recruiting us, show who they hire from besides this rival.
```

```text
Draft a three-bullet pitch to a hiring manager on why now is the moment to recruit from this rival. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- The companies that out-recruit you for a rival's people are your real competition for that talent; study their offers, not only the rival's.
- Use the job-family filter for big employers; company-wide destinations are often dominated by teams you don't hire.
- Counts here come from the rival's side; your own talent-flow view of the same pair can differ slightly, so quote one side consistently.
- Leave the location filter off for a rival based mainly in one country: many moves carry no location, so the filter can hide most of its leavers and change who ranks first.

## Related prompts

- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Talent risk after a rival's acquisition](../../prompts/05-talent-competitors/acquisition-talent.md): For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- [Where local centre staff move to](../../prompts/04-location-strategy/leaver-magnets.md): For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside.
- [Deals that move talent in my market](../../prompts/15-talent-signals/deals-that-move-talent.md): Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
