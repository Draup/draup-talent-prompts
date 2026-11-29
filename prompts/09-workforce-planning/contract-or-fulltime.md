[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Contract or full-time for this role?

> **A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a hiring manager asks for contractors (or permanent staff) and you want to test that against the market before approving. Use "Build, buy or borrow a capability" instead when you're still deciding whether to develop, hire or outsource the capability as a whole. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Hiring demand, Vendors & contingent, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Quality Assurance Engineer |
| `[Location]` | London |
| `[Headcount]` | 12 |
| `[Duration of need]` | 9 months, then 4 ongoing |
| `[Our company website]` | northwindhealth.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my contingent-workforce advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Quality Assurance Engineer]
- Location: [city or country, e.g. London]
- Headcount: [e.g. 12]
- Duration of need: [e.g. "9 months, then 4 ongoing"]
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]

STEPS
1. Resolve the role and location to Draup's exact names and find our company by website; check the name returned is our company (a different organisation, subsidiary or fuzzy match: retry once by name, show both and ask me; not in Draup: say so and skip step 4). Map the role to Draup's nearest workload (e.g. Software Testing for QA, Application Development & Maintenance for developers); say which.
2. Pull the work-type mix of job postings for the role in the location over about the last 12 months: Full-Time, Contract, Temporary, Freelancer, Part-Time, Intern and unstated. Calculate the contract share (Contract + Temporary + Freelancer) of postings that state a work type, and the unstated share of all postings.
3. Pull the top 15 employers posting contract or temporary roles for this role in the location. Leave out job boards and aggregators, flag likely staffing firms, consultancies and IT-services firms by name, and keep the top 8.
4. Pull our company's vendors with active engagements in that workload: vendor, engagements, delivery locations, relationship type. Pull up to 2 pages; sort by engagements yourself.
5. Pull permanent base pay for the role in the location (median, 10th–90th percentile, confidence, salaries) as the permanent benchmark.
6. Recommend a split using the rules below, with a conversion plan for any ongoing need.

OUTPUT
- Bottom line: 2 sentences: the recommended split and the market fact behind it.
- Recommended next step: one action (who, what, by when) and its justification.
- "Market evidence": Measure | Value | What it means. Rows: contract share of typed postings, unstated share, top contract suppliers, our vendors in this workload, permanent median base pay.
- "Recommended split": Type | Headcount | Route (vendor, agency or direct) | Why.
- Gaps: what Draup doesn't have (contractor day rates, tax and co-employment rules, your time-to-fill and contractor spend).
- Detail: full work-type table; vendor table (top 10 by engagements).

RULES
- The contract share is a share of postings that state a work type, not of the workforce; always show the unstated share beside it.
- Lean contract when the need lasts under 12 months or the contract share is 40% or more; lean permanent when the need is ongoing and the contract share is under 20%; otherwise split by duration (editable defaults). Apply this separately to fixed-term and ongoing parts of a need.
- With 2 or more active vendors in the workload, route contract demand through them before adding agencies.
- Draup has no contractor rates: never estimate a day rate from base pay.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Contract or permanent for [Headcount] [Role] in [Location] over [Duration of need]? Show the contract share of postings, top contract suppliers, our vendors for this work and permanent base pay; recommend a split.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of our vendors in this workload deliver from [Location] or a cheaper nearby hub?
```

```text
Compare the contract share for this role in [Second location] and [Third location].
```

```text
Draft the business case for converting the ongoing contractors to permanent hires after 9 months, using permanent median base pay.
```

```text
Write a client-ready note recommending the contract/permanent mix for this role. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Many postings don't state a work type; treat the contract share as a direction, not a precise figure. If your need is part fixed-term and part ongoing, give both parts in Duration.
- Staffing firms at the top of the contract-posting list usually mean a liquid contractor market you can tap quickly.
- If the need will outlast a year, plan the conversion to permanent up front; it's usually cheaper than renewing contracts.

## Related prompts

- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [How much contract labour a company uses](../../prompts/16-contingent-and-vendors/contract-footprint.md): Evidence of one company's contingent-labour use: its postings split by work type, contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict, optionally against a peer.
- [Contract, part-time and remote mix](../../prompts/06-hiring-demand/work-mix.md): How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `talent_demand_visualize_work_type`, `talent_demand_top_companies_v3`, `get_outsourcing_engagement_details`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `planning-contract-or-fulltime`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
