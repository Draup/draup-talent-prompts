[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Who I'd compete with in a city

> **The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before hiring at scale in a city where you operate or are about to open. Use "Industry peers with centres in a city" to list which companies in your industry already run a capability centre there, "Map a company's sites and new locations" to track named competitors across cities, and "Where local centre staff move to" to see where people at local centres go when they leave. | Location Strategy & GCC, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Hiring demand, Company workforce, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Hyderabad |
| `[Roles]` | Data Scientist, Data Engineer |
| `[Industry]` | Optional: life sciences |
| `[My company]` | Optional: Northwind Health |
| `[Context]` | Optional: we're opening a 150-person analytics centre next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst for one city. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Hyderabad]
- Roles: [up to 3, e.g. Data Scientist, Data Engineer]
- Industry (optional): [to focus the big-employer list, e.g. life sciences]
- My company (optional): [to leave out of results, e.g. Northwind Health]
- Context (optional): [e.g. "we're opening a 150-person analytics centre next year"]

STEPS
1. Resolve the city, roles and industry to Draup's exact names.
2. Big employers: pull the 50 largest employers in the city by Draup-tracked workforce (filtered to Industry if given). Remove universities, government bodies, self-employed placeholders and defunct or merged names; merge parent/subsidiary pairs; keep the top 15.
3. Hirers: for each role, pull the 15 companies with the most job postings in the city in the last 12 months, job boards excluded. Remove remaining boards and aggregators, flag staffing firms (by name, even untagged), merge duplicate names, and mark IT-services and consulting firms.
4. Overlap: companies in both lists are "direct rivals". For the top 3 direct rivals by postings, pull up to 40 of their sites for the function closest to my roles (IT, ER&D, Finance & Accounting, Customer Support & Service and so on): this city's site workforce, postings (12 months), capability-centre tag, and hiring intensity (postings per site employee) against the company's own normal range. If this city isn't listed, write "no site tracked here". All sites at 0 postings: say so; skip intensity.
5. Leave My company out everywhere.

OUTPUT
- Bottom line: 2 sentences: who you'll really compete with here and how crowded it is for your roles.
- Recommended next step: one concrete action (e.g. which rival's alumni to target first) and the data point behind it.
- "Direct rivals": Company | Tracked workforce in city | Postings for my roles (12 mo) | Site tag | Hiring intensity (above / within / below its normal range). Up to 8.
- "Hiring most for my roles": Company | Postings (12 mo) | Type (in-house, IT services/consulting, staffing). Top 10 across roles.
- Gaps: what Draup doesn't show here (pay offered in postings, time-to-fill, applicant volumes).
- Detail: 15 biggest employers, postings per role, removals.

RULES
- Direct rival = in both lists (editable default); if fewer than 3, say so and treat the top 3 non-staffing hirers as the main competition. A big local employer that isn't posting for my roles is "latent competition": list up to 3.
- Hiring intensity above the company's own normal range means that site is growing faster than its usual pace: call it "hiring hard".
- Employer counts cover every function, not your roles; never divide postings by them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [City], who will I compete with for [Roles]? Biggest local employers in [Industry], top posting companies in the last 12 months, the overlap as direct rivals, and whether their local sites are hiring hard.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the skills the top 3 direct rivals ask for most in their [Role] postings.
```

```text
Run "Map a company's sites and new locations" for the top 3 direct rivals.
```

```text
Compare employer-brand scores for the top 3 direct rivals.
```

```text
Turn this into a one-page competitor map for the hiring managers.
```

## Tips for better results

- Add your industry: the all-industry list is often led by IT-services firms, universities and public bodies.
- Staffing and RPO firms: run it for the roles you place to see which employers hire them most in a city.
- IT-services firms post a lot on behalf of clients; the answer separates them so you can see who hires for themselves.
- Latent competition matters: a large local employer that isn't posting today can start a hiring wave quickly.

## Related prompts

- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
