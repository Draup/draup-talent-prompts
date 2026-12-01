[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Benefits rivals advertise for a role

> **The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're refreshing a job ad, benefits page or recruiter script for a role where rivals compete on perks, or checking what a rival leads with. Use "Turn brand strengths into recruiting messages" when you want the full message and copy, "Is our posted pay range competitive?" for the pay side of job postings, "Who pays most for this role" for employer base pay, and "Benefits norms across countries for a role" to compare 2–4 countries instead of named rivals. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | Chicago |
| `[Competitors]` | Woodgrove Bank, Capital One |
| `[Our benefits]` | Optional: health, 401(k) match, hybrid, tuition support |
| `[Our company (optional; adds the brand step)]` | contosoretail.com · agency: your client's website |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my rewards and brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Place: [city or country, e.g. Chicago]
- Competitors: [up to 3, e.g. Woodgrove Bank, Capital One]
- Our benefits (optional): [e.g. health, 401(k) match, hybrid, tuition support]
- Our company (optional; adds the brand step): [website, e.g. contosoretail.com; agency: the client's]

STEPS
1. Resolve role, place and companies (website if ambiguous); if a company match is another organisation, a subsidiary or a loose name match, retry by name, show both, ask me.
2. Market: top 10 benefits in the role's postings in Place (postings mentioning each).
3. Each competitor: benefits in its postings for the role (all locations by default). Empty list: check its posting count; postings but no benefits = "names no benefits in its postings", not "offers none". Band each benefit against that competitor's most-named one (editable defaults): 80%+ standard, 20–79% frequent, under 20% targeted.
4. Clean: names only; merge near-duplicates; flag benefits that don't fit the country or role.
5. Table stakes: market top 5 benefits every competitor has as standard or frequent. Mark each line-up benefit against Our benefits: Have, Don't have or Unclear (not listed; add "confirm" to its call).
6. Brand step (with Our company only; not in Draup: skip, say so): scores for us and the first 2 competitors: review count, five themes (score, weight): Core Benefits (health, retirement), Well-being & Leave, Work Design & Flexibility (flexible work), Learning & Skill Development (training, tuition), Compensation (bonuses). Thin theme = missing or under 0.5% of that company's total weight.
7. Call each benefit, first match wins:
   - Gap: table stakes or a competitor's standard benefit that we Don't have.
   - Don't lead: (brand step) we trail any competitor by 0.3+ on its theme, or ours is thin.
   - Match: table stakes or any competitor's standard benefit.
   - Lead with: (brand step) we beat every competitor by 0.3+, neither side thin. No brand step: "Lead candidate" if we have it outside the market top 5.
   - Optional: the rest.

OUTPUT
- Bottom line: 2 sentences: what the market leads with, and our lead (or none) or first gap.
- Recommended next step: one action, owner, date, and the evidence behind it.
- "Benefit line-up" table: Benefit | Market rank | one column per competitor (rank, band) | Call. Up to 10 rows: gaps, market top benefits, then differentiators (rivals' standard or frequent ones outside the top 10).
- "How employees rate it" (brand step): Theme | Us | Competitor A | Competitor B; review counts in the header.
- Gaps: counts are postings mentioning a benefit, not employers offering it; no values, eligibility or uptake; brand scores are company-wide. Base pay only: not bonus, equity or total compensation.
- Detail: market benefits 11–20, competitors' cleaned lists, flagged items.

RULES
- No percentages of postings; compare competitors by rank and band.
- Most-named benefit in under 20 of a competitor's postings (editable default): its list is directional.
- Compensation ratings are not pay levels.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Postings: last 12 months unless I give dates; leave out job boards and aggregators. Benefit lists are raw text: merge variants and drop junk before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words (550 with brand step) including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 10 benefits in [Role] postings in [Place], [Competitors]' benefits banded standard, frequent or targeted, and a gap, match or lead call per benefit against [Our benefits]; add [Our company] to check employee brand scores. Ranks, not percentages.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft our job-ad benefits section for [Role] from this line-up, under 70 words. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat the competitor pull for [Metro] only to see whether offers change locally.
```

```text
Repeat the comparison for [Second role] and tell me which benefits are common to both.
```

```text
Which of these competitors mention a sign-on or retention bonus for this role, and how often?
```

```text
Run "Is our posted pay range competitive?" so the job ad gets the pay side right too.
```

## Tips for better results

- Name the competitors you actually lose candidates to; their differentiators are usually more useful than the market list alone.
- Look hardest at targeted benefits: a perk a rival adds to only some of its ads often shows where it struggles to hire.
- A benefit everyone advertises still belongs in your ad; candidates often notice when it is missing.
- Benefit counts show what employers choose to advertise, not everything they offer, and patterns differ between frontline and corporate roles, so run one role at a time.

## Related prompts

- [Is our posted pay range competitive?](../../prompts/03-pay-benchmarks/posted-range-check.md): How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.
- [Who pays most for this role](../../prompts/03-pay-benchmarks/by-employer.md): Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.
- [Turn brand strengths into recruiting messages](../../prompts/10-employer-brand/messaging.md): Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
