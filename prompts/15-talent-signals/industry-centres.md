[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Centre openings by industry or place

> **New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, or before a site-strategy or GCC review; monthly for a country or city where you hire or plan to. Give an industry, a place or both. Use "Map a company's sites and new locations" instead to follow 2–3 named competitors in depth, "Industry peers with centres in a city" for who already runs a centre there, "Monthly watch on our candidate cities" to track 2–4 shortlisted cities each month, and "Newly funded companies near my hubs" for smaller local employers. | Location Strategy & GCC, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 4–6 min | News signals, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry (optional if you give a place)]` | Banking & Financial Services |
| `[Place (optional if you give an industry)]` | India, or a city such as Hyderabad |
| `[Window]` | Optional: last 6 months |
| `[Centre types]` | Optional: technology, engineering, delivery, shared services |
| `[Our cities]` | Optional: Hyderabad, Manila |
| `[Our company]` | Optional: Contoso Retail |
| `[Context]` | Optional: we plan a second centre in 2027 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-signals analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry (optional if you give a place): [e.g. Banking & Financial Services]
- Place (optional if you give an industry): [a country or city, e.g. India or Hyderabad; default worldwide]
- Window (optional): [default 6 months, as openings are sparse; up to 12]
- Centre types (optional): [default capability, technology, engineering, delivery, shared-services and contact centres, and hiring regional headquarters]
- Our cities (optional): [e.g. Hyderabad, Manila]
- Our company (optional): [e.g. Contoso Retail; left out]
- Context (optional): [e.g. "we plan a second centre in 2027"]

STEPS
1. Resolve Industry and Place to Draup's exact names and say which were used.
2. Search Draup news for centre setups and expansions in the window, filtered by Industry, Place or both. Fallbacks, once each, said aloud: a narrow industry with no results → its broader industry; a city with no results → its country, keeping that city's items; under 5 kept after step 3 → one broader search (centres in Place without the industry filter, keeping Industry companies; or any office opening in Place).
3. Keep only Centre types. Drop factories and manufacturing expansions, warehouses, branches, sales-only offices, client and training centres, clinics, showrooms, unstaffed data centres, community hubs, treasury or licence-only offices, job-ad stories with no new site, and earlier-year stories. List renamed centres as "rebrands".
4. Note company (the actor, in the headline or highlights), city, type, seats or jobs as reported (with target year), skills named and capture date; merge outlets, keeping the earliest date.
5. Ramp check, up to 4 largest: find the parent company (retry by name if the match differs); pull its monthly job postings in that city, last 12 months, complete months only. First match wins: Not yet visible = under 5 in total; Started = none before the last 6 months; Ramping = last-6-month average at least double the earlier one and at least 5 a month; Slowing = under half the earlier average; Steady = the rest. If it already had a site there, say Steady can't separate the new centre.
6. For the 2 biggest Ramping or Started centres (else the 2 largest), pull the top 8 titles posted there (last 12 months).
7. Count kept centres by city, flagging Our cities. With a Place, also count layoff stories there (talent coming onto the market).

OUTPUT
- Bottom line: 2 sentences: who is building where and what it means for talent competition in our cities.
- Recommended next step: one action with an owner and a date and the number behind it.
- "New and expanded centres": Date | Company | City | Type and size (as reported) | Ramp. Up to 10, newest first.
- "City heat": City | Centres | Companies | Overlap with our cities. One city: 3 "What it means" bullets instead.
- Gaps: no leases, incentives or plans beyond the article; announced seats are capacity, not hires.
- Detail: top titles for the biggest ramps; rebrands; layoff count; filtered-out counts by reason.

RULES
- Ramp thresholds are editable defaults; under 30 postings in total, show counts, not percentages.
- Multi-year targets carry their year (e.g. "1,000 seats by 2030"); one-outlet numbers are "single source".
- A Ramping centre in one of Our cities that names skills we hire for is "direct competition".
- Never name people quoted in articles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, industry and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number (e.g. "job postings in Hyderabad, monthly average, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (6 months here, up to 365 days). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Seat and job numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup scan of new or expanded capability, technology and shared-services centres by [Industry] companies and/or in [Place], last [6] months: seats as reported, whether hiring there has started, city heat vs [Our cities].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the hottest city, run "One-page city talent profile" and tell me how much room is left in the talent pool.
```

```text
Repeat the scan for Life Sciences and show which cities appear in both industries.
```

```text
Run the same scan for a second country and compare the two on centres announced and ramps.
```

```text
Which of these companies' new centres post the same job titles we hire for in our own centre?
```

```text
Turn the centre table into a one-slide market update for our site leadership. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- News on new centres is mixed with branches, factories, warehouses and showrooms; the filter step matters more than the search, and the filtered-out counts show how much noise there was.
- The hiring check tells you whether an announcement is real yet: postings often start months before or after the press release.
- Run it for your own industry and one neighbouring industry; centres from adjacent sectors compete for the same engineers and analysts.
- Use a 6-month window for momentum and 12 months for a market-entry review; search a city rather than the country when you care about one metro.

## Related prompts

- [Newly funded companies near my hubs](../../prompts/15-talent-signals/funded-near-hubs.md): Companies that raised money or opened or expanded offices in your hub cities in the last 90 days, whether they have started posting jobs in your function there, and which of your teams they are most likely to recruit from.
- [This week's talent moves in my city](../../prompts/15-talent-signals/city-week.md): A weekly read of one metro: which companies are releasing people and which are opening or growing teams there, each tagged release, demand or capacity, with recent postings for the biggest movers and the one event that matters most for you.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
