[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Position our brand in a new city

> **For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are opening a site, entering a new city or starting to recruit somewhere your own local reviews are too thin to read. Use "Employer brand in one city" instead when you already have 300+ local reviews and want to see how your brand lands there. | Talent Acquisition Leader, Location Strategy & GCC, Recruiter & Sourcer | Everyone | 4–6 min | Employer brand, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com · agency: your client's website |
| `[City]` | Manchester |
| `[Target role]` | Data Engineer |
| `[Local rivals]` | Optional: two employer websites; blank = Draup picks the top local posters |
| `[Context]` | Optional: 150-person hub opening in Q3 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my employer-brand strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com; agency: the client employer — skip if you ran the start-here prompt]
- City: [e.g. Manchester]
- Target role: [e.g. Data Engineer]
- Local rivals (optional): [up to 2 websites; blank = top local posters]
- Context (optional): [e.g. "150-person hub opening in Q3"]

STEPS
1. Resolve the company (confirm it is the parent company I meant; if not, retry by name, show both, ask me), the role and the city to Draup's exact names; say which were used.
2. Pull our brand scores for the city; 300+ reviews there: stop and suggest "Employer brand in one city". Otherwise our base is our country view (index, reviews, pillars, themes), or company-level if the country has under 300 reviews.
3. No local rivals given: pull the top 15 employers posting the role in the city, merge an employer's sites, remove us, job boards and staffing or search firms (judge by name), and take the top 2 companies hiring for themselves; resolve each by website (names can be shared).
4. Pull each rival's brand scores for the city, one company per request; under 300 reviews or under 6 Solid themes there, use its country view instead and label it.
5. Label each theme Solid in our base and at least one rival view, first match wins (thin rival themes are unknown): Shared weakness = all under 6.0; Open position = we beat both rivals by 0.3+; Crowded = a rival beats us by 0.3+; else Tie. Missing themes are "Not in Draup".

OUTPUT
- Bottom line: 2 sentences: the open position we can claim, where local rivals are stronger, and what it means for launch messaging; say our scores are not local.
- Recommended next step: who drafts the local positioning, by when, and the score behind it.
- "Local field": Company and view | Index (0–10) | Reviews | Strongest pillar | Weakest pillar. Rows: us (city), our base, each rival.
- "Where we can stand out": Theme | Us | Rival A | Rival B | Label. Up to 6 rows, Open positions first.
- Gaps: what Draup lacks (how the city will see us, scores by role, local pay); check internally with local staff and partners.
- Detail: the cleaned posting-employer list (postings, flags, merges); each view's 18 themes (score, weight).

RULES
- Solid = weight 30+ and at least 0.5% of that view's total theme weight; all cut-offs are editable defaults.
- Under 300 reviews in any view: index and pillars only, marked directional; under 50, write "too few reviews" instead of an index.
- Scores never go into public copy.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Job postings cover about the last 12 months. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
We're starting to recruit [Target role] in [City], where [Our company] has few reviews. Compare our country-level Draup brand scores with the 2 local employers posting the role most, and find the open position we can claim.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a 120-word launch post for our careers page in [City] built on the open position. Check your Draup licence before publishing Draup data externally.
```

```text
Who else posts [Target role] jobs in [City]? Show the next 10 employers after cleaning.
```

```text
Run the same check for [second city] so we can compare where our story is easier to tell.
```

```text
What base pay does the market show for [Target role] in [City]?
```

## Tips for better results

- Recruitment agencies often dominate posting lists in cities with few direct employers; naming local rivals yourself can save a lookup.
- Local views for rivals often rest on under 300 reviews; their country view is usually the fairer comparison with yours.
- Treat the open position as a hypothesis to test in your first months of interviews, then rerun once you have local reviews.

## Related prompts

- [Employer brand in one city](../../prompts/10-employer-brand/city.md): How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.
- [Turn brand strengths into recruiting messages](../../prompts/10-employer-brand/messaging.md): Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
