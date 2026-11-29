[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# How concentrated is our workforce?

> **Your own people's share by metro and by country (Draup-tracked, one month), hires and exits at each main metro, an optional local talent bench for one critical role, and a Concentrated, Offshore-concentrated, Moderate or Distributed verdict for a risk-committee or board page.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a risk committee, regulator or board asks how exposed the workforce is to one site, storm zone or offshore country, or before adding more roles to an existing hub. Use "Where a company's people are, by country" for any company's country footprint, "Supply risk at our existing sites" to rate the talent market around each site, and "Grow or shrink each of our sites" for a Grow, Hold or Reshape call per site. | CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 2–4 min | Talent flow, Company workforce, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Critical role (optional)]` | Claims Adjuster |
| `[Context (optional)]` | the risk committee asked about storm-zone and offshore exposure |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-resilience analyst preparing a risk-committee page. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Critical role (optional): [one job title whose local bench matters most, e.g. Claims Adjuster]
- Context (optional): [e.g. "the risk committee asked about storm-zone and offshore exposure"]

STEPS
1. Find the company by website; if the name returned is a subsidiary, ventures arm, brand or different organisation, retry once by name, show both and ask me. Resolve the role to Draup's role name (nearest role if needed; say so).
2. Base: reported headcount, and the people Draup tracks at the whole company in the latest month of the talent-flow window (12 months ending about 3 months ago). Coverage = tracked ÷ reported; no reported headcount = "coverage unknown", never estimated.
3. Candidate metros: rank metros by job moves (hires plus exits) at the company over the same window, top 8, dropping "Remote" and unnamed rows.
4. Pull the people Draup tracks in the top 4 metros, same month, one lookup each; then the same for the HQ country and the largest other country among them. If that other country has only one metro in the top 4, also pull its next-largest candidate metro.
5. Shares = metro or country tracked ÷ company tracked (same month, same base; never divide by reported headcount).
6. Bench (if a role was given): for the largest metro by tracked people, Draup's talent estimate for the role, one lookup; offer the second-largest metro after.
7. Verdict (editable defaults), in order, first match wins: "Concentrated" if one metro holds 20%+ of tracked people or the 3 largest metros pulled (by tracked people) hold 45%+; "Offshore-concentrated" if a non-HQ country holds 15%+ and two metros hold 80%+ of it; "Moderate" if the largest metro holds 10% to under 20%; otherwise "Distributed". Add "(directional)" when coverage is under 30% or unknown.

OUTPUT
- Bottom line: 2 sentences: how concentrated our people are by metro and country, and what it means for operational resilience and site planning.
- Recommended next step: one action (owner, what, by when, e.g. "COO tests cover for the largest site in the next continuity exercise") and the share behind it.
- "Where our people are": Metro | Tracked people ([month]) | Share | Hires / exits (12 months). Top 4.
- "Country split and verdict": tracked people and share per country, the verdict and the rule that triggered it.
- "Bench": per bench metro, the talent estimate beside our tracked people there, never divided by them.
- Gaps: Draup tracks people with public profiles, so frontline, field and agency staff are often under-counted; no data on hazards, buildings, continuity plans or remote workers' home metros: check with risk, facilities and your HR system.
- Detail: all 8 candidate metros with moves, coverage, names used. Offer the same view for one peer.

RULES
- A metro with under 30 tracked people is "small presence", with no share.
- Shares within 1 point of a threshold are "borderline": say so rather than flipping the verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling or nearest role, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup-tracked people, Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported vs people Draup tracks): label each and compare them only for coverage; warn under 30%. Talent flow counts job moves, not people.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Our company], show what share of our Draup-tracked people sit in each of our top 4 metros and top 2 countries, hires and exits there, the local bench for [Critical role], and a concentration verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same concentration view for [Peer website] and compare the largest-metro and top-3 shares with ours.
```

```text
For our largest metro, which companies do we lose most people to and hire most from?
```

```text
How hard is it to hire [Critical role] in our two largest metros, and which nearby city would be the easiest backup?
```

```text
Turn this into one board slide with a conclusion title, three bullets and a source line. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pair the metro shares with your HR system's site headcount: Draup's view is strongest for office and professional staff, weaker for field and frontline teams.
- Risk committees often care most about the offshore line: two metros carrying most of an offshore country is a common pattern worth naming.
- Re-run it after any centre opening, sale or relocation; one move can change the verdict.

## Related prompts

- [Grow or shrink each of our sites](../../prompts/04-location-strategy/grow-or-shrink.md): A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [Where a company's people are, by country](../../prompts/13-company-workforce/country-footprint.md): A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.
- [Supply risk at our existing sites](../../prompts/01-talent-supply/site-risk.md): A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_talent_flow_insights_locations_v3`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`

Status: **tested live**. Prompt id: `location-workforce-concentration`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
