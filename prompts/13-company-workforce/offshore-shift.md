[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is a company moving work offshore?

> **Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A bank, insurer or other peer is rumoured to be moving roles to India, Poland or Mexico, or before a location or retention review. Use "Map a company's sites and new locations" for the metro-level footprint of up to 3 companies against your cities, "Where a company's people are, by country" if you don't yet know which countries to test, and "Nearshore options for a high-cost home team" to choose where your own team should go. | HR Business Partner, Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership | Everyone | 4–6 min | Talent flow, Company workforce, Hiring demand, News signals, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | fabrikambank.com |
| `[Home country]` | United Kingdom |
| `[Offshore countries]` | India, Poland |
| `[News window]` | Optional: 12 months |
| `[Context]` | Optional: our operations analysts keep getting offers from their India centres |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikambank.com]
- Home country: [e.g. United Kingdom]
- Offshore countries: [1-2, e.g. India, Poland]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "their India centres keep hiring our analysts"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use full country names.
2. For each country: month-by-month talent flow filtered to that country, for the 24 months ending about 3 months ago: hires, exits and people Draup tracks. Split into the earlier 12 months (A) and the latest 12 months (B).
3. Each country's share of hires among my countries in A and in B (change in points), and its change in people tracked from the end of A to the end of B.
4. Postings: monthly postings for each country, last 12 months. Each country's share of postings among my countries in the first 3 complete months vs the last 3 complete months.
5. News in my window, company as actor: centre setups, openings and expansions in my offshore countries; job cuts, closures or relocations in my home country. Count a repeated story once; if a country filter returns nothing, retry once without it and keep stories naming the country.
6. Verdict (first match wins; editable defaults):
   - "Moving offshore": offshore share of hires up 5 points or more from A to B, and offshore share of postings up or home tracked people falling.
   - "Moving toward home": offshore share of hires down 5 points or more.
   - "Growing in both": tracked people up in every country, shares within 5 points.
   - "No clear shift": everything else.
   If the news points the other way, say so: announcements lead, flow lags about 3 months.

OUTPUT
- Bottom line: 2 sentences: the verdict with its biggest number, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Country shift": Country | Hires A → B | Share of hires A → B | People tracked, end A → end B | Postings share, first 3 → last 3 months. One row per country.
- "Announcements": up to 4 dated bullets, as reported.
- Gaps: shares are among the countries I named only; flow can't be split by business function; Draup can't see work moved to vendors.
- Detail: monthly hires, exits and postings per country; news kept and dropped.

RULES
- Under 30 hires in either window for a country: write "thin data" and leave its share out of the verdict.
- Never add tracked people across countries or compare them with reported or announced headcount.
- Judge the shift on hires and postings together; a change in exits alone is not a move.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and country to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print both windows and never report months after them. No percentages on fewer than 30 moves.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- News: state the window (12 months unless I change it). The company must be the actor and the place in the text must match the tag; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported"; if sources conflict, say so.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Company] moving work from [Home country] to [Offshore countries]? Share of hires per country over two 12-month flow windows, people tracked, share of postings (first vs last 3 months), centre and job-cut news, a verdict and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which metros in [Offshore country] gained the most hires for [Company] in the latest window? Top 8 with exits and net.
```

```text
Run the same check for [Peer company] and tell me whether both are moving the same way.
```

```text
Which job families grew fastest in [Offshore country] at [Company] over 24 months?
```

```text
Write a 120-word note for our location-strategy team on what this means for our own sites. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Announcements usually run ahead of the data: a new offshore centre shows in news months before its hires appear in talent flow.
- Shares only compare the countries you name; add a third country if you suspect work is moving somewhere else.
- A falling offshore share alongside home-country cuts is unusual; check whether work is moving to vendors instead.

## Related prompts

- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Where a company's people are, by country](../../prompts/13-company-workforce/country-footprint.md): A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.
- [Nearshore options for a high-cost home team](../../prompts/04-location-strategy/nearshore.md): For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
