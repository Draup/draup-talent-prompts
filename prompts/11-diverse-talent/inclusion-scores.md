[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Inclusion scores against peers

> **Your company's employee-review scores on inclusion-related themes (inclusivity and values, well-being and leave, flexibility, career advancement, recognition, leadership) next to up to two peers, with review counts and thin scores flagged, to answer "who does inclusion better than us?".**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are preparing a DEI review, refreshing your EVP or choosing inclusion messages for recruiting and want a peer comparison on inclusion themes only. Use "Employer brand vs three rivals" (Employer brand) instead for the full employer-brand comparison across every pillar. | DEI & Early Careers, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Peers]` | northwindservices.com, contososervices.com |
| `[Place]` | Optional: United Kingdom |
| `[Context]` | Optional: we launched a new parental-leave policy in March |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI and employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. northwindservices.com, contososervices.com]
- Place (optional): [a country or metro area, e.g. United Kingdom; default: company-wide]
- Context (optional): [e.g. "we launched a new parental-leave policy in March"]

STEPS
1. Find each company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 companies including mine (each pull is large). Resolve the place, if given, to Draup's exact name.
2. For each company, one pull each and with the place if given, take the employer-brand score (0–10), the review count and six sub-pillar scores with their weights: Inclusivity & Values, Well-being & Leave, Work Design & Flexibility, Career Advancement, Recognition & Respect, Leadership & Management. Ignore the review samples entirely.
3. Per company, total weight = the sum of all its sub-pillar weights. A sub-pillar is "thin" if its weight is under 2% of that company's total (editable default) or missing.
4. Per sub-pillar, each peer's gap to my company in points; within 0.3 is a tie.
5. Inclusion average: the simple mean of the six sub-pillars, per company, over sub-pillars that are present and not thin for every company. If fewer than 4 qualify, don't compute it and say why.

OUTPUT
- Bottom line: 2 sentences: where we lead and trail our peers on inclusion themes, and what that means for our EVP and recruiting messages.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Inclusion scorecard": Theme | Us | Peer 1 | Peer 2 | Leader (or "tie"). Rows: the six sub-pillars, the inclusion average, the overall index, reviews (count). Mark thin scores.
- "Reading it": 3 bullets: our clearest lead, our biggest gap, and which scores are thin or tied (a thin Inclusivity & Values first: the average excludes it), each with its number and one implication.
- Gaps: scores come from public employee reviews, with no split by gender or other group and no policy detail. Check your engagement survey by demographic group and your policy benchmarks (leave, flexibility, pay equity).
- Detail: each sub-pillar's weight and thin flag per company; the five pillar scores.

RULES
- Under about 300 reviews, or with missing sub-pillars, call a company's scores directional (editable default).
- Never quote, paraphrase or summarise individual reviews, their job titles or places; use scores and weights only.
- Keep every company on the same level (all company-wide or all in the same place); never compare a place-level score with a company-wide one.
- Scores describe what reviewers say about the company as a whole: never claim how women or any group rate it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the unit and basis on every number (e.g. "0–10, employee reviews to date"; "reviews, count"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Scores within 0.3 points are a tie: say "no meaningful difference" rather than ranking.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Our company] with [Peers] on Draup's employee-review scores for inclusion themes (inclusivity, well-being and leave, flexibility, career advancement, recognition, leadership), with review counts, ties and thin scores flagged.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same scorecard for our two biggest sites (one place at a time) to see whether inclusion scores differ by location.
```

```text
Turn our strongest inclusion theme into three recruiting messages, each tied to its score. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Benchmark gender mix against rivals" for the same peers to see whether the higher-scoring company also has a more balanced team.
```

```text
Draft three questions for our DEI council based on our biggest gap.
```

## Tips for better results

- Inclusivity & Values is often a small share of what reviewers write about; check its weight before leading with it.
- Well-being & Leave and Work Design & Flexibility often say more about inclusion in practice than the inclusivity score itself.
- Compare like for like: a country-level view of a global peer can differ a lot from its company-wide score.

## Related prompts

- [Benchmark gender mix against rivals](../../prompts/11-diverse-talent/rival-benchmark.md): Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.
- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
