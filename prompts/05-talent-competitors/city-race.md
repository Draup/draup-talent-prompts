[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which rivals are growing in our city

> **For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a local hiring push or site expansion in a city you share with competitors. Use "Which cities a rival is growing in" to see one rival across all its cities. | Talent Acquisition Leader, Location Strategy & GCC, HR Business Partner | Everyone | 4–6 min | Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Bengaluru |
| `[Rivals]` | tailspinbank.com, fabrikamgoods.com, cohobank.com, litwaregoods.com |
| `[Our company]` | Optional: contosoretail.com |
| `[Job family]` | Optional: Software Developers |
| `[Context]` | Optional: we plan to add 200 engineers here next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my local talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Bengaluru]
- Rivals: [up to 4 websites, e.g. tailspinbank.com, fabrikamgoods.com, cohobank.com, litwaregoods.com — skip if you saved talent competitors]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Software Developers; default: all]
- Context (optional): [e.g. "we plan to add 200 engineers here next year"]

STEPS
1. Resolve the city to Draup's metro name (e.g. "Bengaluru Area, India") and say which name you used. Find each company by website; pick parents; use exact names. Up to 4 companies including ours in the first pass (about 3 lookups each); offer to continue with more.
2. For each company, over the default window (the 12 months ending about 3 months ago) and filtered to the city (and job family): pull its row for that metro (hires, exits, net) and its workforce change there (net and %).
3. From the change and its percentage, work out each company's tracked workforce in the city at the start (change ÷ percentage × 100) and at the end. Local hiring rate = hires ÷ average workforce × 100; local attrition rate = exits ÷ the same base × 100.
4. If a company returns nothing for the city, record "no tracked presence"; never write zero. If its change is 0%, skip its rates rather than divide by zero.
5. Rank companies by net gain.

OUTPUT
- Bottom line: 2 sentences: who is building up fastest in this city and who is losing people we could hire.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead targets the rival with the highest local attrition in next month's campaign") and the number behind it.
- "Local race": Company | Hires | Exits | Net | Growth %. Sorted by net gain; ours marked.
- "Who to recruit from": up to 3 bullets: rivals with 50 or more local exits and a local attrition rate above ours (or above the group median if we're not included).
- Gaps: local figures are people Draup tracks at each company in the metro, not official site headcount; Draup can't see planned openings, so check news and site announcements.
- Detail: tracked workforce at start and end; local hiring and attrition rates; window; filters; metro name used.

RULES
- Rank only companies with 30 or more local moves; list the rest as "small local presence" with counts only (editable default).
- Compare companies with each other; never compare a local tracked workforce with a reported headcount.
- Call a company "building up" when local growth is 5% or more over the window (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "local net gain, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop moves between a company and its own subsidiaries or parent. City figures cover only moves with a recorded location: compare companies with each other, never with company-wide totals. No percentages on fewer than 30 moves.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [City], rank [Rivals] and us by net talent gain from Draup talent flow, latest tracked 12 months: hires, exits, net, local growth %, local attrition rate, and which rivals are losing people we could hire.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat this for Software Developers only.
```

```text
For the fastest-growing rival, run "Which cities a rival is growing in" to see whether this city is its main bet.
```

```text
For the rival losing the most people here, run "Where a rival's leavers go" filtered to this city.
```

```text
Draft a short local market note for our site leader. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use Draup's metro name for the city; a bare city name may not match.
- A company with a small local presence can still post a high growth percentage; the 30-move floor keeps it out of the ranking.
- Add your own company so the ranking shows where you stand, not just the rivals.

## Related prompts

- [Which cities a rival is growing in](../../prompts/05-talent-competitors/growth-by-city.md): The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Where local centre staff move to](../../prompts/04-location-strategy/leaver-magnets.md): For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
