[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where a company's people are, by country

> **A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need to know where a peer or client's workforce sits and which countries it is building in, before a location review or a GCC benchmark. Use "Is a company moving work offshore?" once you know which home and offshore countries to test, "Map a company's sites and new locations" for metro-level sites against your cities, and "Where a company's function team sits" for one function's sites. | Location Strategy & GCC, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership | Everyone | 2–4 min | Talent flow, Company workforce, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | adatumgoods.com |
| `[Countries to watch]` | Optional: India, Poland |
| `[Context]` | Optional: we are choosing a second hub and want to see where peers are building |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatumgoods.com]
- Countries to watch (optional): [e.g. India, Poland; default: the company's top countries]
- Context (optional): [e.g. "choosing a second hub; where are peers building?"]

STEPS (first pass: 5 countries plus any I named, about 10 lookups; then offer the next 3)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Note reported headcount.
2. Talent flow by metro, 12 months ending about 3 months ago: top 40 metros by hires, with exits and net. Group the metros by country (the last part of each metro name) and rank countries by hires. Keep the top 5 plus any country I named (at most 8).
3. Whole company: month-by-month talent flow for the 24 months ending about 3 months ago: hires, exits and people Draup tracks. Coverage = people tracked at the end ÷ reported headcount. If the 40 metros hold under 60% of the latest 12 months' hires, say the country ranking is partial.
4. Per country (one pull each): month-by-month flow for that country, same 24 months: hires, exits, people tracked at start and end.
5. Per country: share of the company's tracked people at start and end (country ÷ whole company, same month), change in points; change in tracked people (%); hires and exits in the latest 12 months.
6. Direction (first match wins; editable defaults):
   - "Thin data": under 30 hires in the latest 12 months.
   - "Building": tracked people up 5%+ and share up 0.5 points or more.
   - "Shrinking": tracked people down 5%+, or share down 0.5 points or more.
   - "Holding": everything else.

OUTPUT
- Bottom line: 2 sentences: where its tracked people are concentrated, where it is building fastest, and what it means for us.
- Recommended next step: one action, owner, date, and the number behind it.
- "Country footprint": Country | Share of tracked people, 24 months ago → now | Change in tracked people % | Hires / exits, latest 12 months | Direction. Up to 8 rows, sorted by share now.
- "Top metros": one line per Building country: its 2 biggest metros by hires, with net.
- Gaps: shares are of people Draup tracks, not headcount; countries with many small sites may be missing; all functions; no contractors or vendor staff.
- Detail: metros by country; monthly people tracked per country.

RULES
- Every share uses the same base: whole-company people tracked in the same month. Never divide by reported headcount, and never add countries to make a total.
- If coverage is under 30%, warn that the country mix may reflect where Draup sees profiles, and offer to run the largest subsidiaries.
- A country I named that has no flow: write "Not in Draup" for it, not zero.
- If a country's people tracked move 10% or more in a single month, treat it as a likely transfer, acquisition or re-tagging: name the month, and measure that country from the month after, saying so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and country to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print both 12-month windows and never report months after them. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Label headcount as reported or people Draup tracks; never compare across them.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where are [Company]'s people by country? Top 5 countries by hires, each one's share of tracked people now vs 24 months ago, growth, hires and exits, a Building / Holding / Shrinking call, and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the next 3 countries the same way.
```

```text
Run "Is a company moving work offshore?" for [Company] with [home country] as home and the fastest-building country as offshore.
```

```text
Which job families grew most in [Building country] at [Company] over the same 24 months? Top 5 with people tracked at start and end.
```

```text
Write a 120-word note for our location-strategy team on where [Company] is building. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A country can gain share while shrinking in people if the rest of the company shrinks faster; read the share and the change together.
- Large companies often record some sites under separate subsidiary profiles, so a missing country may sit in a unit rather than nowhere.
- Pair a Building country with news of a centre opening before acting: the data lags announcements by a few months.

## Related prompts

- [Is a company moving work offshore?](../../prompts/13-company-workforce/offshore-shift.md): Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Where rivals are building sites](../../prompts/04-location-strategy/rival-footprints.md): For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities.
- [Compare an industry in two countries](../../prompts/14-industry-outlook/two-countries.md): One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
