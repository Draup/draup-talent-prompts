[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Country risk screen

> **A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a country goes on a location shortlist, or when leadership asks "is it safe to grow there?". Use "Nearshore options for a high-cost home team" to compare countries on talent and pay, and "One-page city talent profile" for a single city. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | Everyone | 4–6 min | Location ecosystem, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Countries]` | Vietnam, Egypt, Colombia (2–3 if you add a benchmark) |
| `[Benchmark country]` | Optional: India |
| `[Focus]` | Optional: software engineering and customer service |
| `[News window]` | Optional: last 180 days (up to 365) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my country-risk analyst for location decisions. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–4 countries, 2–3 with a benchmark, e.g. Vietnam, Egypt, Colombia]
- Benchmark country (optional): [a country you already operate in, e.g. India]
- Focus (optional): [work you'd place there, e.g. software engineering and customer service]
- News window (optional): [default last 180 days, because centre openings are sparse; up to 365]

STEPS
1. Resolve each country to Draup's exact name.
2. For each country (benchmark included, at most 4), pull the full country profile: rule of law, political stability, government effectiveness, regulatory quality, control of corruption, labour freedom, civil liberties, fragile-state index, inflation, corporate tax, unemployment, GDP per capita and innovation index, each with period and trend.
3. From the same profiles, note cost of living, crime, labour force, median age and female workforce share.
4. News for the window, one search per country for both types (up to 20 stories): (a) centre setups and expansions: keep offices and technology, delivery, capability, shared-services and contact centres; drop factories, warehouses, showrooms, retail, hotels, real estate and charity; (b) layoffs. Count what's kept per country with up to 2 examples; if a type returns under 3 stories, call its count a floor.
5. Rate each factor and each country (rules below).

OUTPUT
- Bottom line: 2 sentences: which country carries least risk for the Focus work, and the one risk that could change the decision.
- Recommended next step: one concrete action (e.g. who runs legal or security due diligence on which country, by when) and the factor behind it.
- "Risk table": Factor | one column per country. Each cell: value + R/A/G. Rows: rule of law, political stability, government effectiveness, control of corruption, labour freedom, civil liberties, fragile-state index, inflation, overall.
- "Momentum": Country | Centre openings kept | Layoff stories | Two examples (company, city, date).
- Gaps: what Draup doesn't cover (sanctions, data-residency and labour law, visas, security incidents, currency controls) and what to check internally.
- Detail: regulatory quality, corporate tax, unemployment, GDP per capita, cost of living and the trend direction of every governance score.

RULES
- Governance scores (about −2.5 to +2.5, higher is better): Green +0.5 or above, Amber −0.5 to +0.5, Red below −0.5 (editable defaults).
- Labour freedom (0–100): Green 60+, Amber 40–59, Red under 40. Civil liberties (1 strong to 7 weak): Green 1–2, Amber 3–4, Red 5–7. Fragile-state index (0–120, lower is better): Green under 60, Amber 60–89, Red 90+. Inflation: Green under 4%, Amber 4–8%, Red over 8% (all editable defaults).
- Overall, checked in order, first match wins: Red with 3+ Reds; Amber with 1–2 Reds or 4+ Ambers; else Green (editable default). A missing factor is "Not in Draup", left out and never Green; with 3+ missing, Overall is "Incomplete".
- Mark a score "worsening" if it fell in 3 of the last 4 periods.
- Never name people quoted in news.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every country I asked about came back in each answer (write countries in full, e.g. "United States of America"). A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Label every location figure city or country. Governance, inflation and tax are country figures. Location and population figures describe the place, not the talent pool.
- News: state the window (180 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Red/amber/green country risk for [Countries] against [Benchmark country]: rule of law, stability, corruption, labour freedom, civil liberties, fragility, inflation; plus centre openings and layoffs in [News window]; overall rating per country.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Country] and re-rate.
```

```text
For the lowest-risk country, run "Nearshore options for a high-cost home team" for [Role].
```

```text
Show every centre opening in [Country] over the last 12 months with jobs announced.
```

```text
Write a half-page risk note for our location committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Add a benchmark country you already operate in; risk scores are easier to judge next to a place you know.
- The red/amber/green cut-offs are defaults; set them to your company's risk appetite before sharing.
- Momentum shows where other companies are investing; many "openings" are factories or logistics hubs, which the prompt filters out.
- Some countries lack a figure or two (for example inflation or unemployment); the table says "Not in Draup" rather than guessing.

## Related prompts

- [Nearshore options for a high-cost home team](../../prompts/04-location-strategy/nearshore.md): For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.
- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
