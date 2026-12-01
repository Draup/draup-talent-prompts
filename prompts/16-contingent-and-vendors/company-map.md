[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which vendors a company uses

> **A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before benchmarking your own vendor footprint, planning a vendor consolidation, or meeting a peer's or client's procurement or HR team. Use "Compare how peers use vendors" to put several companies side by side, "Staffing suppliers a company uses" when you only care about staffing and contingent-labour firms, and "Vendor dependency and exit risk" to test how much one workload rests on a single vendor. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader, Location Strategy & GCC | Everyone | 2–4 min | Vendors & contingent, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | tailspinbio.com |
| `[Function focus]` | Optional: HR and recruiting |
| `[Delivery city]` | Optional: Bengaluru |
| `[Context]` | Optional: consolidating IT vendors next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my vendor-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. tailspinbio.com; your own company works too, e.g. northwindhealth.com]
- Function focus (optional): [e.g. HR and recruiting, IT; default: its top outsourced work]
- Delivery city (optional): [e.g. Bengaluru]
- Context (optional): [e.g. "consolidating IT vendors next year"]

STEPS
1. Find the company by website and confirm it is the parent, not a subsidiary, captive centre or similar-sounding company Draup suggests; if there is no match or a wrong one, retry once by name, show both and ask me. Resolve the delivery city to Draup's location name.
2. Pull the company's total active vendor engagements from its directory profile.
3. Pull the workloads it outsources most (Draup ranks them but gives no counts) and keep the top 4. If I gave a function focus, map it to up to 4 Draup workloads instead (no look-alikes) and say which (e.g. HR and recruiting = Talent Acquisition, Payroll, Compensation & Benefits).
4. Pull the vendor list ranked by engagements, largest first, top 15 (sort yourself if rows come back alphabetical): vendor, engagements, workloads, delivery locations, tier, and the total vendor count.
5. For each workload from step 3, pull its vendors ranked by engagements (up to 25): total vendor count, engagements summed (say if only the top 25), top 3 vendors and their share, and vendors with only 1–2 engagements.
6. If I gave a delivery city, pull the vendors delivering from it, top 8 by engagements.
7. Label each top-15 vendor by type: IT services, consulting, staffing or recruitment, marketing agency, facilities, specialist, or not an outside vendor (own subsidiary, captive centre, sister company, job board, a client or partner). Mark labels inferred from the name; merge name variants.

OUTPUT
- Bottom line: 2 sentences: how many vendors, who dominates, and what it means for my plan.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Top vendors": Vendor | Type | Active engagements | Main workloads (top 3) | Tier. Top 10, largest first.
- "What they outsource": Workload | Vendors | Engagements | Top vendor (engagements) | Model. One row per workload.
- "Concentration": one line: top vendor's share and top 3 vendors' share of all active engagements (step 4 counts ÷ step 2 total).
- "Delivered from [Delivery city]" (only if I gave a city): one line, top 8 vendors with engagements.
- Gaps: no contract values, start dates, rates or contractor headcounts in Draup; check your contingent-spend system.
- Detail: vendors 11–15; every staffing or recruitment firm seen, with engagements; delivery countries named most often.

RULES
- Model per workload (editable defaults), first match wins: under 5 engagements "Too thin to classify". "Consolidated": top vendor 50%+ or top 3 75%+ of engagements. "Fragmented": top 3 under 40%. "Core plus tail": top 3 at 40–75% with 10+ vendors on 1–2 engagements. Otherwise "Mixed".
- Call the vendor base concentrated if the top vendor holds 20%+ of active engagements or the top 3 40%+ (editable defaults).
- With a workload or city filter, counts cover only that work, while each vendor's workload and location lists cover all its work: say so.
- Never show outsourced headcount (a modelled estimate). Engagements are active and undated: no trend claims.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, workload and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map [Company]'s outside vendors from Draup: top 10 by active engagements with type, workloads, delivery locations and tier; the 4 most-outsourced workloads with vendor counts; top-vendor share; vendors delivering from [Delivery city].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Compare how peers use vendors" for this company and its three closest competitors.
```

```text
Show the full vendor list for Talent Acquisition only, with each vendor's delivery locations.
```

```text
Which of these vendors also deliver from Hyderabad, and for which workloads?
```

```text
Run "Vet a staffing, RPO or IT vendor" on the top vendor in the first table.
```

## Tips for better results

- Run it on your own company first: the vendor list often surfaces agencies and small suppliers that procurement does not track centrally.
- A long tail of vendors with one or two engagements each in the same workload is often the clearest consolidation case.
- Check the type column before acting: captive centres, sister companies and job boards can appear as vendors and should not count toward consolidation.

## Related prompts

- [Compare how peers use vendors](../../prompts/16-contingent-and-vendors/peer-benchmark.md): A side-by-side benchmark of up to 4 companies: how heavily each relies on outside vendors, which vendors they share, and how each sources one chosen workload (consolidated, core plus tail, mixed or fragmented).
- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [A company's HR tech stack](../../prompts/13-company-workforce/hr-tech-stack.md): The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.
- [Compare HR teams across peers](../../prompts/13-company-workforce/hr-team-benchmark.md): A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
