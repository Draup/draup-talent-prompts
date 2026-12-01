[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Peer location mix for one function

> **For you and up to two peers, what share of one function's people sits in each lower-cost country you test, how that share moved over 24 months, where each company hired the function last year, and your gap to the peer median.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You set the location mix in a multi-year workforce plan (for example how much of technology should sit in India or Poland by 2029) and leadership asks what comparable companies do. Use "Where a company's people are, by country" for every function at one company, "Is a company moving work offshore?" to test one peer's offshoring with news and postings, and "How fast are peers growing this function?" for how fast a function grows rather than where it sits. | Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company website]` | woodgrovebank.com — skip if you ran the start-here prompt |
| `[Peers]` | proseware-bank.com, fabrikampay.com |
| `[Function]` | technology (software development and technology management) |
| `[Countries to test]` | India, Poland |
| `[Our target]` | Optional: 60% of technology in India and Poland by 2029 |
| `[Context]` | Optional: our HR system shows 38% of technology staff in India today |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-location benchmarker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company website: [e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. proseware-bank.com, fabrikampay.com]
- Function: [plain words, e.g. technology]
- Countries to test: [1–2 lower-cost or offshore countries, e.g. India, Poland]
- Our target (optional): [e.g. "60% of technology in India by 2029"]
- Context (optional): [e.g. "38% of our technology staff are in India"]

STEPS (first pass: 3 companies × 1 country or 2 × 2, about 13 lookups; then offer the rest)
1. Find each company by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent; if ours isn't in Draup, compare the peers with my target.
2. Map the function to 1–3 exact job-family names: list the families Draup tracks at the first peer and search family names for the function's words (e.g. technology → Software Developers, Software & Technology Management). Use the same set everywhere; say which.
3. Per company: people Draup tracks in the function worldwide, monthly, over the 24 months ending about 3 months ago (one lookup); then the same per tested country (one lookup each). Share = country ÷ worldwide, same month, at start and end; change in points.
4. Per company: the function's hires by metro in the latest 12 months, all metros up to 100 (one lookup; if more exist, say so). Group metros by country (the last part of each name); hires share = the country's hires ÷ all hires returned.
5. Breaks: if a worldwide or country series of 100+ people moves 5% or more and by 20+ people in one month (editable defaults), treat it as a likely transfer, acquisition or re-tagging: name the month and measure that company from the month after, saying so.
6. Direction per company and country (first match wins; editable defaults): "Thin data" under 100 tracked in the function worldwide or under 30 in the country at the end, or under 30 listed hires; "Shifting there" share up 1+ point, or hires share 5+ points above the end share; "Shifting away" share down 1+ point, or hires share 5+ points below it; else "Steady".
7. Peer median end share per country (2 peers = their average; say so; include Thin peers but mark the median "rests on thin data"). Our gap = ours − median, in points; within 3 points = "in line" (editable default). Say whether my target sits inside, above or below the peers' range.

OUTPUT
- Bottom line: 2 sentences: where peers hold this function, which way they move, and where we or our target sit.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Location mix": Company | Function tracked, end | Country share, start → end | Hires share, latest 12 months | Direction. Ours first.
- "Against peers": Country | Peer median share | Ours (or target) | Gap (points) | Read.
- Gaps: shares are of people Draup tracks in these families (from profiles), not headcount; no contractors or vendor staff. Check your HR system's split.
- Detail: monthly series; metros by country; families used; break months.

RULES
- Shares use the company's tracked function in the same month as the base; never reported headcount, and never countries added up to make that base. A target that spans several countries is compared with the same countries' shares added together, labelled "combined". Compare companies on shares, not raw counts.
- If a company's function looks small for its size, say so and offer its largest subsidiaries.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, country and job family to Draup's exact name and say which was used. Check each came back: a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, Sep 2025–Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Where you check coverage (people tracked at the whole company ÷ reported headcount), warn under 30%. No percentages on under 30 moves; no months after the window end.
- Aggregate counts only; never output individuals' names or profiles.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Our company website] and [Peers], show what share of the [Function] workforce sits in [Countries to test] now vs 24 months ago, where each hired it last year, and our gap to the peer median.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same comparison for [second country] and add our third peer.
```

```text
For each peer, show the 3 metros in [country] where the function hired most in the latest 12 months, with exits and net.
```

```text
Turn the peer range into a 2029 location-mix target for us, with a year-by-year path from today's share.
```

```text
Check the last 365 days of news for centre openings or job cuts at [peer] that explain its shift.
```

```text
Run "Which cities can absorb our hiring?" for the country where our gap to peers is largest.
```

## Tips for better results

- Pick job families from the peer's own list rather than by name search alone; a family name can exist in Draup but hold few people at a given company.
- A one-month jump in a country often reflects a unit transfer or re-tagging, so measuring from the month after usually gives a fairer trend.
- When a peer's hires share runs well ahead of its current share, it is often an early sign that work is moving, before the headcount split shows it.
- Set your target as a range around the peer median rather than one number; each peer's mix also reflects its own history and regulators.

## Related prompts

- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [Where a company's people are, by country](../../prompts/13-company-workforce/country-footprint.md): A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.
- [Is a company moving work offshore?](../../prompts/13-company-workforce/offshore-shift.md): Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
