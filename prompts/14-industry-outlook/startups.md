[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Startups competing for talent in a city

> **The young companies in an industry headquartered in your city, ranked by Draup's momentum score, with how much each is posting and the roles they hire for, so you know which startups will compete for your candidates and how to position against them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Hiring for scarce tech, product or go-to-market roles in a startup-heavy city, or (agencies) finding fast-moving clients. Use "Fastest-growing companies in an industry" for established growers anywhere, and "Who I'd compete with in a city" for all employers in a location. | Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC | Everyone | 2–4 min | Industry ecosystem, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Enterprise Software |
| `[City]` | Toronto |
| `[Role focus]` | Optional: Senior Software Engineer |
| `[Context]` | Optional: we are Contoso Retail opening a digital product hub in Toronto |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my local talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Enterprise Software]
- City: [e.g. Toronto]
- Role focus (optional): [e.g. Senior Software Engineer]
- Context (optional): [e.g. "we are Contoso Retail opening a digital product hub in Toronto"]

STEPS
1. Resolve [Industry] and [City] to Draup's exact names (a metro such as "Toronto Area, Canada") and say which were used. The startup list matches the headquarters location exactly. Use a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Pull Draup's top startups in [Industry] headquartered in [City], with momentum scores. If fewer than 5 come back, say so and try once with a closely related industry (e.g. Consumer Software for Enterprise Software).
3. Keep the top 15 by momentum score. Pull job postings for the latest 12 months for those 15 by name; keep rows matching the startup, merge variants of it and drop unrelated look-alikes.
4. Pull the top 15 job titles across the 8 startups with the most postings. Merge seniority and spelling variants and group the roles into tech and product, go-to-market, and operations.
5. If [Role focus] is given, say how many of those postings match it or its close variants.
6. Status (editable defaults): Active competitor = 30+ postings; Occasional = 5–29; Quiet = under 5.

OUTPUT
- Bottom line: 2 sentences: how many startups in this industry are actively competing for talent in [City], for which roles, and what that means for my hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Startups to watch": Startup | Momentum score | Postings (last 12 months) | Status. Up to 10, sorted by postings.
- "What they hire": Role group | Top roles (variants merged) | Postings (latest 12 months). 3 rows.
- "How to position against them": 3 pitch angles to test, each tied to a role group above (e.g. scale and stability for go-to-market roles, breadth of problems for engineers); no claims about their pay, equity or culture, which Draup doesn't show here.
- Gaps: Draup's startup list has no funding, headcount, pay or location in its rows, so the city match can't be checked; momentum is a relative score; headquarters is not where every startup hires, and remote roles may not be tagged to the city.
- Detail: all 15 startups with momentum and postings; look-alike rows you dropped.

RULES
- Momentum scores rank startups against each other only; never present them as funding, valuation or growth figures. If most startups share the same score, say the score doesn't separate them.
- Posting counts for very small companies are noisy: don't rank startups with fewer than 5 postings against each other.
- A startup headquartered elsewhere can still hire in [City]; offer to check the industry's top posters in the city instead.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, city, role and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "momentum score, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, flag defunct or implausible entries.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Startups in [Industry] headquartered in [City]: top 15 by Draup momentum score, postings last 12 months, roles they hire (variants merged), active vs quiet, and how to position against them for [Role focus].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which established companies post most for [Role focus] in [City]? Mark any startups from this list.
```

```text
Run this again for [Second industry] in [City] and merge the two lists.
```

```text
Write a 60-word pitch for [Role focus] candidates who are weighing a startup offer against ours. Check your Draup licence before publishing Draup data externally.
```

```text
Agencies: which three Active competitors have the broadest role mix and might need recruiting help?
```

## Tips for better results

- Startups often compete hardest for go-to-market and senior engineering roles; check those role groups first.
- A high momentum score with few postings can mean a startup is about to start hiring; it is worth a quarterly re-check.
- If your city returns few startups, try the metro name Draup uses or a neighbouring industry.

## Related prompts

- [Fastest-growing companies in an industry](../../prompts/14-industry-outlook/growers.md): The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach).
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Position our brand in a new city](../../prompts/10-employer-brand/new-city.md): For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
