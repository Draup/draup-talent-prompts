[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Vendor dependency and exit risk

> **A concentration-risk view of one outsourced workload at your company: how much rests on one vendor, that vendor's workforce trend and risk news, which other vendors already deliver the same work from the same city at peers, and an overall Red, Amber or Green rating.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A board, regulator or risk team asks about third-party concentration, before renewing a dominant vendor, or when a vendor shows signs of trouble. Use "Vet a staffing, RPO or IT vendor" for a full scorecard on one vendor, "Shortlist vendors for an RFP" to build a longlist from scratch, and "Which vendors a company uses" for the whole vendor map. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Vendors & contingent, Talent flow, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Workload]` | Software Testing |
| `[Delivery city]` | Optional: Hyderabad |
| `[Peers]` | tailspinbio.com, proselabs.com |
| `[Context]` | Optional: regulator asked about concentration risk |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Exit-risk check for [Workload] at [Our company] in [Delivery city]: each vendor's share of engagements, the main vendor's workforce trend and 90-day risk news, replacement vendors already used by [Peers] there; Red/Amber/Green with an overall rating.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the check for Application Development & Maintenance in the same city.
```

```text
Run "Vet a staffing, RPO or IT vendor" on the strongest replacement option.
```

```text
Show the main vendor's tracked-workforce trend month by month for the last 12 months.
```

```text
Turn this into a one-paragraph note for our third-party risk committee.
```

## Tips for better results

- Run it per city as well as overall: a vendor can hold a modest share company-wide but most of the work in one delivery centre.
- Replacement options that already serve a peer from the same city are usually the quickest to stand up; start transition talks there.
- A dominant vendor with healthy workforce numbers is still a concentration risk; the rating keeps the two apart on purpose.

## Related prompts

- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Shortlist vendors for an RFP](../../prompts/16-contingent-and-vendors/rfp-shortlist.md): A longlist of up to 10 vendors that already deliver one workload from one city to companies in your industry, rated by how proven they are, with the 4 strongest profiled and a question for each to put in the RFP.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
