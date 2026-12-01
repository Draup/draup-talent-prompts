[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare our brand across our sites

> **A ranking of your own locations by employer-brand score, showing which site lags the company, on which themes, and how much review evidence sits behind each one.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run several hubs or a capability-centre network and want to know where the brand is weakest before planning site-level fixes or local campaigns. Use "Employer brand in one city" instead when you care about one place and how you compare with local rivals there. Use "Where to focus brand campaigns" when you want to pick cities by where you lose people to local rivals. | CHRO & HR Leadership, HR Business Partner, Location Strategy & GCC | In-house HR & TA | 4–6 min | Employer brand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Sites]` | Optional: Seattle, Bengaluru, Kraków, Manila (blank = our largest sites in Draup) |
| `[Context]` | Optional: Manila attrition is our biggest worry |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner for employer brand. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Sites (optional): [up to 5 cities or countries, e.g. Seattle, Bengaluru, Kraków, Manila; blank = our largest Draup sites — skip if you ran the start-here prompt]
- Context (optional): [e.g. "Manila attrition is our biggest worry"]

STEPS
1. Resolve the company by website (check it is the company I meant; if not, retry by name, show both, ask me) and each site to Draup's exact place name (e.g. Manila → National Capital Region, Philippines); say which names were used.
2. If I gave no sites, pull our key locations across all business functions (ask for about 25 rows: each site repeats once per function), de-duplicate by metro and keep the 5 largest by Draup-tracked site workforce. Show each site's tracked workforce and tag (headquarters, capability centre).
3. Pull our company-wide brand scores: index, reviews, pillars, the 18 themes' scores and weights.
4. Pull the same scores for each site, one site per request (several places in one request blend into one score); record review counts and missing themes.
5. For each site, work out the index gap to company-wide and the 2 themes furthest below and 1 furthest above company level (Solid themes only, see rules).
6. Rank sites by index; flag any under 300 reviews as directional.

OUTPUT
- Bottom line: 2 sentences: which site lags most and on what, and what it means for retention and hiring.
- Recommended next step: one action for that site's leader or HRBP (what, by when) and the gap behind it.
- "Sites ranked": Site | Index (0–10) | Reviews | Gap to company | Biggest weak theme. Company-wide row first.
- "What drags each site down": Site | Themes below company (site vs company score) | Theme above company | Evidence (Solid or Directional). One row per site.
- Gaps: what Draup lacks (site scores by function or level, history, reasons) and what to check internally (site engagement survey, regretted attrition, exit interviews).
- Detail: site-by-theme scores and weights; tracked site workforce.

RULES
- Under 50 reviews: no index; write "too few reviews". Under 300: index and pillars only, marked directional (editable defaults).
- A theme gap counts only if it is 0.3 points or more and the theme is Solid at the site: weight 30+ and at least 0.5% of the site's total theme weight (editable defaults).
- Tracked site workforce often undercounts headquarters; never compute reviews per employee from it.
- Review volume does not follow site size; say so when a large site has few reviews.
- A site with over 20% of our reviews skews the company figure: also compare it with the other sites (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Site figures are Draup-tracked site workforce, not official headcount.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Our company]'s sites ([Sites], or our 5 largest in Draup) by employer-brand score: index, reviews, gap to company-wide, and the themes dragging each site down.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the weakest site, compare our scores there with two local employers we lose people to.
```

```text
Show talent moves in and out of [weakest site] over the last 12 months of talent-flow data.
```

```text
Draft a one-page brief for [site leader] on the two themes to fix first.
```

```text
Repeat this by country for our five biggest countries.
```

## Tips for better results

- Name your sites yourself if you know them; Draup's largest tracked sites can miss small or new offices.
- Large, established sites with few reviews are common; the score can still start a conversation, but pair it with your own survey.
- Run it twice a year and keep the output: Draup shows current scores only, not history.

## Related prompts

- [Employer brand in one city](../../prompts/10-employer-brand/city.md): How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.
- [Where to focus brand campaigns](../../prompts/10-employer-brand/campaign-cities.md): The two cities where a local employer-brand or retention campaign is most likely to pay back: where you lose the most people, which local employer takes the biggest share, and whether its employees rate it higher than yours on themes your people talk about.
- [Where we lose people, site by site](../../prompts/05-talent-competitors/site-by-site-losses.md): Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
