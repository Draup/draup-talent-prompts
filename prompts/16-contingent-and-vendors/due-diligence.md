[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Vet a staffing, RPO or IT vendor

> **A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before shortlisting, onboarding or renewing a staffing, RPO, MSP or IT-services vendor, or when a vendor pitches you. Use "Can a vendor staff this role?" to test bench depth for a specific role, "Shortlist vendors for an RFP" when you don't yet have a vendor in mind, and "Vendor dependency and exit risk" when the worry is how much work already rests on this vendor. | Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Vendors & contingent, Company directory, Talent flow, Employer brand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Vendor]` | allegisglobalsolutions.com |
| `[Our industry]` | Banking & Financial Services |
| `[Work we'd give them]` | Talent Acquisition from India |
| `[Competitors (optional)]` | hsbc.com, standardchartered.com |
| `[News window (optional)]` | 180 days |
| `[Context (optional)]` | renewal decision due next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my vendor due-diligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Vendor: [website, e.g. allegisglobalsolutions.com]
- Our industry: [e.g. Banking & Financial Services — skip if you ran the start-here prompt]
- Work we'd give them: [workload and place, e.g. Talent Acquisition from India]
- Competitors (optional): [up to 2 websites, e.g. hsbc.com, standardchartered.com]
- News window (optional): [default 180 days for vendor checks; up to 365]
- Context (optional): [e.g. "renewal due next quarter"]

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
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, workload and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage (profiles tracked vs reported headcount) is under 30% or unknown. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0–10 index from employee reviews: show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase reviews.
- News: state the window. The vendor must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Due diligence on [Vendor] from Draup: active clients and engagements, top clients, clients in [Our industry], delivery hubs, workloads, fit with [Work we'd give them], workforce trend, employer brand, ties to [Competitors], risk news; Green/Amber/Red scorecard with an overall rating.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same scorecard for the two other vendors on our shortlist and rank all three.
```

```text
Run "Can a vendor staff this role?" for this vendor and our three most-needed roles.
```

```text
Show every client in our industry that uses this vendor, with the workloads it delivers to each.
```

```text
Draft five reference-check questions based on the Amber and Red rows.
```

## Tips for better results

- Draup sees the vendor's active client relationships, not its contracts: use the client list to pick reference calls, not to judge contract size.
- Staffing firms often list their own parent group as a top client; the prompt flags this so the scale rating isn't inflated.
- Vetting an IT-services firm for a delivery centre? Add the delivery city to "Work we'd give them" so the footprint check is specific.

## Related prompts

- [Can a vendor staff this role?](../../prompts/16-contingent-and-vendors/bench-check.md): A comparison of up to 3 vendors on one role: how many of their tracked people hold that title and where, whether they are hiring for it now, and how big the local talent pool is, so you can test a vendor's staffing claims before signing.
- [Shortlist vendors for an RFP](../../prompts/16-contingent-and-vendors/rfp-shortlist.md): A longlist of up to 10 vendors that already deliver one workload from one city to companies in your industry, rated by how proven they are, with the 4 strongest profiled and a question for each to put in the RFP.
- [Who could build our centre for us?](../../prompts/04-location-strategy/build-partners.md): A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads.
- [People due diligence for a deal](../../prompts/13-company-workforce/deal-diligence.md): An integration-risk scorecard for a buyer and a target: momentum, capability overlap, location overlap, culture gap, HR systems and the employers already recruiting the target's people, rated Low, Medium or High with the evidence.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_universe_companies_v3`, `accounts_customers_summary_v3`, `customers_deals_v3`, `get_outsourcing_engagement_details`, `accounts_talent_flow_top_metrics_v3`, `get_signal_news_v3`, `extract_entities`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `vendors-due-diligence`.

</details>

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
