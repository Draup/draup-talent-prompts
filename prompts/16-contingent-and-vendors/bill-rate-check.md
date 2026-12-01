[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Bill rate versus market pay

> **A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You review a staffing supplier's rate card, approve an out-of-band rate, or (for agencies) price a new role. Use "Pay range for one role and city" for a full pay benchmark for one role, and "Contract or full-time for this role?" when the question is whether to use contractors at all. | Workforce Planner & People Analytics, Total Rewards & Compensation, Talent Acquisition Leader | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles and bill rates]` | Java Developer USD 95/hour; Business Analyst USD 78/hour |
| `[Location]` | Charlotte |
| `[Hours per year]` | Optional: 2,080 |
| `[Context]` | Optional: renewing our IT staffing rate card in January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contingent-workforce pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles and bill rates: [up to 4, with currency and unit, e.g. Java Developer USD 95/hour; Business Analyst USD 78/hour]
- Location: [one city or country, e.g. Charlotte]
- Hours per year (optional): [default 2,080 for hourly rates, 260 days for daily rates]
- Context (optional): [e.g. "renewing our IT staffing rate card in January"]

STEPS
1. Resolve each role to Draup's role name (if a title isn't a Draup role, use the nearest role and say so; say if a match is only a suggested near match) and the location to Draup's location name.
2. Pull base pay for all roles in the location in one lookup: median, 10th and 90th percentiles, currency, Draup's exchange rate, confidence, number of salaries and date updated.
3. Turn each bill rate into an annual figure: hourly × hours per year, daily × days, monthly × 12. If the bill currency differs from the pay currency, convert with Draup's exchange rate and say so.
4. Bill-to-pay ratio = annual bill ÷ median base pay. Also work out annual bill ÷ 90th-percentile base pay.
5. Band each role with the rules below.

OUTPUT
- Bottom line: 2 sentences: which rates look high or low against market base pay, and what that means for my rate card.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Bill rate vs market pay": Role | Annual bill (local; USD) | Median base (10th–90th) | Bill ÷ median | Band. One row per role.
- "What the gap covers": one line: the ratio has to pay for the contractor's own pay, employer taxes and benefits, and the supplier's overhead and margin; Draup does not split these.
- Gaps: Draup has no bill rates, contractor pay rates or supplier margins; check your vendor-management system's rate data and your managed-service provider's benchmark.
- Detail: per role, confidence, salaries counted and date updated; the hours or days assumption used.

RULES (editable defaults: set them to your own rate-card targets)
- Band, checked in this order, first match wins: placeholder pay figure or under 30 salaries = "Indicative only" (no advice on it); bill ÷ median under 1.3 = "Lean"; 1.3 to 1.8 = "Mid"; over 1.8 = "High: ask for a breakdown". Separately, flag "below top-of-market pay" next to the band when bill ÷ 90th percentile is under 1.0: a fill risk for senior hires, as the 90th percentile spans all experience levels.
- Never call the ratio the supplier's margin, and never compare a role across locations in one run.
- If a role has no pay data in the city, say so and offer the country figure as a separate, labelled row.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show how many salaries a pay figure rests on; under 30 salaries is indicative only. If several roles return the identical median, the 10th percentile equals the 90th, or confidence is Low, treat the figure as a placeholder and never rank on it.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare these bill rates with Draup's market base pay in [Location]: [Roles and bill rates]. Annualise each, show median and 10th–90th base pay with confidence, the bill-to-median ratio and a band (Lean, Mid, High). Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the bill rate for each role that would keep the same ratio in Pune.
```

```text
Which of these roles has the widest pay range, so the rate matters most for quality?
```

```text
Draft a short note to our staffing supplier asking for a cost breakdown on the High-band roles.
```

```text
Run "Pay range for one role and city" for the role with the highest ratio.
```

## Tips for better results

- Agree the hours assumption with your supplier first; a different number of billable hours changes every ratio.
- A rate below top-of-market base pay often explains slow fills better than any recruiting issue.
- Compare ratios across roles in the same city rather than against a universal target; markets and role mixes differ.

## Related prompts

- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
