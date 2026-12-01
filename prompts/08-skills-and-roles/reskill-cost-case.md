[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Reskilling cost case for one role

> **A first-year cost per filled seat for reskilling versus hiring into one role, built from your training cost and time to proficiency plus Draup's pay, hiring difficulty, talent pool and posting trend, ready to take to finance.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Finance asks whether reskilling people into a role is cheaper than hiring for it, and you have a training cost and a time-to-proficiency estimate. Use "Build, buy or borrow a capability" for the sourcing mix with vendors and adjacent roles, and "Reskilling path between two roles" for the skills bridge behind the training cost. | L&D & Skills, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards, Hiring difficulty, Talent supply, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target role]` | Data Analyst |
| `[Feeder role]` | Optional: Accounts Payable Specialist |
| `[Location]` | Poland |
| `[Seats to fill]` | 12 in the next 12 months |
| `[Training cost per person]` | PLN 18,000 |
| `[Months to proficiency]` | 6 |
| `[Cost per external hire]` | Optional: 20% of first-year base |
| `[Context]` | Optional: "Contoso Retail's finance centre" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-finance analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [e.g. Data Analyst]
- Feeder role (optional): [your people's current role, e.g. Accounts Payable Specialist]
- Location: [one country or city, e.g. Poland]
- Seats to fill: [e.g. 12 in 12 months]
- Training cost per person: [local currency, e.g. PLN 18,000]
- Months to proficiency: [e.g. 6]
- Cost per external hire (optional): [e.g. 20% of first-year base]
- Context (optional): [e.g. "Contoso Retail's finance centre"]

STEPS
1. Resolve the roles and location; say which names were used.
2. Pull base pay for both roles in one lookup: median, 10th–90th percentile, confidence, salaries.
3. Pull the target's hiring difficulty (with drivers) and talent size in the location.
4. Pull the target's total postings, last 12 full months and the 12 before (total across all industries, job boards left out); growth in %.
5. First-year cost per filled seat, local currency (editable model; show each line):
   - Build = training cost + lost output (months to proficiency ÷ 12 × feeder median × 50%) + pay step-up (target median minus feeder median, if positive; 0 without a feeder).
   - Buy = cost per external hire + ramp-up (3 months ÷ 12 × target median × 50%) + market premium (difficulty 5+: half the gap between the target's median and 90th percentile; else 0).
   Never invent a cost: write "not given".
6. Verdict, first match wins (editable defaults):
   a. Incomplete: a line is "not given", or a pay figure rests on under 30 salaries or Low confidence (show what you can).
   b. Build: Build at least 15% cheaper than Buy.
   c. Buy: Buy at least 15% cheaper than Build.
   d. Cost-neutral: decide on speed and risk.
7. Pressure flag: seats over 2% of the pool, difficulty 7+, or postings up 10%+. Over 5% of the pool, say hiring alone is unrealistic (editable).

OUTPUT
- Bottom line: 2 sentences: the cheaper route per seat, by how much, and the main risk.
- Recommended next step: one action (who, what, by when) and the figure behind it.
- "Cost per filled seat": Line | Build | Buy: each line, the total per seat and for all seats.
- "Market check": Measure | Value | Meaning: target and feeder median pay, difficulty (band, top driver), talent size, growth/yr (projected), postings growth.
- Gaps: Draup has no training prices or time-to-fill; the 50% factors are assumptions; check finance's loaded-cost rates.
- Detail: formulas with inputs; both posting windows.

RULES
- Base pay only: not bonus, equity or total compensation. The model is an estimate, not a budget.
- Show the Build total at half and double my months to proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, PLN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Show how many salaries each figure rests on; under 30 is "indicative only".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Seats to fill] [Target role] seats in [Location], compare first-year cost per seat of reskilling [Feeder role] (training [Training cost per person], [Months to proficiency] months) with hiring, using Draup's pay, hiring difficulty, pool size and posting trend.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the model with months to proficiency at [new figure] and a training cost of [new figure].
```

```text
Run "Reskilling path between two roles" from [Feeder role] to [Target role] in [Location] to check the training scope behind the cost.
```

```text
Compare the Buy cost in [Second location] to see whether hiring elsewhere changes the verdict.
```

```text
Draft a one-page memo for finance from this cost case. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Ask finance for its loaded-cost factor before the meeting; replacing the model's 50% assumptions with their numbers makes the case theirs.
- Months to proficiency is usually the swing input: get an estimate from a manager who has trained people into the role before.
- A Build verdict with a pressure flag is often the strongest case: it is cheaper and hiring is getting harder.
- Base pay only: not bonus, equity or total compensation.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Which of our roles reskill best](../../prompts/08-skills-and-roles/best-feeder-roles.md): A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.
- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
