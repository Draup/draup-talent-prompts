[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which staffing suppliers to keep

> **A Keep, Consolidate, Exit-candidate or Review call for each staffing supplier on your list, based on its work at your company, at two peers and its agency postings in your main role–market pairs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a supplier rationalisation, a managed-service renewal or a preferred-supplier list refresh, when you already know which firms you use. Use "Staffing suppliers a company uses" to discover a company's staffing firms from scratch, "Vet a staffing, RPO or IT vendor" to check one firm in depth, and "How much hiring runs through agencies" for the agency share of a job market rather than supplier calls. | Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 6–10 min | Vendors & contingent, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | woodgrovebank.com |
| `[Our suppliers]` | Tailspin Talent, Kforce, Insight Global, Robert Half, TEKsystems |
| `[Peers]` | margiesbank.com, northwindpay.com |
| `[Main role–market pairs]` | Business Analyst in Pittsburgh; Registered Nurse in Houston |
| `[Context]` | Optional: cutting from 8 suppliers to 4 at the managed-service renewal |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contingent-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Our suppliers: [up to 8 staffing, recruitment or RPO firms we use, e.g. Tailspin Talent, Kforce, Insight Global, Robert Half, TEKsystems]
- Peers: [2 company websites, e.g. margiesbank.com, northwindpay.com]
- Main role–market pairs: [1–2 roles and markets where we use agencies most, e.g. Business Analyst in Pittsburgh; Registered Nurse in Houston]
- Context (optional): [e.g. "cutting from 8 suppliers to 4 at the managed-service renewal"]

STEPS
1. Find our company and each peer by website and check each match (a different organisation, subsidiary or similar-sounding company Draup suggests: retry once by name, show both and ask me). Resolve each role and market (a metro or a full country name). First pass: 8 suppliers and 2 pairs (about 14 lookups); offer to continue.
2. Market footprint: all pairs together, Draup's "Recruitment & Staffing Services" sub-industry only, job portals excluded: top 20 firms by postings in the 12 most recent complete months, then the 12 months before (print both windows). Merge group brands.
3. Exact supplier names: match each supplier to the names in step 2. For any not found, one company lookup by name: keep the staffing firm itself (not a look-alike or a client), use the name Draup returns, and include its separately listed brands.
4. Footprint at each company: one lookup each for our company and each peer, limited to those exact names, across all work: engagements, top 3 workloads, tier.
5. Call each supplier and name the deciding test.

OUTPUT
- Bottom line: 2 sentences: how many suppliers to keep, consolidate or review, and where the review should focus.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Supplier calls": Supplier | Engagements at us | At each peer | Agency postings, latest 12 months (change) | Call. Sorted Keep, Consolidate, Exit candidate, Review.
- "Why": one line per supplier: the deciding test and any thin data.
- Gaps: Draup has no spend, fill rates, time to fill, quality scores, contractor headcounts or bill rates; check your vendor-management system and scorecards.
- Detail: switch candidates (agencies in step 2 ranking above our suppliers); merged brands; window totals.

RULES (editable defaults)
- Market strength: Strong = top 10 in step 2 with 20+ postings; Present = elsewhere in the top 20; Not seen = absent. If step 2's top 20 sum to under 100 postings in the latest window, market strength is "unknown" for every supplier and drives no call; say so. A firm's change only at 20+ postings in either window; absent earlier = "new in top 20".
- Call, first match wins: (1) Review = no company match, no engagements anywhere and not in step 2; (2) Keep = 3+ engagements at us, or Strong; (3) Exit candidate = no engagements at us and Not seen (peer use noted); (4) Consolidate = everything else.
- Missing from our engagements = "not seen in Draup", never "not used".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, supplier, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For each firm in [Our suppliers], show Draup engagements at [Our company] and at [Peers], and its agency postings for [Main role–market pairs] (last 12 months vs prior 12), then call it Keep, Consolidate, Exit candidate or Review.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the switch candidates in more detail: agencies posting most in our pairs that already serve a peer, with their engagements and tiers.
```

```text
Run "Vet a staffing, RPO or IT vendor" on the supplier we plan to consolidate onto.
```

```text
Repeat the market footprint for two more role–market pairs and update the calls.
```

```text
Which managed-service or vendor-management providers run contingent programmes at our peers? Pull their vendors in Workforce Administration & Management work.
```

```text
Turn the calls into a one-page note for our procurement and HR leads.
```

## Tips for better results

- Paste your supplier names as you know them; big groups often appear in Draup under a legal or brand name, and the prompt finds it for you.
- A supplier with few Draup engagements can still be your largest by spend; treat Exit candidate as a question for your own records, not a decision.
- Pick the pairs where you spend most on agencies; market footprint in a pair you rarely staff tells you little.

## Related prompts

- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
