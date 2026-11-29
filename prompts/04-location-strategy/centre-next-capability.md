[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Can our centre take on higher-value work?

> **For up to 4 higher-value roles you want to add to an existing centre: how much of the local pool your hires would take, hiring difficulty, the pay step-up over the role you hire most today, whether industry peers already hire that work in the city, and an Add here / Add with a pay plan / Stretch / Elsewhere call with a two-year sequence.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a centre that runs operations, testing or support is asked to take on analytics, AI, cyber or actuarial work and you need to know whether the city can supply it. Use "Can this city staff our new centre?" for a new centre's full role mix and ramp, "Is our current site getting harder?" to check the site's health for the roles it already hires, and "What peers run from their centres" to see the full scope of named peers. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Pune |
| `[Current anchor role]` | Software Test Engineer |
| `[New capabilities]` | Data Scientist 25, Machine Learning Engineer 15, Cyber Security Analyst 20, Actuarial Analyst 10 |
| `[Industry (optional)]` | Insurance |
| `[Context (optional)]` | we run claims operations and testing; the business wants fraud analytics next |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my centre-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [where our centre already runs, e.g. Pune]
- Current anchor role: [the role hired most today, e.g. Software Test Engineer]
- New capabilities: [up to 4 roles with planned hires over 2 years, e.g. Data Scientist 25, Machine Learning Engineer 15, Cyber Security Analyst 20, Actuarial Analyst 10]
- Industry (optional): [for peer proof, e.g. Insurance — skip if you ran the start-here prompt]
- Context (optional): [e.g. "the business wants fraud analytics next"]

STEPS
1. Resolve the city, roles and industry; nearest role for titles Draup doesn't name, said.
2. One pull each for the new roles: talent pool (95% range, growth/yr) and hiring difficulty with drivers.
3. One pull for anchor and new roles: median base pay, 10th–90th percentiles, confidence, salary count. Step-up = new median ÷ anchor median − 1.
4. Competition: average monthly city postings (last 12 months), one role per lookup, for the 2 largest roles.
5. Peer proof (if Industry given): companies whose main industry is Industry posting the new roles in the city, last 12 months, one pull, 15 rows; drop job boards, staffing, IT-services and software firms, and implausible names; count peers with 3+ postings.
6. Call each role (rules below); sequence into Year 1 and Year 2.

OUTPUT
- Bottom line: 2 sentences: which capabilities to add here and which need another route (second city, partner, onshore).
- Recommended next step: one action (who, by when) and the number behind it.
- "Capability check": Role | Hires as % of pool | Difficulty (0–10, band) | Pay step-up vs anchor | Call. Most planned hires first.
- "Sequence": Year | Roles and hires | Why. Up to 2 rows.
- Peer proof: top 3 industry peers posting any new role here (postings, last 12 months) and how many have 3+ postings; offer a per-role split.
- Gaps: our reskilling bench, manager readiness, data-access rules: check internally.
- Detail: pool ranges and growth, local pay ranges, salary counts, drivers, postings.

RULES
- Call, first match wins (editable defaults): Not in Draup (no row or a pool under 50); Elsewhere (hires over 5% of the pool); Stretch (hires 2–5% of the pool, or Very High difficulty); Add here (hires under 2% of the pool and difficulty below High); else Add with a pay plan (the pool is fine but difficulty is High).
- Missing difficulty is "unknown": such a role can never be Add here.
- Show the pay step-up whatever its sign; a negative one often means a junior-weighted local pool: say so, never call it a saving. Placeholder pay (LOW confidence, under 30 salaries, or a 10th percentile equal to the median) is "indicative" and drives no call; a placeholder anchor makes every step-up "indicative".
- Peer proof is context: under 3 peers with 3+ postings is "not yet proven locally", never alone a reason to drop a role.
- Year 1: Add here roles plus any Stretch role the business ranks first; Year 2: the rest, except Elsewhere roles, which get a route, not a year.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, nearest role or wider area, then write "Not in Draup".
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then offer to continue.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers; one location at a time.
- Job postings cover about the last 12 months; merge duplicate company names before ranking.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Our [City] centre wants to add [up to 4 roles with hires]: share of local pool, hiring difficulty, pay step-up over [anchor role], industry peers already hiring it here, and a call and two-year sequence per role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the roles called Elsewhere, run "Find easier cities for a hard role" in the same country.
```

```text
Which of our current roles are the closest feeders for [new role]? Use "Map our shift to future roles".
```

```text
Draft a one-page note to the business sponsor on which capabilities we can add here in Year 1 and what each needs.
```

```text
Price the Year 1 roles against the anchor role's pay band and show the budget gap per hire.
```

## Tips for better results

- Higher-value roles often have much smaller local pools than operations roles; a modest hiring plan can still take a large share.
- A pay step-up below zero usually means the local pool is junior-heavy; check the experience mix before setting offers.
- Industry peers already hiring the work locally is a useful argument with sponsors, but a capability can still be the first of its kind in a city.
- Pair this with an internal check of who on your current team could be reskilled; that bench is often the cheapest supply.

## Related prompts

- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [Find easier cities for a hard role](../../prompts/02-hiring-difficulty/easier-places.md): The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `get_talent_demand_across_locations`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `location-centre-next-capability`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
