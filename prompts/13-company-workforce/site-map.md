[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Map a company's sites and new locations

> **The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, or when a company's or rival's expansion makes the news. Use "Where a company's function team sits" for one function's sites with headcount, "Which cities a rival is growing in" for hires and exits by metro only, "Who I'd compete with in a city" when you start from a city rather than from companies, and "Is a company moving work offshore?" for a country-level shift. | Location Strategy & GCC, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | Everyone | 4–6 min | Company workforce, Talent flow, News signals, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | proseware-industrial.com, adventure-works.com |
| `[Function]` | Optional: ER&D (engineering and R&D) |
| `[Region]` | Optional: India |
| `[Our cities]` | Optional: Bengaluru, Barcelona, Nashville |
| `[News window]` | Optional: 12 months |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [1–3 websites, e.g. proseware-industrial.com, adventure-works.com]
- Function (optional): [e.g. IT, ER&D, Finance & Accounting; default all]
- Region (optional): [country or region, e.g. India; default: worldwide]
- Our cities (optional): [e.g. Bengaluru, Barcelona — skip if you ran the start-here prompt]
- News window (optional): [default 12 months; up to 365 days]

STEPS (3 companies: about 10 lookups)
1. Find each company by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me. With a region, narrow steps 2 and 4 to it; if a subsidiary (e.g. a technology arm) may hold the region's people, offer to run it.
2. Talent flow by metro, per company (all functions; say so): top 10 metros by hires with exits and net, the metro count, then up to 3 metros with a net loss of 10+ (none: say so).
3. Sites per company: up to 50 site rows for the Function (all if none), collapsed to one row per metro with tag (HQ, capability centre, new site), postings (12 months) and, without a Function, top 2 functions; never add up site workforce. The list ignores my region, so for up to 3 core metros missing from it, pull the company's postings in that metro directly.
4. News: one search for all companies over my window: openings, expansions, relocations, closures, with date, place, type and job numbers.
5. Statuses per company–metro (editable defaults; show all that apply):
   - Core hub: top 5 by hires with at least 100 hires (or 5% of the company's hires in my region, if lower), or tagged HQ.
   - Growing: net gain of 20+ moves and hires at least 1.3 times exits.
   - New or emerging: an opening announced in my window, or 25+ postings with no tracked site workforce and under 50 hires.
   - Shrinking: net loss of 20+ moves and exits at least 1.3 times hires, or a reported closure.
   - Stable: the rest.
6. Our cities: which companies are present in each, with status and net moves.

OUTPUT
- Bottom line: 2 sentences: where these companies build and pull back, and what it means for us.
- Recommended next step: action, owner, date, supporting data point.
- "Site map": Company · Metro | Status | Hires / exits (flow window) | Postings (12 months) | Tag or news. Top 10 (top 4 per company with 2–3), Growing and New first, our cities marked.
- "Against our cities" (if given): Our city | Companies present | Status each | Net moves (flow window).
- "Announced": up to 5 bullets: company, date, place, what.
- Gaps: sites are inferred and site workforce often undercounts; an announcement doesn't prove a site is open.
- Detail: all metros; news dropped, with reasons.

RULES
- Count only company-confirmed openings, expansions or relocations; government invitations, MoUs, training partnerships, client or CSR facilities and roadshow "hubs" are not sites.
- Hundreds of hires with almost no exits in a metro (or the reverse) usually mean an acquisition, transfer or layoff wave: flag it and keep it out of Growing and Shrinking.
- A company with fewer than 300 hires in the window (in my region, if given) has a partial site picture: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once, else write "Not in Draup"; never drop an item silently.
- Window and unit on every number. Empty or odd step: say so, try one fallback; never fill gaps from memory or outside sources, never a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group don't count. No percentages under 30 moves.
- Site figures are Draup-tracked site workforce, not official headcount; never compare the two.
- News: state the window. The company must be the actor and the place in the text must match the tag; drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported"; flag conflicts.
- Keep to about 450 words (550 for 3 companies), 2 tables up front; top results first, then offer more.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map the sites of [Companies] (1–3; optional [Function], [Region]): top metros by hires, exits and net, site tags and postings, openings announced in 12 months, each metro rated core, growing, new, shrinking or stable, set against [Our cities].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the growing metros, which functions and titles is each company hiring for? Top 5 per metro.
```

```text
Which companies is [Company] recruiting from in [City]? Top 10, own subsidiaries removed.
```

```text
Add [Company] and refresh the map, showing only Growing or New rows that changed since [Date].
```

```text
Turn the site map into a one-slide summary for our location-strategy review. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Hires and exits by metro come from people's profiles, so they often reveal sites a company never announces, such as engineering pods inside a sales office.
- Pick a function when comparing rivals: all-function site lists mix branches and sales offices with technology hubs.
- A rival's growing site in one of your cities usually means rising offer pressure; add your cities to see overlaps at a glance.
- Large groups often run their technology or capability centres as separate companies; if a region looks thin, run that unit too.

## Related prompts

- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- [Is a company moving work offshore?](../../prompts/13-company-workforce/offshore-shift.md): Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Which cities a rival is growing in](../../prompts/05-talent-competitors/growth-by-city.md): The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
