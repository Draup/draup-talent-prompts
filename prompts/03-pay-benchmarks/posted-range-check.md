[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Is our posted pay range competitive?

> **How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're about to post a job with a pay range (pay-transparency markets especially), or applications are thin and you suspect the range. Use "Who pays most for this role" for employer pay from reported salaries, "Audit our pay ranges against market" to test many ranges against Draup's medians, "Recommend an offer range for a req" to build offer points for a candidate, and "Contract rates for a role" for daily or hourly contract rates. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[Place]` | Seattle |
| `[Our posted range]` | USD 140,000–170,000 annual |
| `[Alternative ceiling (optional)]` | USD 187,000 (default: our maximum + 10%) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my pay-transparency and recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Product Manager]
- Place: [city, state or country where job postings often state pay, e.g. Seattle]
- Our posted range: [annual base, e.g. USD 140,000–170,000]
- Alternative ceiling (optional): [a higher maximum to test; default: our maximum + 10%]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. Outside the US, run step 4 twice: with our range as typed and converted to USD at Draup's rate (step 7); if the two readings disagree, say so and base the Bottom line on the benchmark check.
2. Count all postings for Role in Place.
3. Count postings that state pay, split by pay period (annual, hourly, daily, monthly). Use annual-pay postings only; say how many were set aside.
4. Count annual-pay postings whose advertised range:
   - starts at or above our maximum ("start above us");
   - tops out at or below our minimum ("top out below us");
   - sits entirely inside our range ("inside us").
   The rest overlap our range. Share = count ÷ annual-pay postings.
5. If more than 25% start above us (editable default), re-count "start above" for the Alternative ceiling and report the new share.
6. Top employers posting ranges that start above our maximum: pull 20 so 8 survive cleaning; leave out job boards, flag staffing and consulting firms by name (an industry tag can miss them) and merge brands with their parent.
7. Pull Draup's pay benchmark for Role in Place (median, 10th and 90th percentiles, confidence) to set our range beside it.

OUTPUT
- Bottom line: 2 sentences: is our range competitive, and the single change that would fix it.
- Recommended next step: one action with an owner and a date, and the share behind it.
- "Our range vs posted ranges" table: Bucket | Annual-pay postings | Share. Rows: start above us, overlap, inside us, top out below us, total; then postings set aside.
- "Who posts above our ceiling" table: Employer | Postings | Type (in-house, staffing, or IT services and consulting). Up to 8.
- "Benchmark check": one line placing our minimum and maximum against Draup's median and 10th–90th range.
- Suggested adjustment: one line: raise to the Alternative ceiling or hold, with the share it changes.
- Gaps: only postings that state pay count, often a minority outside pay-transparency markets; advertised ranges are not offers.
- Detail: counts per pay period, the window and the employers set aside.

RULES
- Shares use annual-pay postings only, and the four buckets add up to 100%.
- Under 100 annual-pay postings (editable default): call the result directional. Under 30 (common where few postings state pay): skip the buckets and step 5; base the Bottom line on the benchmark check.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "annual-pay postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Benchmark: show the salaries behind it; under 30 or Low confidence = indicative only.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare our posted range [Our posted range] for [Role] in [Place] with pay ranges in rival job postings (last 12 months): share starting above our ceiling or below our floor, top employers advertising above us. Annual pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the check with a range of [USD 150,000–185,000] and compare the shares.
```

```text
Run "Who pays most for this role" in [Place] to compare reported salaries with what rivals advertise.
```

```text
Write the pay-range line for the job ad. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat this for [Second place] where we also post the role.
```

## Tips for better results

- Run this before posting in pay-transparency markets; the share of rival ranges starting above your ceiling is often the clearest warning sign.
- Outside the US, the comparison can flip depending on the currency reading; when the two readings disagree, rely on the benchmark check.
- In contractor-heavy markets many postings quote daily or hourly rates; setting them aside keeps the annual comparison clean, and "Contract rates for a role" covers them. Where ads often quote monthly pay, check whether the employer pays 12 or 14 times a year before comparing.

## Related prompts

- [Who pays most for this role](../../prompts/03-pay-benchmarks/by-employer.md): Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- [Shift and sign-on terms in job ads](../../prompts/06-hiring-demand/shift-terms.md): For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `suggestions_pay_rate`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `pay-posted-range-check`.

</details>

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
