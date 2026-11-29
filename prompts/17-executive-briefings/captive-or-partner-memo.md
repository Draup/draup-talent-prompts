[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Own centre or partner: decision memo

> **A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When leadership has picked (or nearly picked) a city and must choose between building its own centre and handing the work to an IT-services or outsourcing partner. Use "Location decision memo" when the open question is which city, and "Who could build our centre for us?" to shortlist partner firms once the lean is partner. | CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand, Vendors & contingent, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Work to place]` | accounts payable and general ledger |
| `[Team]` | 40 Accounts Payable Administrators, 15 General Ledger Accountants |
| `[City]` | Krakow |
| `[Timeline]` | live within 9 months |
| `[Peers (optional)]` | hsbc.com, ubs.com |
| `[Context (optional)]` | a partner already runs our payroll |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location-strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Work to place: [function or workload, e.g. accounts payable and general ledger]
- Team: [up to 3 roles with headcount, e.g. 40 Accounts Payable Administrators, 15 General Ledger Accountants]
- City: [e.g. Krakow]
- Timeline: [e.g. live within 9 months]
- Peers (optional): [up to 2 websites, e.g. hsbc.com, ubs.com]
- Context (optional): [e.g. "a partner already runs our payroll"]

STEPS
1. Resolve the workload, city and roles. A role showing only "fewer than 50" or no pay: use the country figure or the closest established role, labelled. Find each peer by website; if the name returned is a subsidiary, fuzzy match or different organisation, retry once by name, show both and ask me.
2. Own-centre case, one lookup each for all roles in the city: talent size (95% range, growth/yr, projected), hiring difficulty with drivers, base pay (median, 10th–90th percentile, confidence, salaries). Team cost = headcount × median, local and USD.
3. Partner bench: these roles' postings in the city, last 12 months, with the IT-services, professional-services and outsourcing share; then the top 15 posting employers, job boards and aggregators removed, duplicates merged, service providers and staffing firms marked.
4. Per peer: vendors with active engagements in this workload delivered from the city (names, counts); and any Draup-tagged capability centre it runs there for this function (check up to 25 sites), with tracked site workforce.
5. Lean (editable defaults), first match wins: "Partner first" if any role's hires exceed 5% of its own pool, any role is Very High, or the timeline is under 6 months; "Own centre" if headcount is 50+, every role is under 2% of its pool and none is above High; otherwise "Partner builds, we take over later". A role with no pool or pay is unknown: never "Own centre".

OUTPUT
- Bottom line: 2 sentences: the lean, why, and its biggest assumption.
- Recommended next step: the decision to request, plus one action (owner, date).
- "Own centre vs partner": Factor | What Draup shows | Favours. Rows: tightest role's share of its pool; hardest role (0–10, band); own-team annual base cost (USD); partner bench; peer practice; timeline fit.
- "Why this lean": 3 bullets: fact → implication.
- "Risks and mitigations": up to 3.
- Gaps: vendor rates, transition costs, contracts, rents, incentives and labour law aren't in Draup; get two partner quotes.
- Detail: per-role size, difficulty drivers and pay (range, confidence, salaries); employer list; peer engagement rows.

RULES
- Draup has no vendor prices: never call the partner route cheaper or dearer.
- If service providers post over half these roles' local postings, say an own centre competes with them for people.
- A vendor's workload and delivery-city lists cover all its work for that company: say so where it matters.
- Peers' choices are context, not proof.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency, with USD at Draup's own exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th percentile = placeholder: use the country figure, labelled.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount. Site figures are Draup-tracked, not official headcount.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Own centre or partner for [Work to place] in [City]: pool and difficulty for [Team], our annual base-pay cost, service providers' share of local postings, what [Peers] do, a lean with reasons, risks and the decision.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Shortlist the outsourcing partners most active for [Work to place] in [City], with their local workforce and delivery cities.
```

```text
Re-run the lean with [Headcount] instead, and show which factor changes.
```

```text
Compare the same team in [Second city] on the same table.
```

```text
Turn this memo into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Bring two partner quotes to the meeting; the memo deliberately leaves vendor prices to them.
- If service providers dominate local postings, an own centre often pays a premium to attract the same people; plan for it in the business case.
- "Partner builds, we take over later" is often the safer answer when one role is tight but the rest of the team is easy.
- Re-check the lean if the timeline moves; a short timeline usually tips it towards a partner.

## Related prompts

- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Workforce plan memo for a new capability](../../prompts/17-executive-briefings/new-capability-memo.md): A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.
- [Who could build our centre for us?](../../prompts/04-location-strategy/build-partners.md): A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads.
- [One-city centre business case](../../prompts/04-location-strategy/centre-business-case.md): A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_account_id`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_outsourcing_engagement_details`, `get_account_key_locations`

Status: **tested live**. Prompt id: `exec-captive-or-partner-memo`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
