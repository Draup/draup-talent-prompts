[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where rivals are building sites

> **For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, or when a competitor's expansion makes the news. Use "Who I'd compete with in a city" when you start from a city rather than companies, "Map a company's sites and new locations" for one company's full site map without my candidate cities, and "Centre openings by industry or place" to see every company opening in an industry or country. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 4–6 min | Company workforce, Talent flow, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Competitors]` | relecloudbank.com, southridgebank.com |
| `[Function]` | Optional: IT |
| `[My cities]` | Optional: Dallas, Bengaluru, Warsaw |
| `[My company]` | Optional: Woodgrove Bank |
| `[News window]` | Optional: last 12 months (up to 365 days) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Competitors: [2–3 websites, e.g. relecloudbank.com, southridgebank.com]
- Function (optional): [IT, ER&D (engineering and R&D), Finance & Accounting, Customer Support & Service, Human Resources, Sales & Marketing or Supply Chain; default all]
- My cities (optional): [e.g. Dallas, Bengaluru, Warsaw]
- My company (optional): [e.g. Woodgrove Bank]
- News window (optional): [default 12 months, as announcements are rare; up to 365 days]

STEPS
1. Find each competitor by website; check the name is the parent company I meant. If it is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Sites: per competitor, its top 25 sites for the Function (so My cities appear): metro, tracked site workforce, postings (12 months), tags (HQ, capability centre, new site) and hiring intensity (postings per site employee) vs its own normal range. All sites at 0 postings: say so; skip intensity.
3. Movement: per competitor, the 8 metros with the most hires and exits (with net).
4. Announcements: one news search for all competitors over the News window (centre setups and expansions). Keep new or expanded offices, tech hubs and engineering, delivery, operations and capability centres; drop analyst forecasts, client or charity facilities and education programmes. Date items by capture date.
5. Rate each competitor–city pair (rules below) and compare with My cities.

OUTPUT
- Bottom line: 2 sentences: where these competitors are putting people and what it means for us.
- Recommended next step: one concrete action (e.g. pre-empt hiring in a city) and the data point behind it.
- "Moves that matter": Competitor | City | Status | Evidence (figure or headline, date). Up to 10, Building and Scaling first.
- "Overlap with my cities" (if given): My city | Competitors present | Their site workforce | Net moves (12 mo) | Status.
- Gaps: what Draup doesn't show (lease sizes, incentives, unannounced headcount).
- Detail: sites, movement, dropped announcements.

RULES
- Status, checked in order, first match wins: Building (new-site tag, or a dated new or expanded office or centre in the city within the window); Shrinking (net loss); Scaling (net gain in its top 3 metros, or hiring intensity above its normal range); else Stable. No movement data: rate from sites and news, and say so (editable defaults).
- Hundreds of hires with almost no exits in a metro (or the reverse) usually signal an acquisition, transfer or layoff wave: flag it, don't rate it.
- Announced jobs and investment are "as reported"; keep an item only if the headline or highlights name the competitor and a place.
- Never name people quoted in news. Leave My company out.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group are not gains or losses. No percentages on fewer than 30 moves.
- News: state the window (12 months by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Competitors]: top sites for [Function], cities with the most hires and exits, centre announcements in the last 12 months; a Building, Scaling, Stable or Shrinking status per city and the overlap with [My cities].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Competitor] and refresh the table.
```

```text
For [City], run "Who I'd compete with in a city" for [Roles].
```

```text
Which skills is [Competitor] hiring for in [City]? Use its postings from the last 12 months.
```

```text
What changed since [Date]? Re-run and show only new Building or Scaling rows.
```

## Tips for better results

- Use websites, not names; it's the most reliable way to land on the parent company.
- Pick a function: all-function site lists mix branches and sales offices with tech hubs.
- Talent movement lags about 3 months; announcements fill the gap.
- Banks and big employers announce many "centres" that are client or education facilities; the prompt drops them, and Detail shows what was dropped.

## Related prompts

- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
