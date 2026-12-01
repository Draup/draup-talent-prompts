[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Our employer-brand scorecard

> **A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need a baseline before an employer-brand refresh, a CHRO or board update, or a recruitment campaign. Use "Employer brand vs three rivals" instead when the question is how you compare with the companies you compete with for talent. | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner | Everyone | 1–2 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Country or city]` | Optional: Germany |
| `[Audience]` | Optional: our CHRO's quarterly people review |
| `[Context]` | Optional: we relaunched our careers site in March |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Country or city (optional): [one place to view separately, e.g. Germany or Greater London]
- Audience (optional): [who reads it, e.g. our CHRO's quarterly people review]
- Context (optional): [anything else, e.g. "we relaunched our careers site in March"]

STEPS
1. Resolve Our company by website and check the name returned is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me). Resolve the place to Draup's exact name. Say which names were used.
2. Pull the company's brand scores: 0–10 index, review count, the five pillars (Basic, Safety, Social, Self-Esteem, Self-Actualization) and the 18 themes' scores and weights.
3. If I gave a place, pull the same scores for that place only, and work out its share of the company's reviews.
4. Mark every theme Solid (weight 30+ and at least 0.5% of the view's total theme weight) or Thin (below either, or missing). Using Solid themes only, pick the 3 highest and 3 lowest scores, and the 3 themes with the most weight (what employees talk about most).
5. Put each Solid theme in a box by comparing its score with the company index (0.3+ above or below; closer is In line) and its weight with the median Solid weight: Lead with (above, high weight), Hidden strength (above, low weight), Fix first (below, high weight), Watch (below, low weight).

OUTPUT
- Bottom line: 2 sentences: the index and review base, the biggest strength and the weak spot that matters most, and what that means for hiring.
- Recommended next step: one concrete action (who does what, by when) tied to the top "Fix first" or "Lead with" theme, and the score that justifies it.
- "Scorecard": Pillar | Score (0–10) | Strongest theme | Weakest theme | Thin themes. 5 rows, sorted by score.
- "Where to act": Box | Themes (score, weight). 4 rows; In line under Detail.
- Place view (if asked): index, reviews, share of company reviews (over 20%: say the company figure leans on it), and up to 3 themes 0.3+ points away from company level.
- Gaps: what Draup lacks (review dates, so the scores are all-time and can rest on reviews many years old; history; scores by job family or level; reasons) and what to check internally (engagement survey, exit interviews, offer-decline reasons).
- Detail: all 18 themes: Theme | Pillar | Score | Weight | Solid or Thin.

RULES
- Gaps under 0.3 points are ties; the two Solid cut-offs are editable defaults.
- A theme's weight shows what employees talk about most, not what matters most to the business. Never rank Thin themes.
- If the place has under 300 reviews, show its index and pillars only, mark it directional and skip its theme rankings; under 50 reviews, write "too few local reviews" instead of an index (editable defaults).
- Index 0 or no reviews: write "Not in Draup" and stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build an employer-brand scorecard for [Our company] from Draup: index and review count, five pillars, three strongest and three weakest themes, what employees talk about most, and a [Country or city] view if given.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now compare these scores with our three biggest talent competitors.
```

```text
Compare our brand across our main sites and show which one lags.
```

```text
Turn the 'Lead with' themes into three recruitment messages for our careers page. Check your Draup licence before publishing Draup data externally.
```

```text
Which of our 'Fix first' themes is also where our biggest talent competitor scores higher?
```

```text
Write a 120-word summary of this scorecard for [Audience].
```

## Tips for better results

- If most of your people work in one country, add it as the place: the company figure blends reviews from every country you operate in, and the biggest one often dominates.
- A parent's scores can include reviews from its subsidiaries and acquired brands; if you recruit under a separate brand, check whether Draup lists it as its own company.
- The 'Fix first' box often makes the best brief for an EVP workshop: low scores on the themes employees raise most.
- Draup shows current scores without history; "Quarterly brand tracker snapshot" gives you a dated table to compare next time.

## Related prompts

- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Employer brand in one city](../../prompts/10-employer-brand/city.md): How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.
- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
