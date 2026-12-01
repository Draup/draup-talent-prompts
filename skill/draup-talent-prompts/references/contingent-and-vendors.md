# Contingent workforce and vendors

Staffing, RPO and IT-services vendors, outsourced work, contract mix and vendor due diligence.

## Which vendors a company uses

- **id:** `vendors-company-map`
- **What you get:** A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- **Use it when:** Before benchmarking your own vendor footprint, planning a vendor consolidation, or meeting a peer's or client's procurement or HR team. Use "Compare how peers use vendors" to put several companies side by side, "Staffing suppliers a company uses" when you only care about staffing and contingent-labour firms, and "Vendor dependency and exit risk" to test how much one workload rests on a single vendor.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Company (e.g. tailspinbio.com); Function focus (optional) (e.g. HR and recruiting); Delivery city (optional) (e.g. Bengaluru); Context (optional) (e.g. consolidating IT vendors next year)

### Detailed prompt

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

### Quick version

```text
Map [Company]'s outside vendors from Draup: top 10 by active engagements with type, workloads, delivery locations and tier; the 4 most-outsourced workloads with vendor counts; top-vendor share; vendors delivering from [Delivery city].
```

### Follow-ups

- Now run "Compare how peers use vendors" for this company and its three closest competitors.
- Show the full vendor list for Talent Acquisition only, with each vendor's delivery locations.
- Which of these vendors also deliver from Hyderabad, and for which workloads?
- Run "Vet a staffing, RPO or IT vendor" on the top vendor in the first table.

### Tips

- Run it on your own company first: the vendor list often surfaces agencies and small suppliers that procurement does not track centrally.
- A long tail of vendors with one or two engagements each in the same workload is often the clearest consolidation case.
- Check the type column before acting: captive centres, sister companies and job boards can appear as vendors and should not count toward consolidation.

## Staffing suppliers a company uses

- **id:** `vendors-staffing-suppliers`
- **What you get:** The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- **Use it when:** You review your contingent-labour supplier base, benchmark a peer's, or (for agencies) see who already supplies a target. Use "Which vendors a company uses" for every vendor type including IT-services firms, "Vet a staffing, RPO or IT vendor" to check one firm in depth, "How much hiring runs through agencies" for agencies active in a job market rather than at one company, and "How much contract labour a company uses" for evidence of contract hiring in its postings.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Company (e.g. tailspinbank.com); Our supplier list (optional) (e.g. Tailspin Talent, Kforce, Insight Global); Delivery city (optional) (e.g. Hyderabad); Our firm (optional, agencies) (e.g. Tailspin Talent Partners); Context (optional) (e.g. moving contractors to a managed-service provider next year)

### Detailed prompt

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

### Quick version

```text
List the staffing, recruitment and RPO firms [Company] uses from Draup: top 10 by active engagements across all work, name variants merged, tier, workloads, share of staffing engagements, firms delivering from [Delivery city], and overlap with [Our supplier list].
```

### Follow-ups

- Run the same list for our two closest peers and show which staffing firms serve all three of us.
- Run "Vet a staffing, RPO or IT vendor" on the largest staffing supplier.
- Show the staffing firms that deliver from India, with the workloads each covers.
- Which of these staffing firms are tiered Strategic Partner, and in which workloads?
- Which managed-service or vendor-management providers run contingent programmes at this company? Pull its vendors in Workforce Administration & Management work.

### Tips

- Run it on a peer and on your own company: the gap between the two lists is often the quickest agenda for a supplier review.
- Staffing firms often appear under IT workloads such as application development rather than under recruiting, which is why the prompt checks the largest vendors too.
- Big staffing groups often appear under several entity names; check the merged list before quoting a share.

## Compare how peers use vendors

- **id:** `vendors-peer-benchmark`
- **What you get:** A side-by-side benchmark of up to 4 companies: how heavily each relies on outside vendors, which vendors they share, and how each sources one chosen workload (consolidated, core plus tail, mixed or fragmented).
- **Use it when:** You need evidence for a vendor strategy, an RPO or MSP decision, or a board question such as "do our peers outsource recruiting?". Use "Which vendors a company uses" for the full picture of one company, "Outsourcing landscape in an industry" for the whole industry rather than named peers, and "Shortlist vendors for an RFP" when you need names to invite rather than a benchmark.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our company (optional) (e.g. northwindhealth.com); Peers (e.g. tailspinbio.com, proselabs.com, lamnapharma.com); Workload to compare (e.g. Talent Acquisition); Context (optional) (e.g. moving to a single RPO partner?)

### Detailed prompt

```text
Act as my workforce-sourcing benchmark analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [2–4 company websites, e.g. tailspinbio.com, proselabs.com, lamnapharma.com; 3 if you give ours]
- Workload to compare: [one Draup workload, e.g. Talent Acquisition]
- Context (optional): [e.g. "moving to a single RPO partner?"]

STEPS
1. Find each company by website and confirm it is the parent, not a subsidiary or similar-sounding company Draup suggests (no match or a wrong one: retry once by name, show both and ask me). Cap the first pass at 4 companies. Map the workload to Draup's exact name, no look-alikes (e.g. "recruiting" = Talent Acquisition); say which names you used.
2. Pull all companies' directory profiles in one lookup: reported headcount, active vendor engagements and the top 10 vendor partners for each. Work out engagements per 1,000 reported employees.
3. Shared vendors: every vendor in the top-10 lists of 2 or more companies, with the companies it serves.
4. For each company, pull its vendors in the workload ranked by engagements, largest first (up to 25; if alphabetical, sort yourself), merging name variants of one vendor: total vendor count, engagements summed (say if only the top 25), top vendor share, top 3 share, Strategic Partners, and vendors with only 1–2 engagements.
5. Label each top vendor by type (IT services, consulting, staffing or recruitment, marketing agency, specialist, or not an outside vendor: own subsidiary, captive centre, job board), marking labels inferred from the name; leave non-vendors out of the shares.
6. Classify each company's model and say where our company sits against the peer median.

OUTPUT
- Bottom line: 2 sentences: how our company (if not given, the peer set) compares on vendor reliance and the workload's model, and what it means for our vendor strategy.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Vendor reliance": Company | Reported headcount | Active engagements | Per 1,000 employees | Top 3 partners. One row per company; peer median as the last row.
- "[Workload] sourcing model": Company | Vendors | Engagements | Top vendor (share) | Model. One row per company.
- "Shared vendors": one line each: vendor, type, companies served. Top 5.
- Gaps: no contract values, rates, start dates or contractor headcounts in Draup; check your vendor-management data.
- Detail: each company's top 5 vendors in the workload with engagements and tiers.

RULES
- Model (editable defaults), checked in this order, first match wins: under 5 engagements "Too thin to classify". "Consolidated": top vendor 50%+ or top 3 75%+ of engagements. "Fragmented": top 3 under 40%. "Core plus tail": top 3 at 40–75% with 10+ vendors on 1–2 engagements. Otherwise "Mixed".
- Engagements per 1,000 employees is a reliance index: never call it a contractor percentage.
- Call a difference meaningful only when a company's index is at least 1.5 times or at most two-thirds of the peer median (editable default).
- Never show outsourced headcount (a modelled estimate). Engagements are active and undated: no trend claims.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and workload I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "engagements per 1,000 reported employees, as of today"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Benchmark vendor use for [Our company] and [Peers]: active vendor engagements per 1,000 reported employees, shared vendors, and for [Workload to compare] each company's vendor count, top-vendor and top-3 shares and sourcing model.
```

### Follow-ups

- Repeat the workload comparison for Payroll and for Software Testing.
- Which staffing or recruitment firms serve two or more of these peers, and in which workloads?
- Run "Which vendors a company uses" for the peer with the most consolidated model.
- Turn this into a one-slide summary for our vendor-strategy review. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick peers of similar size and industry: engagement counts scale with company size, so the per-1,000 index is the fairer comparison.
- A peer that runs a workload through one Strategic Partner while you use many small agencies is often the strongest argument for an RPO or managed-service review.
- Large companies almost always carry a long tail of small suppliers; compare the top-3 share, not the tail, when judging how consolidated a peer is.

## Vendor dependency and exit risk

- **id:** `vendors-dependency-risk`
- **What you get:** A concentration-risk view of one outsourced workload at your company: how much rests on one vendor, that vendor's workforce trend and risk news, which other vendors already deliver the same work from the same city at peers, and an overall Red, Amber or Green rating.
- **Use it when:** A board, regulator or risk team asks about third-party concentration, before renewing a dominant vendor, or when a vendor shows signs of trouble. Use "Vet a staffing, RPO or IT vendor" for a full scorecard on one vendor, "Shortlist vendors for an RFP" to build a longlist from scratch, and "Which vendors a company uses" for the whole vendor map.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. northwindhealth.com); Workload (e.g. Software Testing); Delivery city (optional) (e.g. Hyderabad); Peers (e.g. tailspinbio.com, proselabs.com); Context (optional) (e.g. regulator asked about concentration risk)

### Detailed prompt

```text
Act as my third-party risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Workload: [one Draup workload, e.g. Software Testing]
- Delivery city (optional): [e.g. Hyderabad]
- Peers: [2 company websites to find replacement vendors, e.g. tailspinbio.com, proselabs.com]
- Context (optional): [e.g. "regulator asked about concentration risk"]

STEPS
1. Find our company and each peer by website and check each match is the company I meant (a different organisation, subsidiary or suggested near match: retry once by name, show both and ask me). Resolve the workload (no look-alikes) and the city; say which names you used.
2. Our dependency: pull our vendors in the workload (from the city, if given) ranked by engagements, largest first (up to 25), merging name variants: total vendor count, engagements summed, each vendor's share and tier. If the city returns nothing, say so and retry without it.
3. Main vendor (largest share): its tracked-workforce growth and leavers as a share of tracked workforce, in the delivery city (else company-wide), over the 12 months ending about 3 months ago; then its news in the last 90 days: layoffs, mergers or unit sales, delivery-centre changes, leadership changes (by role only).
4. Replacement options: for each peer, pull its vendors in the same workload from the same city (up to 10). List vendors we don't use ("new options") and vendors we use with a smaller share ("scale-up options").

OUTPUT
- Bottom line: 2 sentences: how much of this work rests on one vendor, its health, and how replaceable it is.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Dependency": Vendor | Engagements | Share | Tier. Top 6, then one "others" row.
- "Exit-risk check": Check | Finding (with window) | Rating. Rows: Concentration, Workforce trend, Risk news, Replacement options, Overall.
- Gaps: no contract terms, notice periods, contractor headcounts or transition costs in Draup; check your third-party risk register.
- Detail: replacement options by peer with engagements and tier; dated news items.

RULES (editable defaults; within each row, first match wins)
- Concentration: under 5 engagements "Too thin to classify"; Red if the main vendor holds 50%+ of our engagements; Amber 25–49%; else Green.
- Workforce trend: fewer than 30 moves "Too thin"; Red if tracked workforce shrank over 5%; Amber if it shrank 0–5%; else Green.
- Risk news: Red for layoffs, a merger or a unit sale touching this work or city; Amber for other restructuring or a CEO change; else Green.
- Replacement options: Green if 3+ other vendors deliver this work from this city (peers or our own list); Amber 1–2; Red none.
- Overall: Red if Concentration is Red and any other row is Red or Amber; Amber if any row is Red or 2+ rows are Amber; else Green. Leave "Not in Draup" and "Too thin" rows out and name them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, workload and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if tracked-workforce coverage is under 30%. No percentages on fewer than 30 moves.
- News: state the window (90 days). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Exit-risk check for [Workload] at [Our company] in [Delivery city]: each vendor's share of engagements, the main vendor's workforce trend and 90-day risk news, replacement vendors already used by [Peers] there; Red/Amber/Green with an overall rating.
```

### Follow-ups

- Repeat the check for Application Development & Maintenance in the same city.
- Run "Vet a staffing, RPO or IT vendor" on the strongest replacement option.
- Show the main vendor's tracked-workforce trend month by month for the last 12 months.
- Turn this into a one-paragraph note for our third-party risk committee.

### Tips

- Run it per city as well as overall: a vendor can hold a modest share company-wide but most of the work in one delivery centre.
- Replacement options that already serve a peer from the same city are usually the quickest to stand up; start transition talks there.
- A dominant vendor with healthy workforce numbers is still a concentration risk; the rating keeps the two apart on purpose.

## Shortlist vendors for an RFP

- **id:** `vendors-rfp-shortlist`
- **What you get:** A longlist of up to 10 vendors that already deliver one workload from one city to companies in your industry, rated by how proven they are, with the 4 strongest profiled and a question for each to put in the RFP.
- **Use it when:** You are about to run an RFP or RFI for outsourced work or a staffed team and need names to invite. Use "Vet a staffing, RPO or IT vendor" once you have a shortlist and want to check one vendor in depth, and "Vendor dependency and exit risk" when you are looking for alternatives to a vendor you already rely on.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Workload (e.g. Software Testing); Delivery city (e.g. Hyderabad); Our industry (e.g. Banking & Financial Services); Peers (optional) (e.g. contosobank.com, tailspinbank.com, woodgrovebank.com); Vendors to leave out (optional) (e.g. our current supplier); Context (optional) (e.g. RFP for a 40-person testing team, decision in Q2)

### Detailed prompt

```text
Act as my vendor-sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Workload: [one Draup workload, e.g. Software Testing]
- Delivery city: [e.g. Hyderabad]
- Our industry: [e.g. Banking & Financial Services — skip if you ran the start-here prompt]
- Peers (optional): [up to 3 company websites, e.g. contosobank.com, tailspinbank.com, woodgrovebank.com; default: our industry's 3 biggest outsourcers]
- Vendors to leave out (optional): [e.g. our current supplier]
- Context (optional): [e.g. "RFP for a 40-person testing team, decision in Q2"]

STEPS
1. Resolve the workload (exact Draup workload, no look-alikes), the city and our industry; say which names you used. Find each peer by website and check the name returned is the company I meant (a different organisation, subsidiary or suggested near match: retry once by name, show both and ask me). If I gave no peers, take the 3 biggest outsourcers in our industry from Draup's industry list and say so.
2. Industry vendors: pull our industry's most-engaged vendors (top 50 with active engagement counts).
3. Peer evidence: for each peer, pull its vendors in the workload that deliver from the city, ranked by engagements, largest first (up to 10; sort yourself if needed): vendor, engagements, tier. If a peer shows none, say so and retry once without the city, marking those rows "other locations".
4. Longlist: every vendor from step 3, topped up from the step 2 list (IT-services or staffing firms only) if fewer than 8. Merge name variants; drop job boards, marketing agencies, the peers' own units and vendors I asked to leave out.
5. For the 4 candidates with the most peer engagements (then industry engagements), pull each one's client snapshot: top 3 customers, customer industries, delivery locations and workloads.
6. Rate each candidate's fit with the rules below.

OUTPUT
- Bottom line: 2 sentences: how many credible vendors deliver this work from this city to companies like us, and the 3 to invite first.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "RFP longlist": Vendor | Peers using it from [city] (engagements) | Industry engagements | Fit | Tier at peers. Top 10, strongest first.
- "Why the top 4": one line each: top workloads and delivery hubs from its snapshot, and one question to put in the RFP.
- Gaps: no rates, capacity, certifications, financial health or contract terms in Draup; cover them in your RFI.
- Detail: vendors left out and why; each peer's vendor list for the workload.

RULES (editable defaults)
- Fit, checked in this order, first match wins: "Proven here" = delivers the workload from the city to 2+ peers; "Proven at a peer" = 1 peer; "Industry player" = in our industry's top 50 and, if profiled, its snapshot shows the workload or the city; "Unproven" = the rest, including vendors with no snapshot (write "Not in Draup").
- Rank by Fit, then peer engagements in the workload, then industry engagements.
- Industry engagements cover all the vendor's work in the industry: never present them as workload counts.
- A Strategic Partner to a peer that competes with us: note it as a conflict to discuss, don't drop it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every workload, place, industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Industry lists cover the top 50 entries only and favour the largest outsourcers; flag defunct or implausible entries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build an RFP longlist for [Workload] delivered from [Delivery city]: vendors our [Peers] use there, topped up from [Our industry]'s biggest vendors, rated Proven here, Proven at a peer, Industry player or Unproven; profile the top 4.
```

### Follow-ups

- Run "Vet a staffing, RPO or IT vendor" on the top 3 vendors and rank them.
- Repeat the longlist for Pune so we can compare the two cities.
- Draft ten RFI questions that close the gaps Draup can't answer for these vendors.
- Which of these vendors are Strategic Partners to our competitors, and in which workloads?

### Tips

- Vendors already delivering the same work from the same city to your peers are usually the fastest to ramp; the Fit label puts them first.
- Pick peers of similar size and regulation: a vendor proven at a much smaller company may not have the scale you need.
- Treat the longlist as a starting point for an RFI, not a recommendation; Draup sees relationships, not delivery quality.

## Vet a staffing, RPO or IT vendor

- **id:** `vendors-due-diligence`
- **What you get:** A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- **Use it when:** Before shortlisting, onboarding or renewing a staffing, RPO, MSP or IT-services vendor, or when a vendor pitches you. Use "Can a vendor staff this role?" to test bench depth for a specific role, "Shortlist vendors for an RFP" when you don't yet have a vendor in mind, and "Vendor dependency and exit risk" when the worry is how much work already rests on this vendor.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Vendor (e.g. tailspintalent.com); Our industry (e.g. Banking & Financial Services); Work we'd give them (e.g. Talent Acquisition from India); Competitors (optional) (e.g. proseware-bank.com, adatumpay.com); News window (optional) (e.g. 180 days); Context (optional) (e.g. renewal decision due next quarter)

### Detailed prompt

```text
Act as my vendor due-diligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Vendor: [website, e.g. tailspintalent.com]
- Our industry: [e.g. Banking & Financial Services — skip if you ran the start-here prompt]
- Work we'd give them: [workload and place, e.g. Talent Acquisition from India]
- Competitors (optional): [up to 2 websites, e.g. proseware-bank.com, adatumpay.com]
- News window (optional): [default 180 days for vendor checks; up to 365]
- Context (optional): [e.g. "renewal decision due next quarter"]

STEPS
1. Find the vendor by website: the operating company, not its parent group or sister brand (if wrong, retry by name, show both and ask me). Resolve our industry, workload and place (no look-alikes).
2. Pull its directory profile (sub-industry, HQ, delivery centres; confirm it is a staffing, RPO or IT-services firm) and employer-brand score with review count.
3. Pull its client summary (active clients, engagements, top 3) and client snapshot (top client industries, delivery locations, workloads).
4. Up to 8 clients in our industry.
5. Conflicts: this vendor in each competitor's vendor list (engagements, tier).
6. Its own workforce: leavers and tracked-workforce growth.
7. News in my window: layoffs, mergers, leadership changes (by role only), new delivery centres.

OUTPUT
- Bottom line: 2 sentences: overall rating and the deciding finding.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Scorecard": Check | Finding | Rating. Rows: Scale, Industry fit, Work fit, Delivery footprint, Workforce stability, Employer brand, Conflicts, Risk news.
- "Who they work for": Client | Engagements | Industry. Top 3, then up to 5 in our industry (counts for the top 3 only).
- Gaps: no contract terms, rates, fill rates or quality scores; ask for SLAs.
- Detail: dated news items.

RULES (editable defaults)
- Scale: Green 50+ clients, Amber 10–49, else Red. Industry fit: Green 3+ industry clients, Amber 1–2, else Red. Work fit: Green if our workload is in its top 3, Amber if seen elsewhere, else Red.
- Workforce stability: Red if tracked workforce fell over 5%, Amber if it fell 0–5%, else Green. Employer brand: Red below 5.5, Amber below 6.5, else Green.
- Conflicts: Red if a Strategic Partner to a named competitor, Amber if it serves one, else Green. Risk news: Red for layoffs or a merger touching our workload, Amber for other restructuring or CEO change, else Green.
- Delivery footprint: Green if it delivers from my place, Amber elsewhere in that country, else Red.
- Overall: Red if Conflicts or Risk news is Red, or 2+ Reds; Amber if 1 Red or 2+ Ambers; else Green. Skip "Not in Draup" rows.
- Flag a top client that is the vendor's parent or sister company and leave it out of Scale and Fit.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, workload and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage (profiles tracked vs reported headcount) is under 30% or unknown. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0–10 index from employee reviews: show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase reviews.
- News: state the window. The vendor must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Due diligence on [Vendor] from Draup: active clients and engagements, top clients, clients in [Our industry], delivery hubs, workloads, fit with [Work we'd give them], workforce trend, employer brand, ties to [Competitors], risk news; Green/Amber/Red scorecard with an overall rating.
```

### Follow-ups

- Run the same scorecard for the two other vendors on our shortlist and rank all three.
- Run "Can a vendor staff this role?" for this vendor and our three most-needed roles.
- Show every client in our industry that uses this vendor, with the workloads it delivers to each.
- Draft five reference-check questions based on the Amber and Red rows.

### Tips

- Draup sees the vendor's active client relationships, not its contracts: use the client list to pick reference calls, not to judge contract size.
- Staffing firms often list their own parent group as a top client; the prompt flags this so the scale rating isn't inflated.
- Vetting an IT-services firm for a delivery centre? Add the delivery city to "Work we'd give them" so the footprint check is specific.

## Can a vendor staff this role?

- **id:** `vendors-bench-check`
- **What you get:** A comparison of up to 3 vendors on one role: how many of their tracked people hold that title and where, whether they are hiring for it now, and how big the local talent pool is, so you can test a vendor's staffing claims before signing.
- **Use it when:** Vendors propose to staff a team (e.g. 25 data engineers in Chennai) and you want evidence of real bench depth. Use "Vet a staffing, RPO or IT vendor" for a full due-diligence scorecard, and "Contract or full-time for this role?" when you have not yet decided to use a vendor at all.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Vendors (e.g. relecloudservices.com, alpineservices.com, adatumservices.com); Role (e.g. Data Engineer); Delivery locations (e.g. Chennai, Pune); Headcount needed (e.g. 25); Context (optional) (e.g. start within 8 weeks)

### Detailed prompt

```text
Act as my vendor-capacity analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Vendors: [up to 3 websites, e.g. relecloudservices.com, alpineservices.com, adatumservices.com]
- Role: [one role, e.g. Data Engineer]
- Delivery locations: [1–2 cities, e.g. Chennai, Pune]
- Headcount needed: [e.g. 25]
- Context (optional): [e.g. "start within 8 weeks"]

STEPS
1. Find each vendor by website and use Draup's exact company name (a rebranded firm may sit under its new legal name); a wrong or loose name match: retry once by name, show both and ask me. Resolve the role (say if only a suggested near match) and each city to Draup's names; say which you used.
2. Bench: for each vendor, count Draup-tracked people whose current title contains the role name, by location: top 8 locations plus the count in my delivery locations. If a vendor returns nothing, retry once with the commonest alternative title and say so.
3. Hiring now: pull postings for the role from all vendors in one lookup (last 12 months), then again limited to my delivery locations. Merge a vendor's name variants into it.
4. Market context: for each delivery location, pull Draup's talent size for the role.
5. Optional: if they already supply us, check each one's active engagements with my company (engagement counts, not headcount).

OUTPUT
- Bottom line: 2 sentences: which vendor shows the deepest bench in my locations and the main risk to my timeline.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Bench comparison": Vendor | Tracked people with the title (all locations) | In my locations | Postings for the role (12 months) | In my locations. One row per vendor.
- "Bench rating": one line per vendor: rating, reason, what to ask them.
- "Local market": Location | Talent size (95% range) | Growth/yr (projected).
- Gaps: Draup sees tracked profiles, not payroll, bench availability or rates; ask for bench reports.
- Detail: each vendor's top 8 locations for the title.

RULES (editable defaults)
- Tracked people are a floor, not a headcount: compare vendors with each other; never divide them by headcount or talent size. They match titles containing the role name, while postings use Draup's wider role grouping: never read the two columns as a gap.
- Bench rating, first match wins: no tracked people after the title retry = "Unknown" (never ranked first); Thin = tracked people in my locations below my need (ask, but expect ramp-up hiring); Deep = 3+ times my need; Adequate = the rest. Flag any delivery city where a vendor has fewer tracked people than my need.
- Postings in my locations above my need suggest the vendor would staff me partly by hiring: a timeline risk, not a negative.
- If a location's talent size is under 20 times my need, flag the market itself as tight.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "tracked people, current"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates; merge duplicate company names before counting.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Vendors] on [Role] for [Headcount needed] people in [Delivery locations]: Draup-tracked people holding the title by city, their postings for the role in 12 months, and the local talent pool; rate each vendor's bench.
```

### Follow-ups

- Repeat the check for a second role we need from the same vendors: [Role].
- Which other employers in Chennai post most for this role, so we know who the vendors compete with for people?
- Run "Vet a staffing, RPO or IT vendor" on the vendor with the deepest bench.
- Draft three questions for each vendor's bench review based on these findings.

### Tips

- Use the role title the vendor's people actually carry; for IT-services firms a broader title ("data engineer") usually captures more of the bench than a niche one.
- Compare vendors on the same role and city in one run: the tracked-people counts are only meaningful side by side.
- A vendor posting heavily for the role in your city can be good news (capacity is growing) or a sign it will recruit after you sign; ask which.

## Bill rate versus market pay

- **id:** `vendors-bill-rate-check`
- **What you get:** A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.
- **Use it when:** You review a staffing supplier's rate card, approve an out-of-band rate, or (for agencies) price a new role. Use "Pay range for one role and city" for a full pay benchmark for one role, and "Contract or full-time for this role?" when the question is whether to use contractors at all.
- **Best for:** Workforce Planner & People Analytics, Total Rewards & Compensation, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Roles and bill rates (e.g. Java Developer USD 95/hour; Business Analyst USD 78/hour); Location (e.g. Charlotte); Hours per year (optional) (e.g. 2,080); Context (optional) (e.g. renewing our IT staffing rate card in January)

### Detailed prompt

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

### Quick version

```text
Compare these bill rates with Draup's market base pay in [Location]: [Roles and bill rates]. Annualise each, show median and 10th–90th base pay with confidence, the bill-to-median ratio and a band (Lean, Mid, High). Base pay only.
```

### Follow-ups

- Show the bill rate for each role that would keep the same ratio in Pune.
- Which of these roles has the widest pay range, so the rate matters most for quality?
- Draft a short note to our staffing supplier asking for a cost breakdown on the High-band roles.
- Run "Pay range for one role and city" for the role with the highest ratio.

### Tips

- Agree the hours assumption with your supplier first; a different number of billable hours changes every ratio.
- A rate below top-of-market base pay often explains slow fills better than any recruiting issue.
- Compare ratios across roles in the same city rather than against a universal target; markets and role mixes differ.

## Outsourcing landscape in an industry

- **id:** `vendors-industry-landscape`
- **What you get:** What an industry outsources most, which vendors deliver it (grouped by type, including the leading staffing and RPO firms), which companies outsource most, and who handles one workload you care about at the biggest outsourcers.
- **Use it when:** You set a sourcing strategy, prepare a CHRO or board view on how the industry staffs work, or (for agencies) size a vertical. Use "Compare how peers use vendors" for named peers side by side, "Which vendors a company uses" for one company in depth, and "Shortlist vendors for an RFP" to turn the industry's vendors into a longlist for one workload and city.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Life Sciences); Workload focus (optional) (e.g. Talent Acquisition); Our company (optional) (e.g. northwindhealth.com); Context (optional) (e.g. board asked whether peers outsource recruiting)

### Detailed prompt

```text
Act as my industry sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Life Sciences, Retail, Banking & Financial Services]
- Workload focus (optional): [one Draup workload, e.g. Talent Acquisition; default: the industry's top HR-related workload]
- Our company (optional): [website (yours, or your firm's), e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "board asked whether peers outsource recruiting"]

STEPS
1. Resolve the industry to Draup's industry name and say which you used. If the outsourcing lists come back empty, retry once with the broader parent industry (e.g. a pharmaceutical query may need "Life Sciences") and say so.
2. Workloads: pull the industry's outsourced workloads with their active engagement counts. Keep the top 12, give each one's share of the top-50 total, and note the rank of every HR workload in the list (Talent Acquisition, Workforce Administration & Management, Learning & Development, Payroll, Compensation & Benefits).
3. Vendors: pull the industry's most-engaged vendors (top 50 with engagement counts). Label each by type, inferred from its name: IT services, consulting, marketing agency, staffing or recruitment (including RPO), specialist (e.g. clinical research), business-process or contact centre, facilities, or not a vendor (job boards, the industry's own companies).
4. Outsourcers: pull the companies outsourcing most in the industry (top 50 with engagement counts) and keep the top 10. Flag parent and subsidiary pairs listed separately, and services-arm entries.
5. Workload focus: for the 3 biggest outsourcers, pull their vendors in the focus workload ranked by engagements (up to 10 each): number of vendors, top 3 vendors with counts, typed as in step 3 (an IT or marketing firm here is not an RPO), group brands merged.
6. If I gave our company, pull its total active engagements and place it against the outsourcer list (rank, or "below the top 50"); for a staffing or services firm, use the vendor list.

OUTPUT
- Bottom line: 2 sentences: what this industry relies on vendors for and what that means for how we staff the same work.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "What the industry outsources": Workload | Active engagements | Share of top-50 total. Top 10, then one line with the HR workloads' ranks.
- "Who delivers it": Vendor type | Vendors in the top 50 | Engagements | Leading names. Then one line naming the top 5 staffing or RPO firms with counts; if under 3, add step 5's and say so.
- "Biggest outsourcers": one line: top 10 companies with active engagements (and our position if given).
- "[Workload focus] at the biggest outsourcers": one line per company: vendors, top 3 vendors with counts and types.
- Gaps: no contract values, dates or rates; engagements are active and undated, so no trend. Check analyst reports and your own vendor data.
- Detail: vendors 11–25 with types.

RULES
- Shares are of the top-50 total, not of all outsourcing in the industry: say so.
- Never count marketing, media or creative agencies as staffing firms.
- Name a vendor type "dominant" only if it holds 40% or more of top-50 vendor engagements (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, workload and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Industry lists cover the top 50 entries only and favour the largest outsourcers; flag defunct or implausible entries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Outsourcing landscape for [Industry] from Draup: top outsourced workloads by active engagements, top vendors grouped by type (incl. top 5 staffing or RPO firms), and who handles [Workload focus] at the 3 biggest outsourcers.
```

### Follow-ups

- List every staffing and RPO firm found in this answer, with engagement counts and the companies they serve.
- Repeat the workload-focus step for Learning & Development.
- Run "Compare how peers use vendors" for our company and the three biggest outsourcers.
- Turn this into a five-bullet briefing for our CHRO. Check your Draup licence before publishing Draup data externally.

### Tips

- Industry names must match Draup's list: broad industries ("Life Sciences", "Retail") usually work better than narrow ones.
- Recruiting often ranks surprisingly high in an industry's outsourced work; the HR-workload ranks line is a quick answer to "do peers outsource hiring?".
- Global IT-services firms tend to top every industry's vendor list; the staffing and RPO line is usually the more useful one for HR.

## Find clients for my staffing desk

- **id:** `vendors-agency-prospects`
- **What you get:** A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- **Use it when:** Planning business development for a desk, entering a new market or refreshing a target-account list. Use "How much hiring runs through agencies" to size rival agencies first, "Trigger events that create staffing demand" for prospects with fresh news, and "Client hiring brief for a staffing pitch" once you have picked one prospect.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Roles I place (e.g. Electrical Engineer, Controls Engineer); Market (e.g. Dallas–Fort Worth); Our firm (optional) (e.g. Tailspin Talent Partners); Rival agencies (optional) (e.g. Actalent, Jobot); Context (optional) (e.g. we place contract and permanent engineers)

### Detailed prompt

```text
Act as my staffing-desk business-development analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles I place: [1–3 roles, e.g. Electrical Engineer, Controls Engineer]
- Market: [one metro or country, e.g. Dallas–Fort Worth]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Rival agencies (optional): [e.g. Actalent, Jobot; default: top staffing firms posting for these roles]
- Context (optional): [e.g. "we place contract and permanent engineers"]

STEPS
1. Resolve each role and the market to Draup's names; say which you used.
2. Difficulty: pull Draup's hiring-difficulty score for all roles in the market in one lookup, with its band and top driver.
3. Demand: pull the top 20 employers posting for the roles in the market over the last 12 complete months, excluding job portals and Draup's "Recruitment & Staffing Services" sub-industry, then the same for the 12 months before. Merge legal-entity variants, drop leftover job boards and mark services firms and contract research organisations (they buy differently and may compete with agencies; rank them below equal-priority in-house employers).
4. Rivals: if I named none, take the top 6 staffing firms posting for the same roles and market (staffing sub-industry, minus marketplaces and our firm).
5. Incumbents (check 3 prospects; if you have already made about 12 lookups, check 2): for the top 3 prospects, find each in Draup and check its vendor list filtered to the rival names (one lookup each): rival, engagements, workloads, tier. If none, note its other Talent Acquisition vendors.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 prospects and why now.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Prospect list": Employer | Postings (12 months) | Change vs prior 12 months | Rival agencies supplying them | Priority. Top 10, Hot first.
- "Why these roles sell": one line per role: difficulty score and band, top driver.
- Gaps: no budgets, preferred-supplier lists or rates in Draup.
- Detail: prior-year list, rivals used, prospects 11–20.

RULES (editable defaults)
- Priority, checked in this order, first match wins: Hot = meets all three tests: 20+ postings (or 5%+ of the top-20 total); a change of −5% or better; and High or Very High difficulty for the role it posts most (with 2+ roles this test is "unknown"). Warm = two of the three. Watch = the rest. Missing data, including employers absent from the prior-year list, counts as not met (write "unknown").
- A rival already supplying a prospect means it buys agency help: note "displace or add"; none seen: "possible greenfield: confirm they use agencies".
- Show change only when the employer had 20 or more postings in at least one window; else "too few postings".
- Drop any staffing firm that slipped through and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Prospect list for [Roles I place] in [Market]: top 10 direct employers by postings with growth, Draup difficulty per role, and for the top 3 which of [Rival agencies] already supply them; rank Hot, Warm or Watch.
```

### Follow-ups

- Run "Client hiring brief for a staffing pitch" for the top Hot prospect.
- Extend the incumbent check to prospects 4–8.
- Which of these prospects grew postings fastest for the hardest role? Show their month-by-month postings.
- Draft a 90-word first-touch email to the top prospect's hiring leader using the difficulty and demand figures. Check your Draup licence before publishing Draup data externally.

### Tips

- Rival agencies already supplying a prospect are often a better sign than a blank: the company has budget and process for agency hiring.
- Use Draup's role names for the roles you place; postings with many title variants are grouped under one role, so you don't need to list every title.
- Run it for one market at a time; difficulty scores and rival activity change a lot from city to city.
- Run one role at a time when you want Hot ratings: with several roles, an employer's difficulty can't be tied to one role and shows as unknown.

## Recruiting vendors across my target accounts

- **id:** `vendors-target-benches`
- **What you get:** For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.
- **Use it when:** You have a named account list and want to know where the recruiting bench is open before you plan outreach. Use "Which prospect to pitch first" to rank 2–3 prospects on hiring demand and why-now news, "Client hiring brief for a staffing pitch" for a full evidence pack on one target, and "Staffing suppliers a company uses" for one company's whole staffing supplier base across all work.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Target companies (e.g. treyresearch.net, contosobio.com, northwindpharma.com); Our firm (optional) (e.g. Tailspin Talent Partners); Rivals to watch (optional) (e.g. Cielo, Alexander Mann Solutions); Context (optional) (e.g. we sell project RPO for clinical and manufacturing hiring)

### Detailed prompt

```text
Act as my RPO and staffing account strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target companies: [up to 5 websites, e.g. treyresearch.net, contosobio.com, northwindpharma.com]
- Our firm (optional): [e.g. Tailspin Talent Partners — skip if you ran the start-here prompt]
- Rivals to watch (optional): [up to 3 RPO or staffing firms, e.g. Cielo, Alexander Mann Solutions]
- Context (optional): [e.g. "we sell project RPO for clinical and manufacturing hiring"]

STEPS (first pass: 5 companies, about 10 lookups; then offer more)
1. Find each company by website and check it is the parent I meant, not a subsidiary or similar-sounding company Draup suggests (if wrong, retry once by name, show both and ask me).
2. For each company, pull its vendors with active Talent Acquisition engagements, largest first (up to 25; if rows come back alphabetical, sort them yourself), plus the total vendor count. One lookup per company.
3. Type each vendor from its name (inferred): RPO, recruitment or staffing firm (the "recruiting vendors" below), IT services, consulting, marketing agency, or not a vendor (own units, job boards); list non-recruiting types in Detail.
4. For each company, from its recruiting vendors: count; engagements summed; the largest vendor with engagements, share and tier; how many have only 1–2 engagements; any RPO-scale partner (tiered Strategic Partner or 10+ engagements); any RPO provider below that scale; any recently formed partnership Draup flags.
5. If I named our firm or rivals, say per company whether they appear (engagements, tier); beyond the 25 rows pulled, write "not in the top 25".
6. Label each company (rules below) and rank: Consolidation, In-house, Mixed bench, Incumbent, Too thin (editable order); within a label, more recruiting vendors first.

OUTPUT
- Bottom line: 2 sentences: which targets have the most open recruiting bench, which are held by an incumbent, and the one to approach first.
- Recommended next step: one action (who, what, by when) and the data point behind it. Name a function to approach, never a person.
- "Recruiting benches": Company | Recruiting vendors (engagements) | Largest vendor (share, tier) | RPO-scale partner | Label. One row per company, ranked.
- "Pitch line per target": one line each: the label's angle with one number and its window.
- "Our firm and rivals" (only if named): one line per company.
- Gaps: Draup sees active engagements, not contracts, spend, renewal dates or preferred-supplier lists; engagements are undated, so there is no trend.
- Detail: each company's top 8 recruiting vendors with engagements and tier; other vendor types that appeared under Talent Acquisition.

RULES (editable defaults)
- Label, checked in this order, first match wins: under 3 recruiting engagements "Too thin to classify"; an RPO-scale partner present "Incumbent" (pitch a complement or prepare for its renewal); 8+ recruiting vendors with most on 1–2 engagements "Consolidation"; under 8 recruiting vendors "In-house" (recruits mostly itself: pitch a project or a niche desk); otherwise "Mixed bench".
- An RPO provider below RPO scale is a foothold, not an incumbent: name it in the pitch line; a recently formed partnership is a live competitive threat.
- Shares are of recruiting engagements found at that company, not of its hiring or headcount: say so. Never compare engagement counts with job postings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and firm I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Target companies] (up to 5), from Draup's recruiting-vendor data: vendor count, largest vendor and share, RPO-scale incumbent, whether [Our firm] or [Rivals to watch] appear, and a Consolidation, In-house, Incumbent or Mixed label; rank as a pitch list.
```

### Follow-ups

- Run "Client hiring brief for a staffing pitch" for the top-ranked target.
- Repeat this for five more targets in the same industry and merge the ranking.
- For the Incumbent targets, show which workloads beyond recruiting the incumbent also holds.
- Draft a two-line opening for each target built on its pitch line. Check your Draup licence before publishing Draup data externally.

### Tips

- A long list of recruiting vendors with one or two engagements each is often the clearest consolidation opening; lead with the count.
- IT-services and marketing firms sometimes appear under recruiting work; the typing step keeps them out of the counts, so check Detail before quoting a number.
- A newly formed partnership with an RPO provider is often the sign of a live tender; move fast or plan for the next cycle.

## Clients of a rival staffing firm

- **id:** `vendors-rival-clients`
- **What you get:** A displacement list built from one rival staffing or RPO firm: its client base and engagements, the companies in your industry that use it, how deep it sits at the top 4 (engagements, workloads, tier) and the opening at each.
- **Use it when:** You plan a competitive campaign against one rival agency or RPO, or want to know where a rival is strong before a pitch. Use "How much hiring runs through agencies" to see which rival agencies post most in a job market, "Vet a staffing, RPO or IT vendor" for an employer's due-diligence view of one vendor, and "Recruiting vendors across my target accounts" to start from your own account list instead of the rival's.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Rival firm (e.g. contosostaffing.com); Our industry focus (e.g. Life Sciences); Our firm (optional) (e.g. Tailspin Talent Partners); Context (optional) (e.g. planning a displacement campaign next quarter)

### Detailed prompt

```text
Act as my competitive-intelligence analyst at a staffing and RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival firm: [website, e.g. contosostaffing.com]
- Our industry focus: [e.g. Life Sciences — skip if you ran the start-here prompt]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "planning a displacement campaign next quarter"]

STEPS (about 9 lookups)
1. Find the rival by website: the operating firm, not its parent group or a sister brand (if wrong, retry once by name, show both and ask me). Resolve our industry to Draup's industry name; say which names you used.
2. Client summary: the rival's active clients, active engagements and its top 3 clients with engagement counts.
3. Client snapshot: its top 3 client industries, delivery locations and workloads. If this comes back empty, Draup may not class the firm as a service provider: say so and continue.
4. Clients in our industry: companies in our industry that list the rival as a service provider, largest by reported headcount first, up to 8 (one lookup). If fewer than 3 come back, repeat without the industry filter and say so.
5. For the top 4 clients from step 4, check the rival in each one's vendor list (one lookup each, also searching for our firm by name if I gave one): engagements, workloads, delivery locations, tier.
6. Give each checked client an Opening with the rules below.

OUTPUT
- Bottom line: 2 sentences: how big the rival's client base is in our industry, where it is weakest, and the client to target first.
- Recommended next step: one action (who, what, by when) and the data point behind it. Name a function to approach, never a person.
- "Displacement list": Client | Rival engagements | Workloads (top 3) | Tier | Opening. Up to 8 rows: the 4 checked first, the rest marked "not checked".
- "Rival at a glance": one line each: active clients and engagements; top client industries; delivery locations; workloads.
- Gaps: Draup sees active engagements, not contract values, renewal dates, rates or satisfaction; engagements are undated, so there is no trend.
- Detail: the rival's top 3 clients overall; clients outside our industry if step 4 fell back.

RULES (editable defaults)
- Opening, checked in this order, first match wins: our firm also in the client's vendor list "Already there: expand"; rival not found in the vendor list "Directory link only: confirm"; tiered Strategic Partner or 10+ engagements "Entrenched: pitch work it doesn't cover"; 1–2 engagements in one workload "Foothold: compete head-on"; otherwise "Contested: pitch the workloads it doesn't hold".
- A top client that shares the rival's name, or is its parent, partner or sister company, is not a market client: flag it and leave it out of the Bottom line.
- Clients found through the directory carry no engagement count: order them by reported headcount and say so; never rank them by engagements until step 5 checks them.
- Reported headcount describes the client company, not the rival's placements; never present it as the rival's share.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and industry I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Clients of [Rival firm] from Draup: active clients and engagements, top client industries and workloads, up to 8 clients in [Our industry focus], and for the top 4 its engagements, workloads and tier, each with an Opening label.
```

### Follow-ups

- Run "Recruiting vendors across my target accounts" for the four checked clients to see who else holds their recruiting work.
- Repeat this for our second-biggest rival and show clients both rivals serve.
- Show the rival's clients in our industry beyond the first 8, largest first.
- Turn the displacement list into a one-page campaign brief for our sales team.

### Tips

- A rival with many clients but one or two engagements at each is usually easier to displace than one with a few deep, Strategic Partner relationships.
- Staffing groups often list their parent or a name-alike company as a top client; the prompt flags it so the client base isn't overstated.
- Directory links without engagement detail can be stale; confirm the relationship before naming it in a pitch.

## How much contract labour a company uses

- **id:** `vendors-contract-footprint`
- **What you get:** Evidence of one company's contingent-labour use: its postings split by work type, contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict, optionally against a peer.
- **Use it when:** Before pitching contract staffing or a managed-service programme to a company (agencies), or when benchmarking your own or a peer's contractor use (employers). Use "Contract, part-time and remote mix" for one role's work-type split across markets, "Staffing suppliers a company uses" for the full list of staffing firms at one company, and "Contract or full-time for this role?" to decide how to hire for a role.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Company (e.g. cohobio.com); Peer for comparison (optional) (e.g. treyresearch.net); Context (optional) (e.g. we sell temporary lab and quality staff)

### Detailed prompt

```text
Act as my contingent-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. cohobio.com; your own company works too, e.g. northwindhealth.com]
- Peer for comparison (optional): [one website, e.g. treyresearch.net]
- Context (optional): [e.g. "we sell temporary lab and quality staff"]

STEPS (about 8 lookups; 9 with a peer)
1. Find the company (and peer) by website and check each is the company I meant (wrong or suggested near match: retry once by name, show both and ask me).
2. Work types: split its job postings for the last 12 months into full-time, contract, temporary, part-time, intern, freelance and unstated. If I gave a peer, do the same for the peer.
3. Contract titles: its top 10 posting titles tagged contract or temporary (one lookup). Say whether they read like contract work or like permanent roles mis-tagged.
4. Temp-titled roles: its top 10 posting titles containing "temp", "temporary", "interim", "fixed term" or "seasonal" (one lookup). Drop titles where the word describes the job's subject (e.g. contract strategy, contractor safety) and merge level variants.
5. Vendor footprint: from its directory profile, total active vendor engagements and the top contingent-workforce providers Draup lists.
6. Recruiting vendors: its vendors with active Talent Acquisition engagements, largest first (up to 25; sort yourself if rows come back alphabetical): count, top 5 with engagements and tier.
7. Give the verdict with the rules below, against the peer if given.

OUTPUT
- Bottom line: 2 sentences: how much contingent hiring Draup can see at this company and what it means for my plan or pitch.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Work-type mix": Work type | Postings (last 12 months) | Share of all postings | Peer share (if given). Unstated as its own row.
- "Contingent signals": one line each: explicitly contract or temporary share; top contract titles and whether they look genuine; temp-titled roles (distinct titles, postings); total active vendor engagements; top contingent providers; recruiting vendors (count, top 3).
- Gaps: no contractor headcount, spend, bill rates or managed-service set-up in Draup; check your vendor-management system or ask the client.
- Detail: top 10 contract-tagged titles; temp-titled roles kept and dropped; top 5 recruiting vendors with engagements and tier.

RULES (editable defaults)
- Shares are of all postings, unstated included, so they are a floor: write "at least X% explicitly contract or temporary". Also give the share among postings with a stated type, labelled as such.
- Verdict, checked in this order, first match wins: unstated work type over 90% of postings "Too little tagged to judge"; contract-plus-temporary share 10%+ and the contract titles look genuine "Heavy contingent hiring"; share 3%+ or 5+ distinct temp-titled roles "Some contingent hiring"; otherwise "Little visible contingent hiring". If a peer was given, say whether the company sits above or below it, using percentage-point gaps.
- If most top contract titles read like permanent roles, the tag is unreliable: say so and drop one verdict level.
- Draup's contingent-workforce size is modelled from engagement counts: show engagements, never the size as a headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Company job postings carry no pay. Treat work-type shares as "at least X% explicitly" when many postings leave the type unstated.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
How much contract labour does [Company] use? From Draup: postings by work type (last 12 months), contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict against [Peer for comparison].
```

### Follow-ups

- Run "Staffing suppliers a company uses" for this company to see which staffing firms supply it.
- Show the temp-titled roles by city, with postings for each.
- Repeat the work-type split for the company's two closest competitors and rank all three.
- Draft a 100-word note to the company's operations leader on how we could cover its temporary roles. Check your Draup licence before publishing Draup data externally.

### Tips

- Many postings leave the work type unstated, so a low contract share is a floor, not proof the company avoids contractors.
- Temp-titled roles in quality, lab or payroll teams are often the most concrete evidence of contingent demand; quote the titles, not just the share.
- Companies that run contractors through a managed-service provider often post few contract roles themselves; check the vendor footprint before calling them a non-user.

## Agency or direct for this role?

- **id:** `vendors-agency-or-direct`
- **What you get:** A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.
- **Use it when:** A hiring manager asks for an agency, at quarterly agency-budget planning, or when a req has stalled. Use "How much hiring runs through agencies" to compare agency share across several roles or markets without a call per req, "Contract or full-time for this role?" when the question is contract versus permanent, and "Price a hard-to-fill search" if you are the agency setting terms with a client.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Reqs (e.g. Site Reliability Engineer, senior individual contributor, 2 openings; Payroll Analyst, individual contributor, 1; Director of Engineering, director, 1); Place (e.g. Atlanta); Agency fee (e.g. 20% of first-year base); Retained fee (optional) (e.g. 30%); Days open (optional) (e.g. Site Reliability Engineer 75 days); Context (optional) (e.g. agency budget cut next year)

### Detailed prompt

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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and unit on every number (e.g. "median annual base pay, USD"). Never fill gaps from memory or outside sources.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers; one location at a time.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range, confidence and salaries. Under 30 salaries is indicative only; Low confidence or a 10th or median matching the 90th is a placeholder. Base pay only: not bonus, equity or total compensation.
- Postings cover about the last 12 months; leave out job boards and aggregators, flag staffing firms, merge duplicate names.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Direct, Agency or Retained for each of [Reqs] in [Place]? Use Draup's 0–10 difficulty, talent pool, staffing firms' share of postings (last 12 months) and base pay; show the fee at [Agency fee] on median and 90th-percentile base.
```

### Follow-ups

- Re-run with our agency fee at [18%] and show the change in total fees.
- For the reqs called Agency, which staffing firms post most for them in [Place], and how has their activity changed year on year?
- Draft a short note to the hiring manager explaining why this req goes direct first, using two numbers from this answer.
- Which nearby cities would make the Agency reqs easier to fill directly? Check difficulty one city at a time.
- Run the same call for our remaining reqs: [Role 4], [Role 5], [Role 6].

### Tips

- Fill in days open: a req stuck for two months or more often justifies agency help even when the market score is only High.
- A high agency share on an easy role usually reflects market habit; those reqs are often the quickest place to cut agency spend.
- Agree with finance whether agency fees are charged on base or on first-year total pay; Draup's figures are base pay only.
- When a title maps to a nearest Draup role, check where that role's postings come from; a mortgage title mapped to a general underwriting role can mostly reflect insurers.

## Contract rate card for a bid

- **id:** `vendors-rate-card`
- **What you get:** A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.
- **Use it when:** You're a staffing, RPO or managed-service firm pricing a multi-role bid, or an employer building a should-cost card before a supplier renewal. Use "Contract rates for a role" to see where posted contract rates sit for one role, "Quote a placement fee from market pay" for permanent placements, and "Bill rate versus market pay" to test rates you already have.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Business Analyst, Java Developer, Data Engineer, DevOps Engineer, Scrum Master, Cloud Architect); Place (e.g. Toronto); Rate unit and hours (e.g. hourly at 1,950 hours a year); Levels (optional) (e.g. Junior 0–2 years, Mid (all experience), Senior 7–12 years); Multipliers (optional) (e.g. 1.3 / 1.55 / 1.8); Bid currency (optional) (e.g. USD); Context (optional) (e.g. bank renewal, about 40 contractors)

### Detailed prompt

```text
Act as my contract-rate pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 10, e.g. Business Analyst, Java Developer, Data Engineer, DevOps Engineer, Scrum Master, Cloud Architect]
- Place: [one city or country, e.g. Toronto]
- Rate unit and hours: [e.g. hourly at 1,950 hours a year; default 2,080 hours, or 220 days if daily]
- Levels (optional): [up to 3 bands, e.g. Junior 0–2 years, Mid (all experience), Senior 7–12 years]
- Multipliers (optional): [floor, target, ceiling; default 1.3 / 1.55 / 1.8]
- Bid currency (optional): [e.g. USD; default local]
- Context (optional): [e.g. "bank renewal, about 40 contractors"]

STEPS
1. Resolve each role and the place to Draup's exact names. Not a Draup role: use the nearest role and say so; flag suggested near matches. Over 10: price 10, offer more.
2. One lookup for all roles in the place: median, 10th and 90th percentiles, confidence, salaries counted, exchange rate, date updated.
3. If I gave Levels: one lookup per band, all roles together, for Draup's modelled median (an all-experience band uses step 2). First match wins: role missing = "no level figure" (blank cell; price at Mid); junior figure at, within 1% of, or below the 10th = "floored", use the 10th; senior figure below the all-experience median = "flat", use that median; senior figure above the all-experience 90th, or experience coverage a quarter or less = keep, mark "check".
4. Pay basis = annual base ÷ billable hours (or days), labelled "employee base per hour", never "contractor pay rate".
5. Bill rates = pay basis × each multiplier, rounded to whole currency units (editable default); convert to the bid currency at Draup's exchange rate if asked.
6. Flag, first match wins: "Price manually" = Low confidence, 10th equal to the 90th, under 30 salaries, or the same median as two or more other roles; "Directional" = 30–99 salaries; "Solid" = 100+.
7. If the 90th percentile exceeds 1.8 × the 10th (editable default), add "wide range: price by level".

OUTPUT
- Bottom line: 2 sentences: the card's target-rate range and the roles to price with care.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rate card": Role | Pay basis per hour (or day) | Target bill rate | Floor–Ceiling | Flag. Sorted by target; "Price manually" rows last, without bill rates.
- "Target by level" (if Levels given; roles with a level figure): Role | Junior | Mid | Senior, noting "no level figure", "floored", "flat" or "check".
- "Notes for the bid": 2–3 bullets: what the multiplier covers (contractor premium, employer costs, overhead, margin; not split in Draup), wide-range roles, hours.
- Gaps: Draup has no bill rates, contractor pay rates, margins or statutory costs; check current rate cards.
- Detail: annual median, 10th–90th, confidence, salaries, date updated, USD; hours and multipliers.

RULES
- Multipliers are your commercial choice (editable defaults); 1.3–1.8 sits inside the Mid band of "Bill rate versus market pay". Never call the gap between pay basis and bill rate a margin.
- One place per card; for a multi-city bid, run one card per place and compare in USD.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the unit on every number (e.g. "target bill rate, CAD per hour"). Never fill gaps from memory or outside sources.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range or salary count of its own; don't pair it with the all-experience range.
- Show the salaries behind each figure; under 30 is indicative only. Identical medians across roles, a 10th equal to the 90th, or Low confidence mark a placeholder: never rank on it.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Contract rate card for up to 10 [Roles] in [Place]: Draup's market base pay per [Rate unit and hours], floor, target and ceiling bill rates at [Multipliers], rates by [Levels] if given, thin-data roles flagged. Base pay only.
```

### Follow-ups

- Re-run the card with multipliers of [1.4 / 1.6 / 1.9] and show how the target column moves.
- Build the same card for our other delivery cities, such as [Montreal], one card per place, and show each role's target rate in USD with the gap to the cheapest site.
- Run "Contract rates for a role" for the role with the widest pay range to see where posted contract rates sit.
- Turn the card into a client-ready rate schedule with a short assumptions note. Check your Draup licence before publishing Draup data externally.
- For the roles flagged "Price manually", suggest the nearest Draup roles with solid pay data.

### Tips

- Agree billable hours with the client before you price; a different number of hours changes every rate on the card.
- Bid by level when a role's pay range is wide; a single blended rate can win the bid and lose money on senior placements.
- A floor for roles you must win and a ceiling for scarce skills often fits a real bid better than one multiplier for every role.

## Which staffing suppliers to keep

- **id:** `vendors-supplier-keep`
- **What you get:** A Keep, Consolidate, Exit-candidate or Review call for each staffing supplier on your list, based on its work at your company, at two peers and its agency postings in your main role–market pairs.
- **Use it when:** Before a supplier rationalisation, a managed-service renewal or a preferred-supplier list refresh, when you already know which firms you use. Use "Staffing suppliers a company uses" to discover a company's staffing firms from scratch, "Vet a staffing, RPO or IT vendor" to check one firm in depth, and "How much hiring runs through agencies" for the agency share of a job market rather than supplier calls.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. woodgrovebank.com); Our suppliers (e.g. Tailspin Talent, Kforce, Insight Global, Robert Half, TEKsystems); Peers (e.g. margiesbank.com, northwindpay.com); Main role–market pairs (e.g. Business Analyst in Pittsburgh; Registered Nurse in Houston); Context (optional) (e.g. cutting from 8 suppliers to 4 at the managed-service renewal)

### Detailed prompt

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

### Quick version

```text
For each firm in [Our suppliers], show Draup engagements at [Our company] and at [Peers], and its agency postings for [Main role–market pairs] (last 12 months vs prior 12), then call it Keep, Consolidate, Exit candidate or Review.
```

### Follow-ups

- Show the switch candidates in more detail: agencies posting most in our pairs that already serve a peer, with their engagements and tiers.
- Run "Vet a staffing, RPO or IT vendor" on the supplier we plan to consolidate onto.
- Repeat the market footprint for two more role–market pairs and update the calls.
- Which managed-service or vendor-management providers run contingent programmes at our peers? Pull their vendors in Workforce Administration & Management work.
- Turn the calls into a one-page note for our procurement and HR leads.

### Tips

- Paste your supplier names as you know them; big groups often appear in Draup under a legal or brand name, and the prompt finds it for you.
- A supplier with few Draup engagements can still be your largest by spend; treat Exit candidate as a question for your own records, not a decision.
- Pick the pairs where you spend most on agencies; market footprint in a pair you rarely staff tells you little.

## Risk sweep across my suppliers

- **id:** `vendors-supplier-risk-sweep`
- **What you get:** A Red, Amber or Green row for each of up to five staffing or IT suppliers from recent news and workforce trends, with your engagements alongside and what changed since your last sweep.
- **Use it when:** Monthly or before a risk committee, to watch several suppliers at once. Use "Vendor dependency and exit risk" when one workload leans on one vendor and you need replacement options, "Vet a staffing, RPO or IT vendor" for a full scorecard on one firm, and "Talent news on one company" for a broad news digest on any single company.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Suppliers (e.g. adatumstaffing.com, fabrikamstaffing.com, litwarestaffing.com, northwindstaffing.com, contososervices.com); Our company (optional) (e.g. northwindhealth.com); Delivery city (optional) (e.g. Hyderabad); News window (optional) (e.g. 90 days); Last sweep (optional) (e.g. last month's supplier risk table); Context (optional) (e.g. monthly report to the third-party risk committee)

### Detailed prompt

```text
Act as my third-party risk monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Suppliers: [up to 5 staffing, RPO or IT-services firms, websites or names, e.g. adatumstaffing.com, fabrikamstaffing.com, litwarestaffing.com, northwindstaffing.com, contososervices.com]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt; adds our engagements with each supplier]
- Delivery city (optional): [e.g. Hyderabad; narrows the workforce check]
- News window (optional): [default 90 days; up to 365]
- Last sweep (optional): [paste last month's table to show only what changed]
- Context (optional): [e.g. "monthly report to the third-party risk committee"]

STEPS
1. Find each supplier by website or name: the operating firm, not its parent group, a sister brand or a client. Flag suggested near matches and ask me if unsure. Find our company the same way and resolve the city.
2. News, all suppliers in one lookup, in my window: a short, general question about workforce changes, layoffs, acquisitions and leadership, limited to these firms. Empty: retry once with a shorter question. If one firm fills over half of the 20 items, run once more without it.
3. Keep only items where the supplier is the actor and sort them: layoffs or exit programmes; mergers, acquisitions or unit sales; leadership changes (by role only); delivery-centre openings or closures; client wins or losses that move work. Drop surveys, awards and the firm's own market reports, whatever their tag.
4. Workforce trend per supplier: tracked-workforce change over the 12 months ending about 3 months ago, in the delivery city if given (else company-wide; say so).
5. If I gave our company: one lookup for our engagements with all suppliers, using the names exactly as Draup lists them: engagements, top workloads, tier.
6. Rate each; name the deciding item.

OUTPUT
- Bottom line: 2 sentences: who needs attention and why.
- Recommended next step: one action (who, what, by when) and the item behind it.
- "Supplier risk": Supplier | Our engagements | Key news (window) | Workforce change, 12 months | Rating. Red first, then Amber, Green, Not rated.
- "What changed" (if I pasted a last sweep): new, worsened and eased items.
- Gaps: no financial health, credit ratings, contract terms, service levels or sanctions screening in Draup; check your third-party risk platform.
- Detail: dated news items per supplier, with source.

RULES (editable defaults)
- Rating, first match wins: Red = layoffs, an exit programme, a merger or a unit sale touching the work we buy or the delivery city, or tracked workforce down over 5%; Amber = other layoffs or restructuring, a CEO or delivery-head change, a delivery-centre closure elsewhere, or workforce down 0–5%; Not rated = no kept news items and no workforce figure; Green = everything else.
- A workforce change under 30 people either way is "flat" and drives nothing.
- No kept items means "nothing in Draup this window", never "no risk".
- Rate what happened, not how many stories there are.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if tracked-workforce coverage is under 30%. No percentages on fewer than 30 moves.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Sweep [Suppliers] (up to 5) in Draup for the last [90] days: layoffs, mergers, leadership changes by role, delivery-centre moves, plus 12-month workforce change and our engagements at [Our company]; rate each Red, Amber or Green.
```

### Follow-ups

- Run "Vendor dependency and exit risk" for the workload we buy from the Red supplier.
- Show the Red supplier's tracked-workforce trend month by month for the last 12 months.
- Repeat the sweep for our next five suppliers.
- Turn this into a one-paragraph update for our third-party risk committee.

### Tips

- Keep last month's table and paste it in next time; the changes are usually what a risk committee wants to see.
- A staffing firm's tracked workforce may include people on client assignments, so read its trend as direction, not precision.
- Sweep your largest suppliers by spend first; five at a time keeps the news list from being crowded out by one big firm.

## Scope an RPO bid for a prospect

- **id:** `vendors-rpo-scope`
- **What you get:** An evidence-based scope for an RPO bid: the prospect's postings by function, monthly peaks, main hiring metros and hiring difficulty, turned into estimated hires, average and peak recruiter headcount and, if you give a price, a low, expected and high annual value.
- **Use it when:** A prospect invites an RPO proposal or you are sizing a full or project RPO pitch before pricing it. Use "Client hiring brief for a staffing pitch" first to judge fit, incumbents and the pitch angle, "When a client's hiring peaks" for a 24-month calendar of a few roles, and "Recruiter capacity for our hiring plan" when the client has given you its own hiring plan.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Prospect (e.g. margieshealth.com); Scope (e.g. full RPO, or project RPO for Healthcare Operations and IT); Market (optional) (e.g. United States of America); Hires per posting (e.g. 0.8 (editable default)); Hires per recruiter per year (e.g. Low 150, Moderate 100, High 70, Very High 40); Pricing model (optional) (e.g. USD 4,000 per hire); Context (optional) (e.g. RFP due in 3 weeks)

### Detailed prompt

```text
Act as my RPO solutions analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Prospect: [website, e.g. margieshealth.com]
- Scope: [full RPO (all hiring) or project RPO for named functions, e.g. "Healthcare Operations and IT"]
- Market (optional): [a country or metro, e.g. United States of America; default all; states are not supported]
- Hires per posting: [default 0.8 (editable default), or your own ratio]
- Hires per recruiter per year: [Low 150, Moderate 100, High 70, Very High 40 by difficulty band (editable defaults)]
- Pricing model (optional): [e.g. "USD 4,000 per hire"]
- Context (optional): [e.g. "RFP due in 3 weeks"]

STEPS (about 12 lookups)
1. Find the prospect by website. If it returns a subsidiary, another organisation or a loose name match, retry once by name, show both and ask me.
2. Volume: postings, last 12 months, and metro count in my market.
3. Monthly postings, the complete months Draup returns (usually 11) in date order (drop partial edge months): average, busiest and quietest month, peak-to-average ratio.
4. Mix: postings by business function, top 6, with shares and monthly counts. Postings outside the top 6 (smaller functions or no tag) are one remainder; never spread them across functions. Project RPO: keep my named functions only.
5. In the largest in-scope function, the 12 most-posted titles: merge grade variants (I, II, senior), map each to the nearest Draup role; say which had none.
6. Where: the prospect's key locations, all functions, up to 80 rows; keep that function's rows in my market and re-rank them by postings (the list sorts by site workforce, so busy metros with newly opened sites come last); top 5 with tags.
7. Difficulty: in the top 2 metros, one lookup per metro for up to 5 mapped roles: score and band; no score = "unknown".
8. Estimated hires per function = postings × Hires per posting.
9. Recruiters per function = estimated hires ÷ the yearly throughput for the band of its most-posted mapped role in its top metro (no score: High, marked "assumed"). Peak recruiters = recruiters × peak-to-average ratio. Round up to the nearest 0.5.
10. If I gave a Pricing model: annual value at the estimated hires, with low and high cases at 0.75x and 1.25x my Hires per posting (editable defaults).

OUTPUT
- Bottom line: 2 sentences: estimated hires and recruiters (average and peak) and what that means for the bid.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Scope at a glance" (up to 6 rows): Function | Postings, last 12 months (share) | Estimated hires | Band (role used) | Recruiters (average; peak).
- Table "Where the work is": Metro | Postings, last 12 months | Site tag.
- "Delivery notes": 3 bullets: peak months; the hardest role and its top driver; the remainder share.
- "Price check" (if given): low, expected and high annual value.
- Gaps: postings are ads, not hires; Draup has no requisitions, internal moves, agency spend, time-to-fill or client recruiter headcount. Confirm volumes before pricing.
- Detail: monthly series, mapped titles, scores per metro, formulas.

RULES
- Label every hires, recruiter and value figure "estimate" and show the inputs beside it.
- A month above twice the average is a burst: rule out a repost wave before it sets the peak.
- Never compare difficulty across metros; name functions and titles, never people.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number; never fill gaps from memory or outside sources.
- Site figures are Draup-tracked site workforce, not official headcount; company postings carry no pay.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time; scores within 0.3 points are a tie.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Scope an RPO bid for [Prospect], [Scope]: postings by function, monthly peak, top metros and difficulty, turned into estimated hires and recruiters (average and peak) at [Hires per posting], priced at [Pricing model].
```

### Follow-ups

- Rerun the scope for project RPO covering only the two largest functions.
- Show the peak months for the three most-posted titles so we can plan a ramp-up team.
- Which recruiting vendors does this prospect already use, and how fragmented is the bench?
- Turn this scope into a one-page proposal section with the assumptions stated. Check your Draup licence before publishing Draup data externally.
- Price the same volume at a management fee plus a lower per-hire fee and compare the totals.

### Tips

- Agree the hires-per-posting ratio with the client early: evergreen and multi-opening postings in high-volume care and retail roles can push it above 1.
- Large health systems and retailers often post under many legal entities; check the parent and its units before sizing.
- Bid the peak, staff the average: the peak-to-average ratio often decides the size of the flex team.
- Treat the remainder share (smaller functions and untagged postings) as volume to clarify in discovery, not free upside.

## Desks a rival agency is growing

- **id:** `vendors-rival-agency-desks`
- **What you get:** For one rival staffing firm in one country, which desks (finance, technology, nursing, office and more) and which of up to 3 metros its postings are growing or shrinking in over a year, whether it is hiring its own recruiters and sales staff, and where that collides with your desks.
- **Use it when:** Quarterly desk reviews, budget season, or when a rival seems to be moving into your market. Use "Clients of a rival staffing firm" for the rival's client base, "How much hiring runs through agencies" to rank every agency in one job market, and "Which roles should our desk specialise in?" to choose your own niche.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Rival firm (e.g. litwarestaffing.com); Country (e.g. Canada); Metros to check (e.g. Toronto, Calgary, Vancouver); Our desks (optional) (e.g. finance and accounting, IT contract, nursing); Our firm (optional) (e.g. Tailspin Talent Partners); Context (optional) (e.g. budget planning)

### Detailed prompt

```text
Act as my competitive-intelligence analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival firm: [website, e.g. litwarestaffing.com]
- Country: [one, e.g. Canada]
- Metros to check: [up to 3 in that country, e.g. Toronto, Calgary, Vancouver]
- Our desks (optional): [e.g. finance and accounting, IT contract, nursing — skip if you ran the start-here prompt]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "budget planning"]

STEPS (about 14 lookups with 3 metros)
1. Find the rival by website: the operating staffing firm, not its parent group or a sister brand (if Draup holds only the group, use it and say so). If it is not the firm I meant, retry once by name, show both and ask me. Resolve the country and metros to Draup's exact names; say which names you used.
2. Windows: Recent = the latest 6 complete months; Year-ago = the same 6 months a year earlier. Print both.
3. Size: the rival's postings in Country in each window (sum the industry breakdown, unassigned included). Growth % = Recent ÷ Year-ago − 1.
4. Desk mix: the rival's top 25 posting titles in Country, each window; merge variants. Group them into desks: finance and accounting; technology; nursing and healthcare; office; industrial; other. Per desk: postings in the top 25 (a floor) and the change. A title in only one window's list is below that list's cut-off in the other, not zero; a desk whose change rests mostly on such titles is Unclear. Leave out own-staff titles (step 6).
5. Metros: for each metro, the rival's postings in each window (one lookup per metro per window). Show each metro's share of the country total and the change in share, in points.
6. Own-team build: in the Recent window, the rival's titles containing recruiting manager, talent solutions, account executive, business development, branch or division manager, or the rival's or its sister brands' names. Count only clearly internal titles; plain "recruiter" or "HR recruiter" may be client orders: list them separately as "ambiguous".
7. Verdicts, first match wins (editable defaults). Desks and metros: Too small = under 30 postings in both windows; Unclear (desks, step 4); Growing = +15% or more; Shrinking = −15% or worse; Steady = the rest. Metro "Expanding here" = Growing and growth at least 10 points above the country's growth.
8. Compare with Our desks (if given): where a Growing rival desk overlaps one of ours, flag "Head-on"; where the rival is Shrinking, flag "Opening".

OUTPUT
- Bottom line: 2 sentences: where the rival is pushing hardest (desk and metro) and what it means for our desks.
- Recommended next step: one action (who, what, by when) and the figure behind it.
- "Desk moves": Desk | Postings in top 25, Year-ago | Recent | Change | Verdict (Head-on / Opening). Sort: Growing first.
- "Metro moves": Metro | Postings Year-ago | Recent | Share of country (change, points) | Verdict.
- Own-team build: counts of clearly internal titles, plus the ambiguous count and one line of meaning.
- Gaps: postings mix client orders and the rival's own hiring; Draup has no placements, revenue or fill rates.
- Detail: both top-25 title lists with desk labels, totals, windows.

RULES
- Never name or contact individuals at the rival; functions only.
- Desk figures are top-25 floors: never call them totals or divide them by the country total.
- Check your Draup licence before using Draup figures in client-facing material.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings: growth comes from two explicit windows; leave out the partial current month; merge duplicate titles before ranking.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For rival agency [Rival firm] in [Country], compare postings (last 6 months vs a year earlier) by desk and in [Metros to check], flag its own recruiter hiring, and mark Head-on or Opening against our [Our desks].
```

### Follow-ups

- Run the same review for a second rival in the same country and show both side by side.
- For the Head-on desk in the Expanding metro, run "Who is hiring this role most" so we can call those employers first.
- Run "Clients of a rival staffing firm" for this rival and mark which clients sit in its Expanding metro.
- Turn this into three talking points for our desk leads' next meeting.

### Tips

- A staffing firm's postings are mostly client orders, so a growing desk usually means growing client demand, not just marketing.
- Hiring of recruiting managers or account executives in a metro often comes before a push for clients there.
- Compare rivals over the same windows each quarter; one quarter of change is a signal, two is a trend.
- Group brands can post under several names; check sister brands separately if the totals look small.
