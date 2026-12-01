[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which cities a rival is growing in

> **The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning sourcing campaigns or site decisions around a competitor's footprint. Use "Which rivals are growing in our city" to compare several rivals in one city, and "Is a rival growing or shrinking?" for the month-by-month story. | Talent Acquisition Leader, Location Strategy & GCC, CHRO & HR Leadership | Everyone | 2–4 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival]` | adatum.com |
| `[Our sites]` | Optional: Portland, Bengaluru, Kraków |
| `[Job family]` | Optional: Computer Hardware Engineering |
| `[Country]` | Optional: India |
| `[Context]` | Optional: we're opening a design centre in Penang |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. adatum.com]
- Our sites (optional): [cities, e.g. Portland, Bengaluru, Kraków — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Computer Hardware Engineering; default: all]
- Country (optional): [e.g. India; default: all]
- Context (optional): [e.g. "we're opening a design centre in Penang"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name. If I gave a job family, check it against the families Draup tracks at this rival and use the exact name.
2. Pull the rival's profile (reported headcount) and its overall workforce change over the default window (the 12 months ending about 3 months ago), with my filters. From the change and its percentage, work out the people tracked at the start (change ÷ percentage × 100) and at the end. Work out coverage from the unfiltered change (one more lookup if I set filters): a filtered count covers only that slice.
3. Pull the rival's metros three ways, same window and filters: busiest by total moves (top 10), biggest net gains (top 8; skip if the busiest list already shows 8 net gainers), biggest net losses (top 8).
4. For each metro show hires, exits and net. Keep "Remote" as its own row. Label every place as a metro or a country.
5. If I gave our sites, resolve each to Draup's metro name and mark where the rival is growing or shrinking in the same metro.

OUTPUT
- Bottom line: 2 sentences: where the rival is building and where it is shrinking, and what that means for our recruiting or site plans.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Growing in": Metro | Hires | Exits | Net. Top 8 by net gain.
- "Shrinking in": Metro | Hires | Exits | Net. Top 8 by net loss, with "recruiting window" flags.
- "Overlap with our sites": up to 3 bullets.
- Gaps: Draup can't see site plans or why people left; check announcements and your own applicant flow.
- Detail: busiest 10 metros by total moves; window; filters; overall change; people tracked; reported headcount; coverage.

RULES
- A metro is a trend only with 30 or more total moves (editable default); mark smaller ones "minor" and keep them out of the bottom line.
- If the biggest net loss is under 30 moves, say the rival isn't shrinking meaningfully anywhere instead of listing small losses.
- Flag a "recruiting window" where exits are at least 1.5× hires and 50 or more (editable default).
- Metro figures are moves at the rival's sites in that metro, not its site headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "net change, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where is [Rival] growing and shrinking? Draup talent flow by metro, latest tracked 12 months: top 8 net gains, top 8 net losses with recruiting-window flags, overlap with [Our sites], coverage check.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the biggest shrinking metro, run "Where a rival's leavers go" filtered to that metro's country.
```

```text
Now run "Which rivals are growing in our city" for the metro where we overlap most.
```

```text
Repeat for Computer Hardware Engineering only and show which metros change.
```

```text
Draft a short brief for our location-strategy team on the rival's footprint shifts. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Head-to-head with one rival" for this rival, filtered to its fastest-growing metro, to see whether it is hiring from us there.
```

## Tips for better results

- Net gains in an offshore hub alongside losses at headquarters often mean work is moving, not shrinking; read both tables together.
- Shrinking metros are usually the quickest sourcing wins: people there know the work and may be open to a local move.
- Add a job family when the rival is a large conglomerate; company-wide metro moves can hide the team you care about.

## Related prompts

- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Where rivals are building sites](../../prompts/04-location-strategy/rival-footprints.md): For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
