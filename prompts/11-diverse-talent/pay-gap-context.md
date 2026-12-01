[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Market context for our gender pay gap

> **For the 4–6 roles that make up most of your workforce in one place, Draup's median base pay beside women's share of each role's market, the point on the pay ladder where women's share drops most, whether the market mix tilts against women as pay rises, and where your own mix sits against market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing the narrative for a gender pay gap report or preparing for pay-transparency reporting and need to show how much of your gap reflects the market's occupational mix. Use "Women's share by career stage" to look at seniority within one role, and "Explain our gender figures to a manager" for a plain-language note on what the figures mean. | Total Rewards & Compensation, DEI & Early Careers, CHRO & HR Leadership | In-house HR & TA | 2–4 min | Pay & rewards, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | United Kingdom |
| `[Roles]` | Shop Assistant, Store Manager, Buyer, Category Manager, eCommerce Manager |
| `[Our women's share]` | Optional: Shop Assistant 64%, Store Manager 38%, Category Manager 55% |
| `[Context]` | Optional: Contoso Retail, UK gap report narrative |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward and inclusion analyst framing market context for our gender pay gap report. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one country or city, e.g. United Kingdom]
- Roles: [4–6 roles covering most of our workforce, e.g. Shop Assistant, Store Manager, Buyer, Category Manager, eCommerce Manager]
- Our women's share (optional): [your share of women in each role, e.g. "Shop Assistant 64%, Store Manager 38%, Category Manager 55%"]
- Context (optional): [e.g. "Contoso Retail, UK gap report narrative"]

STEPS
1. Resolve roles and place to Draup's exact names. In-house titles may not be Draup roles: use the nearest and say so.
2. One pay lookup for all Roles: median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled so.
3. Per role, one gender lookup in the Place: % women, % men, % unknown of Draup profiles.
4. Women's share of known = women ÷ (women + men). Show the unknown share beside it; if unknown is over 15% (editable default), mark "directional".
5. Order roles by Draup median, lowest first; placeholder-pay roles (see rules) stay out of steps 5–6 but keep their share row. Between neighbouring roles, the change in women's share of known (points); the largest drop is the "pinch point". If its two medians are under 10% apart (editable default), say the drop reflects occupation more than pay level.
6. Pattern, first match wins: under 3 usable roles = "too few roles"; women's share falls 10+ points from lowest- to highest-paid role (editable default) = "tilts against women as pay rises"; rises 10+ points = "tilts toward women"; otherwise "no clear tilt".
7. Our share given: ours − market share of known (points); 5+ above = "above market", 5+ below = "below market", else "in line".

OUTPUT
- Bottom line: 2 sentences: the market pattern, the pinch point and what it means for our narrative.
- Recommended next step: one action, owner and date, and the share behind it.
- "Role mix and pay" table: Role | Draup median (local) | Women, share of known (%) | Unknown (%) | Ours vs market. Lowest paid first; up to 6 rows.
- What it means: 3 bullets: whether the market mix may explain part of our gap, the pinch point, roles where we are below market.
- Gaps: Draup has no pay by gender, so no market gender pay gap or equal-pay view; gender shares come without profile counts, so thin roles cannot be flagged; your own gap needs payroll data, quartiles and job evaluation.
- Detail: 10th–90th, confidence, salaries, USD, % women / men / unknown per role.

RULES
- Never present the role mix as evidence that our gap is or is not fair; it is context only.
- Never estimate a market gender pay gap from these figures.
- One place per run; first pass 6 roles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the unit on every number (e.g. "% of Draup profiles, current"; "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup"; never silently drop an item.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last.
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never output individuals' names or profiles.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Place], show Draup's median base pay beside women's share of each role's market (of known gender), the pinch point where it drops most, whether the mix tilts against women, and how [Our women's share] compares.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Women's share by career stage" for the pinch-point role to see whether the drop happens with seniority inside it.
```

```text
Repeat this for [second country] so the group report uses the same method everywhere.
```

```text
Draft a 150-word market-context paragraph for our gap report, in neutral language. Check your Draup licence before publishing Draup data externally.
```

```text
Show which employers in [Place] have the highest women's share in the pinch-point role, as a recruiting lead.
```

## Tips for better results

- Order your roles from lowest to highest paid in your own structure: the pinch point is easiest to read when the ladder matches your workforce.
- Market mix can explain part of a gap but never an unequal pay outcome within a role; keep the two messages separate in the report.
- Bring your own promotion and hiring rates by gender to the pinch-point role: that is usually where action plans start.

## Related prompts

- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.
- [Explain our gender figures to a manager](../../prompts/11-diverse-talent/explain-figures.md): A plain-language note (about 200 words) a hiring manager can read in a minute: what Draup's gender figure for a role means, what the unknown share is, why it is a market benchmark rather than a quota or our headcount, and why a small team's outcome is a range.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Which of these roles pays more](../../prompts/03-pay-benchmarks/compare-roles.md): Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
