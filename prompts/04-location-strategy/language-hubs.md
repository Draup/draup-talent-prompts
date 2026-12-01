[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Language-skill demand across hub cities

> **A ranking of 3–5 hub cities by job postings tagged with a language such as German or French, the employers asking for it most, and whether a trend can be read yet.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are choosing or defending a shared-services, contact-centre or GCC site where language coverage matters, or deciding where to recruit multilingual staff. Use "Who I'd compete with in a city" for all-role competition in one city, "Customer-hours coverage across hub cities" when time-zone fit with your customers comes first, and "Shortlist cities for a new hub" when language is one factor among pay, pool and difficulty. | Location Strategy & GCC, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Languages]` | German, French |
| `[Cities]` | Krakow, Lisbon, Bucharest, Dublin |
| `[Role]` | Optional: Customer Service Representative |
| `[Window]` | Optional: last 6 full months (default) |
| `[Context]` | Optional: we need 80 German-speaking finance-operations staff in 2027 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Languages: [1–2, e.g. German, French]
- Cities: [3–5, e.g. Krakow, Lisbon, Bucharest, Dublin]
- Role (optional): [e.g. Customer Service Representative; leave blank for all roles]
- Window (optional): [default: the last 6 full months]
- Context (optional): [e.g. "we need 80 German-speaking finance-operations staff in 2027"]

STEPS
1. Resolve the cities (and role, if given) to Draup's exact names and say which were used. Write languages in English, capitalised (German).
2. For each city and language, count job postings tagged with the language in the window, all employers, with the industry split (one lookup per city-language pair). First pass: up to 6 pairs (e.g. 3 cities × 2 languages, or 5 cities × 1); name what was left out and offer to continue.
3. For each language, take the top 2 cities and pull the 15 employers posting most for it there, job boards excluded. Sort each employer into in-house, IT services or consulting, contact-centre or business-process outsourcer, or staffing firm, and merge duplicate names.
4. Trend check: for each language's top city, count the same postings in the window of equal length just before it.
5. If I gave a role, apply it to every count and say how small the base becomes.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest visible demand for each language, its outsourcer and staffing share, and what it means for us.
- Recommended next step: one action (who, by when) and the number behind it.
- "Language demand by city": City | [Language 1] postings (window) | [Language 2] postings (window) | Leading industry (untagged excluded) | Trend. Sorted by the first language.
- "Who needs it": Employer | City | Language | Postings (window) | Type. Top 10.
- Gaps: Draup's talent-pool data has no language skill: this shows demand, not how many people speak the language. Check your bilingual hiring rates.
- Detail: industry splits, window dates, cities with no data, employer lists.

RULES
- Counts are a floor: only some postings are tagged with a language (as a requirement or a plus), and tagging has grown. A city's main local language is rarely tagged: show its count, never rank on it. Compare cities within the same window; never present the counts as the size of the multilingual workforce or as hires.
- Trend, first match wins (editable defaults): "Not measurable yet" if the earlier window has under 30 postings or under a third of the recent count; "Rising" if up 20%+, with the note "may partly reflect wider tagging"; "Falling" if down 20%+; else "Flat". Never compute a year-on-year growth figure outside this rule.
- A city with under 10 postings for a language in the window is "thin": list it, but don't rank thin cities against each other (editable default).
- Outsourcers, IT-services firms and staffing firms hire for clients: label them, and name the top in-house employer separately in the Bottom line.
- A zero needs a reason: the place name resolved and nothing was tagged ("no tagged postings"), or it didn't resolve ("Not in Draup").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings requiring German, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every city, language and role I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Pull enough rows (15) that the list survives the clean-up.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Cities] by job postings tagged with [Languages] in the last 6 months: count per city, leading industry, top employers by type (in-house, services, outsourcer, staffing) and a trend only where one can be read. Counts are a floor.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top city, run "Who I'd compete with in a city" to see all-role competition.
```

```text
Add [Third language] for the same cities and the same window.
```

```text
For [City], show the job titles most often posted with a [Language] requirement in the window.
```

```text
Show median base pay for [Role] across these cities; Draup has no language premium, so treat it as the floor. Base pay only: not bonus, equity or total compensation.
```

```text
Turn this into a one-page site-selection note. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Language tags are patchy, so lean on the ranking between cities more than on the absolute counts.
- Adding a role gives a sharper signal but a much smaller base; run the language alone first.
- Employers that need the same language in several of your cities are often the best benchmark for a new shared-services site.
- Pair the result with local university language output and your own bilingual hiring rates before committing to a site.

## Related prompts

- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Customer-hours coverage across hub cities](../../prompts/04-location-strategy/customer-hours.md): For 3–4 candidate service hubs, how many of your home market's business hours each city can cover in local daytime or evening, the shift it would need for full cover, plus language-tagged job postings and hiring difficulty for your service role, with a Full / Partial / Night-shift fit per city.
- [Demand grid for my roles and cities](../../prompts/06-hiring-demand/role-city-grid.md): One grid of up to 4 roles × 3 cities with 12-month postings, growth on last year, 6-month momentum and a Heating / Cooling / Turning / Flat status in every cell, plus each role's strongest city and each city's fastest-moving role.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
