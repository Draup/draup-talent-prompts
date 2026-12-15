[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What peers run from their centres

> **For up to 3 peers with a centre in one city: the people Draup tracks there, what functions and work types they hire for there, a scope label per peer and which of your planned functions are already proven locally.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you set the charter for a new centre, or when the board asks "what do companies like us already run from this city?". Use "Industry peers with centres in a city" first to find which peers are there, "Map a company's sites and new locations" to follow named competitors across cities, and "Who I'd compete with in a city" for every employer hiring your roles. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 4–6 min | Company workforce, Talent flow, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Hyderabad |
| `[Peers]` | woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com |
| `[Our planned scope]` | Optional: IT, data, claims operations, actuarial support |
| `[My company]` | Optional: Woodgrove Insurance |
| `[Context]` | Optional: board wants peer evidence before approving a 500-person charter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my capability-centre benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Hyderabad]
- Peers: [up to 3 company websites that run a centre there, e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com]
- Our planned scope (optional): [functions or work we plan to place, e.g. "IT, data, claims operations, actuarial support"]
- My company (optional): [left out, e.g. Woodgrove Insurance]
- Context (optional): [e.g. "board wants peer evidence before approving our charter"]

STEPS
1. Resolve the city and say which name was used. Find each peer by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 peers.
2. For each peer, two pulls: (a) its job postings in the city by business function, last 12 months; (b) the people Draup tracks at the peer in the city at the end of the latest complete month (about 3 months ago). Under 50 tracked people: label it "no sizeable tracked presence".
3. For each peer, pull its top 10 posted titles in the city (last 12 months) and group them into work types (software, data and AI, testing, business analysis, industry operations such as claims, KYC or payments, risk and actuarial, finance, HR, leadership), and say what share of the peer's city postings the top 10 cover.
4. Per peer: share of its city postings in each function, its two largest work types, and how many leadership titles appear in its top 10.
5. One scope label per peer, checked in order, first match wins (editable defaults): Too few postings to read (under 30 in the city); Narrow tech (IT and technology hold 85%+ of its city postings); Broad (three or more non-IT functions each hold 5%+); Tech plus operations (an operations, finance or customer function holds 10%+); else Mixed.
6. If Our planned scope is given, map each planned function to Draup's business functions (or, if none matches, to the work types from step 3) and mark it Proven here (at least two peers each put 5%+ of their city postings into it, editable default), Thin (one peer) or Unproven (none).

OUTPUT
- Bottom line: 2 sentences: what peers mainly run from this city and what scope we can credibly place here first.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Peer centre scope": Peer | People Draup tracks in the city (month) | Postings, last 12 months | Largest functions (share) | Scope label. One row per peer.
- "Our scope against peers" (if given): Planned function | Peers posting in it | Verdict.
- Gaps: Draup doesn't show headcount by function, opening date, charter or vendor-run work; check with peers, the investment agency and partners.
- Detail: each peer's top 10 titles grouped by work type, and the raw function counts.

RULES
- Tracked people in the city is one Draup figure per peer, never split across functions, and never compared with reported headcount, site workforce figures or city employer counts.
- Function shares describe hiring over the last 12 months, not the size of each team: say so once.
- A peer with postings but under 50 tracked people in the city: show its postings, labelled "no sizeable tracked presence".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Job postings cover about the last 12 months unless I give dates.
- Tracked people are profiles Draup follows in the city (talent-flow data: print the month), not official headcount; they usually sit below it.
- Label every location figure city or country.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Peers] (up to 3) in [City]: the people Draup tracks there, which functions and job types they posted for there in the last 12 months, a scope label each, and whether [Our planned scope] are proven locally.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the top 10 titles for the peer with the broadest scope and what experience they ask for.
```

```text
Run the same check in [City B] so I can compare the two cities' peer scope.
```

```text
Which of these peers is ramping fastest in the city? Use "Centre openings by industry or place" for the last 6 months.
```

```text
Turn this into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick peers whose business mix looks like yours; a health insurer's centre often carries different work from a P&C insurer's.
- Postings show what a centre is growing, which often differs from what it already does; use peer conversations to fill in the rest.
- A function no peer hires for in the city may still work, but it often needs a longer ramp and more relocation.
- Run it again each quarter: scope labels shift as centres move from IT into operations and analytics.

## Related prompts

- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
