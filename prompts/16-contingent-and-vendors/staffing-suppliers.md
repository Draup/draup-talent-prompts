[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Staffing suppliers a company uses

> **The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You review your contingent-labour supplier base, benchmark a peer's, or (for agencies) see who already supplies a target. Use "Which vendors a company uses" for every vendor type including IT-services firms, "Vet a staffing, RPO or IT vendor" to check one firm in depth, "How much hiring runs through agencies" for agencies active in a job market rather than at one company, and "How much contract labour a company uses" for evidence of contract hiring in its postings. | Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 4–6 min | Vendors & contingent, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | tailspinbank.com |
| `[Our supplier list]` | Optional: Tailspin Talent, Kforce, Insight Global |
| `[Delivery city]` | Optional: Hyderabad |
| `[Our firm (optional, agencies)]` | Tailspin Talent Partners |
| `[Context]` | Optional: moving contractors to a managed-service provider next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contingent-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. tailspinbank.com; your own company works too, e.g. northwindhealth.com]
- Our supplier list (optional): [staffing firms we use today, e.g. Tailspin Talent, Kforce, Insight Global]
- Delivery city (optional): [e.g. Hyderabad]
- Our firm (optional, agencies): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "moving contractors to a managed-service provider next year"]

STEPS
1. Find the company by website and check it is the company I meant (no match, a different organisation, a subsidiary or a similar-sounding company Draup suggests: retry once by name, show both and ask me). Resolve the delivery city to Draup's location name.
2. Pull the company's total active vendor engagements from its directory profile.
3. Recruiting vendors: pull its vendors in Talent Acquisition ranked by engagement count, largest first (up to 25; if rows come back alphabetical, sort them yourself), plus the total vendor count.
4. Largest vendors overall: pull its whole vendor list ranked by engagements, top 25.
5. From steps 3–4, pick the staffing, recruitment, RPO, managed-service and centre-staffing firms by name and mark these labels as inferred. Leave out IT-services and consulting firms, job boards and marketplaces, and the company's own units (a vendor sharing only its name or initials may be independent: list it in Detail). Merge name variants of one firm and say which you merged.
6. For up to 12 of those firms, pull their engagements across all work at this company in one lookup, using the vendor names exactly as Draup listed them: engagements, workloads, delivery locations, relationship tier.
7. If I gave a delivery city, repeat step 6 limited to vendors delivering from it.
8. If I gave our supplier list, match it against step 6: on both lists, only theirs, only ours. If I named our firm, say whether it appears.

OUTPUT
- Bottom line: 2 sentences: how many staffing suppliers, how concentrated, and what it means for my plan.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Staffing suppliers": Firm | Engagements (all work) | Share of staffing engagements | Main workloads (top 3) | Tier. Top 10, largest first.
- "Shape": one line each: staffing suppliers found; their engagements as a share of all the company's active engagements; top-supplier and top-3 shares; model; firms delivering from [Delivery city] (if given).
- "Versus our list" (only if I gave one): three short lines.
- Gaps: no contractor headcounts, bill rates, spend or managed-service set-up in Draup; check your vendor-management system.
- Detail: firms 11–12; firms seen only in recruiting work; merged name variants.

RULES (editable defaults)
- Shares are of all staffing firms found (beyond the 12, use recruiting engagements), not of the company's whole contingent workforce: say so.
- Model, checked in this order, first match wins: under 10 staffing engagements "Too thin to classify"; "Consolidated" if one firm holds 50%+ or the top 3 hold 75%+; "Fragmented" if the top 3 hold under 40%; otherwise "Core plus tail".
- Call a firm strategic only if Draup tiers it Strategic Partner; a firm with 1–2 engagements in one workload is tail.
- A firm on our list that Draup does not show is "not seen in Draup", never "not used".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
List the staffing, recruitment and RPO firms [Company] uses from Draup: top 10 by active engagements across all work, name variants merged, tier, workloads, share of staffing engagements, firms delivering from [Delivery city], and overlap with [Our supplier list].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same list for our two closest peers and show which staffing firms serve all three of us.
```

```text
Run "Vet a staffing, RPO or IT vendor" on the largest staffing supplier.
```

```text
Show the staffing firms that deliver from India, with the workloads each covers.
```

```text
Which of these staffing firms are tiered Strategic Partner, and in which workloads?
```

```text
Which managed-service or vendor-management providers run contingent programmes at this company? Pull its vendors in Workforce Administration & Management work.
```

## Tips for better results

- Run it on a peer and on your own company: the gap between the two lists is often the quickest agenda for a supplier review.
- Staffing firms often appear under IT workloads such as application development rather than under recruiting, which is why the prompt checks the largest vendors too.
- Big staffing groups often appear under several entity names; check the merged list before quoting a share.

## Related prompts

- [Which vendors a company uses](../../prompts/16-contingent-and-vendors/company-map.md): A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
