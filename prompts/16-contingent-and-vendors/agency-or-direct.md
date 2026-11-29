[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Agency or direct for this role?

> **A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a hiring manager asks for an agency, at quarterly agency-budget planning, or when a req has stalled. Use "How much hiring runs through agencies" to compare agency share across several roles or markets without a call per req, "Contract or full-time for this role?" when the question is contract versus permanent, and "Price a hard-to-fill search" if you are the agency setting terms with a client. | Talent Acquisition Leader, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Hiring difficulty, Talent supply, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Reqs]` | Site Reliability Engineer, senior individual contributor, 2 openings; Payroll Analyst, individual contributor, 1; Director of Engineering, director, 1 |
| `[Place]` | Atlanta |
| `[Agency fee]` | 20% of first-year base |
| `[Retained fee (optional)]` | 30% |
| `[Days open (optional)]` | Site Reliability Engineer 75 days |
| `[Context (optional)]` | agency budget cut next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-acquisition sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Reqs: [up to 3 roles with level and openings, e.g. Site Reliability Engineer, senior, 2; Director of Engineering, director, 1]
- Place: [one city or country, e.g. Atlanta]
- Agency fee: [e.g. 20% of first-year base]
- Retained fee (optional): [e.g. 30%; blank = the agency fee, say so]
- Days open (optional): [e.g. "Site Reliability Engineer 75 days"]
- Context (optional): [e.g. "agency budget cut next year"]

STEPS
1. Resolve each role and the place to Draup's exact names; say which were used (else the nearest role; say so). First pass: 3 reqs; offer to continue.
2. One lookup each, all reqs together: hiring difficulty (0–10, band, top 2 drivers; missing = "no score"); talent pool (size, 95% range, projected growth per year); base pay (median, 10th–90th, confidence, salaries, exchange rate).
3. Per req, the 12 most recent complete months (print the dates), job portals excluded: (a) total postings = industry breakdown summed, unassigned included; (b) the same, Draup's "Recruitment & Staffing Services" sub-industry only. Agency share = (b) ÷ (a). If (a) is under 100, retry once with 2 common posting titles and label the share "by title".
4. Budget allowing (about 14 lookups, role look-ups included): top 8 staffing firms for the highest-share req, minus job marketplaces.
5. Call each req with the rules below; name the deciding test.
6. Fee = fee rate × median and × 90th-percentile base, times openings (Retained fee for Retained calls); on Direct calls, "fee avoided". Placeholder pay: no fee figure.

OUTPUT
- Bottom line: 2 sentences: how many reqs go Direct, Agency or Retained and the fees at stake and avoided.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Agency or direct": Req | Difficulty (0–10, band) | Agency share (postings, last 12 months) | Call | Fee (median–90th, all openings).
- "Why": Req | Talent pool (95% range) | Median base (10th–90th, confidence) | Deciding test.
- "Agencies already posting" (if step 4 ran): top 5.
- Gaps: Draup has no time to fill, agency fill rates or fee benchmarks; check your source-of-hire data.
- Detail: drivers, growth, posting counts, salaries, USD.

RULES
- Call, first match wins (editable defaults): (1) Retained: director or above, with a score of 5+, no score, or a pool under 1,000. (2) Agency: score 7+; or 5–6.9 with agency share 15%+ or 60+ days open. (3) Direct first, agency backup: any other score of 5–6.9; brief one agency if no shortlist in 30 days. (4) Direct: score under 5; at agency share 15%+ add "market habit, not need". (5) No score, below director: pool under 1,000 or 60+ days open = Agency, else Direct first; label "no score".
- An agency share on under 100 postings is unknown and triggers nothing. It counts postings, not hires.
- Within 0.3 of a cut-off: add "borderline". Never invent a fee rate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and unit on every number (e.g. "median annual base pay, USD"). Never fill gaps from memory or outside sources.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers; one location at a time.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range, confidence and salaries. Under 30 salaries is indicative only; Low confidence or a 10th or median matching the 90th is a placeholder. Base pay only: not bonus, equity or total compensation.
- Postings cover about the last 12 months; leave out job boards and aggregators, flag staffing firms, merge duplicate names.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Direct, Agency or Retained for each of [Reqs] in [Place]? Use Draup's 0–10 difficulty, talent pool, staffing firms' share of postings (last 12 months) and base pay; show the fee at [Agency fee] on median and 90th-percentile base.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with our agency fee at [18%] and show the change in total fees.
```

```text
For the reqs called Agency, which staffing firms post most for them in [Place], and how has their activity changed year on year?
```

```text
Draft a short note to the hiring manager explaining why this req goes direct first, using two numbers from this answer.
```

```text
Which nearby cities would make the Agency reqs easier to fill directly? Check difficulty one city at a time.
```

```text
Run the same call for our remaining reqs: [Role 4], [Role 5], [Role 6].
```

## Tips for better results

- Fill in days open: a req stuck for two months or more often justifies agency help even when the market score is only High.
- A high agency share on an easy role usually reflects market habit; those reqs are often the quickest place to cut agency spend.
- Agree with finance whether agency fees are charged on base or on first-year total pay; Draup's figures are base pay only.
- When a title maps to a nearest Draup role, check where that role's postings come from; a mortgage title mapped to a general underwriting role can mostly reflect insurers.

## Related prompts

- [Bill rate versus market pay](../../prompts/16-contingent-and-vendors/bill-rate-check.md): A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.
- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `vendors-agency-or-direct`.

</details>

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
