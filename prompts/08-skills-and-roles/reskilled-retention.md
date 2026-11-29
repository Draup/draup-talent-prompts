[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Keep the people we reskill

> **A retention-pressure call for a cohort you are reskilling into a better-paid role: the pay step-up, how hard the role is to hire, which local employers post for it and whether they already recruit from you, with three levers to keep your graduates.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A reskilling cohort is about to finish, or you are budgeting a programme and finance asks what stops graduates leaving for higher pay. Use "Reskilling cost case for one role" for the cost per seat, "Talent flow for one function" for the full flow picture of a function, and "Will this offer compress our team?" to test the on-completion pay step against current staff. | L&D & Skills, HR Business Partner, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Pay & rewards, Hiring difficulty, Talent supply, Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Destination role]` | Site Reliability Engineer |
| `[Feeder role]` | Network Operations Engineer |
| `[Location]` | United Kingdom |
| `[Our company]` | northwindhealth.com |
| `[Planned pay after reskilling (optional)]` | GBP 52,000 |
| `[Cohort (optional)]` | 25 people finishing in June |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my reskilling-retention advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Destination role: [the role people are reskilled into, e.g. Site Reliability Engineer]
- Feeder role: [the role they come from, e.g. Network Operations Engineer]
- Location: [country or city, e.g. United Kingdom]
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Planned pay after reskilling (optional): [annual base, e.g. GBP 52,000]
- Cohort (optional): [e.g. 25 people finishing in June]

STEPS
1. Resolve both roles and the location; say which names were used. Find our company by website; if the match is a different organisation, a subsidiary or fuzzy, retry once by name, show both and ask me.
2. Pay: base pay for both roles in one comparison (median, 10th–90th percentile, confidence, salaries). Step-up = destination median ÷ feeder median − 1. If I gave planned pay, Gap = planned pay ÷ destination median − 1, and versus the destination's 10th percentile (new joiners start low).
3. Destination role: hiring difficulty in the location (with drivers), talent size and growth/yr (projected).
4. Likely hirers: the top 20 companies posting for the destination role in the location (last 12 months, job boards left out). Drop boards still listed, merge name variants, tag each in-house, IT services or consulting, or staffing; keep the top 8 non-staffing employers (IT services and consulting stay in); if fewer than 8 remain, say so.
5. Our outflow: take the job family from the destination role's record; pull our talent flow in that family and location, top 10 companies by exits, with hires and exits. Drop our parent, subsidiaries and same-brand units. Under 30 moves in total: companies only.
6. Overlap: companies in both step 4's top 8 and step 5's list. Under 30 moves in step 5: overlap is "unknown", not zero.
7. Retention pressure, first match wins (editable defaults):
   a. Not enough data: pay is missing or indicative (Low confidence or under 30 salaries) and difficulty is missing.
   b. High: planned pay below the destination's 10th percentile, or difficulty High or Very High (5+), or 2+ overlap companies.
   c. Medium: step-up 20%+ with no planned pay given, or difficulty Moderate, or 1 overlap company.
   d. Low: the rest.
   Missing measures are "unknown", never zero.

OUTPUT
- Bottom line: 2 sentences: the cohort's retention pressure and its biggest driver.
- Recommended next step: one action (who does what, by when) and the number behind it.
- "Pull on the cohort": Measure | Figure | What it means. Rows: step-up, gap to planned pay, difficulty, pool and growth/yr (projected), overlap.
- "Employers most likely to call": Company | Postings, last 12 months | Type | Hires from us? Up to 8 rows.
- Three retention levers, each tied to one number.
- Gaps: Draup can't see your cohort, training agreements or internal moves; check your graduates' exits.
- Detail: pay rows, flow table, dropped companies.

RULES
- Never name individuals.
- Tie-in or repayment clauses depend on local law: suggest legal review; never recommend one as standard.
- A one-way flow of hundreds of moves to one company is likely a transfer: flag it, exclude it from overlap.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Check both roles, the place and the company came back; a missing row means an unrecognised name or no data, not zero: retry once, else "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never use memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Keep to about 600 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
My cohort moves from [Feeder role] to [Destination role] in [Location]. Show the pay step-up, hiring difficulty, local employers posting for the role and whether they already hire from [Our company], then rate retention pressure.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Test planned pay of [new figure] against the destination role's 10th–90th percentile and rerun the pressure call.
```

```text
Run "Will this offer compress our team?" for the on-completion pay step against our current [Destination role] staff.
```

```text
Show which career stage we lose most in this job family to the overlap companies.
```

```text
Draft a one-page note to the programme sponsor with the three levers and the numbers behind them.
```

## Tips for better results

- Agreeing the on-completion pay step before the cohort starts often matters more than any tie-in clause.
- Banks and big tech often post heavily for cloud and reliability roles; if they top your list, an internal move into a stretch project can be a stronger retention lever than pay alone.
- Run it again three and six months after graduation with your own exits of programme graduates beside it.
- Base pay only: not bonus, equity or total compensation.

## Related prompts

- [Reskilling cost case for one role](../../prompts/08-skills-and-roles/reskill-cost-case.md): A first-year cost per filled seat for reskilling versus hiring into one role, built from your training cost and time to proficiency plus Draup's pay, hiring difficulty, talent pool and posting trend, ready to take to finance.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Will this offer compress our team?](../../prompts/03-pay-benchmarks/offer-compression.md): For one new-hire offer, which current employees in the same role and place would earn less than the newcomer despite equal or more experience, where each stands against Draup's experience-band median, and what each fix would cost.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `get_base_pay_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_size_compare_roles_v3`, `talent_demand_top_companies_v3`, `role_description_v3`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `skills-reskilled-retention`.

</details>

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
