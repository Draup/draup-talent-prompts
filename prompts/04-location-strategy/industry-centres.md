[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Industry peers with centres in a city

> **How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Validating a city for a capability centre ("who like us is already there?") or benchmarking peers before a business case. Use "Who I'd compete with in a city" to see all big employers and who is hiring your roles, "Centre openings by industry or place" for recent announcements, and "What peers run from their centres" to see which functions and roles those peers staff there. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | Everyone | 2–4 min | Company directory, Company workforce, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Chennai |
| `[Industry]` | Automotive |
| `[Minimum company size]` | Optional: 1,000 employees |
| `[My company]` | Optional: Fabrikam Manufacturing |
| `[Context]` | Optional: weighing Chennai for a 300-person engineering centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my capability-centre location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Chennai]
- Industry: [your industry, e.g. Automotive]
- Minimum company size (optional): [reported employees, e.g. 1,000]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "weighing Chennai for a 300-person engineering centre"]

STEPS
1. Resolve the city and industry to Draup's exact names; say which were used.
2. Count the companies whose main industry is Industry and that run a capability centre in the city; also count all companies with a capability centre there, for context.
3. List the 10 largest of those industry companies by reported headcount (apply the size filter if given). For each keep: HQ country, reported headcount, workforce growth, hiring and attrition rates (company-wide), number of capability-centre locations, and flags for recent centre expansion, layoffs and mergers.
4. Pull the 50 largest employers in the city for Industry by Draup-tracked local workforce, and match them to the list to get each peer's local presence. A peer missing from that list is "not in the city's top 50", never 0; it may be tracked under a subsidiary name.
5. Give each peer one size class from the local list: Anchor (among the city's 10 largest employers in Industry), Established (elsewhere in the list's top third, using Draup's own cut-off), Light (lower, or not in the top 50). Add a signal tag where it applies: Expanding (centre-expansion flag and positive workforce growth) or Watch (layoff flag) (editable defaults).
6. From the local employer list, pick up to 5 large industry employers that aren't in the capability-centre list (often domestic firms or plants).

OUTPUT
- Bottom line: 2 sentences: how established this city is for your industry and what that means for setting up here.
- Recommended next step: one concrete action (e.g. which peer centres to benchmark, or which talent pool to test) and the data point behind it.
- "Peers with a centre here": Company | Tracked workforce in city | Company workforce growth | Signals | Class (size; signal). Up to 10.
- "Big local employers without a tagged centre": Company | Tracked workforce in city. Up to 5.
- Gaps: what Draup doesn't show (centre size by function, opening date, lease, incentives) and what to check internally.
- Detail: the counts and filters used; reported headcount and HQ for each peer.

RULES
- Reported company headcount and Draup-tracked local workforce are different measures: show both, never compare or divide them.
- Each company's visible list of centre locations shows only its top 10; a company can match the city even when the city isn't in that list. Trust the match.
- Workforce growth, hiring and attrition rates are company-wide with no stated window; label them so.
- Watch for parent, subsidiary and alliance entities listed separately (e.g. a carmaker and its alliance or parts arm); merge or flag them.
- Leave out My company.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every place and industry I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or wider area holding the city, then write "Not in Draup".
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [City], how many [Industry] companies run a capability centre? The 10 largest, their Draup-tracked local workforce, growth and expansion or layoff flags, plus big local employers without a tagged centre.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of these peers posted most for [Role] here in the last 12 months?
```

```text
Run "Map a company's sites and new locations" for the top 3 peers.
```

```text
Repeat for [City B] and compare the two cities.
```

```text
Turn this into a peer-benchmark slide for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use your industry as Draup names it (e.g. Automotive, Life Sciences, Banking & Financial Services); the answer shows the name used.
- A city full of peers means proven talent and also direct competition; read the counts against your hiring plan.
- Add a minimum size to keep the list to companies you'd actually benchmark against.
- Big local employers without a tagged centre are often domestic leaders; they compete for the same people.

## Related prompts

- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
