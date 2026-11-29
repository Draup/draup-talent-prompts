[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Shortlist vendors for an RFP

> **A longlist of up to 10 vendors that already deliver one workload from one city to companies in your industry, rated by how proven they are, with the 4 strongest profiled and a question for each to put in the RFP.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When you are about to run an RFP or RFI for outsourced work or a staffed team and need names to invite. Use "Vet a staffing, RPO or IT vendor" once you have a shortlist and want to check one vendor in depth, and "Vendor dependency and exit risk" when you are looking for alternatives to a vendor you already rely on. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC | In-house HR & TA | 4–6 min | Vendors & contingent, Industry ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Workload]` | Software Testing |
| `[Delivery city]` | Hyderabad |
| `[Our industry]` | Banking & Financial Services |
| `[Peers (optional)]` | bankofamerica.com, jpmorganchase.com, wellsfargo.com |
| `[Vendors to leave out (optional)]` | our current supplier |
| `[Context (optional)]` | RFP for a 40-person testing team, decision in Q2 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my vendor-sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Workload: [one Draup workload, e.g. Software Testing]
- Delivery city: [e.g. Hyderabad]
- Our industry: [e.g. Banking & Financial Services — skip if you ran the start-here prompt]
- Peers (optional): [up to 3 company websites, e.g. bankofamerica.com, jpmorganchase.com, wellsfargo.com; default: our industry's 3 biggest outsourcers]
- Vendors to leave out (optional): [e.g. our current supplier]
- Context (optional): [e.g. "RFP for a 40-person testing team, decision in Q2"]

STEPS
1. Resolve the workload (exact Draup workload, no look-alikes), the city and our industry; say which names you used. Find each peer by website and check the name returned is the company I meant (a different organisation, subsidiary or AI-suggested match: retry once by name, show both and ask me). If I gave no peers, take the 3 biggest outsourcers in our industry from Draup's industry list and say so.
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
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every workload, place, industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Industry lists cover the top 50 entries only and favour the largest outsourcers; flag defunct or implausible entries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build an RFP longlist for [Workload] delivered from [Delivery city]: vendors our [Peers] use there, topped up from [Our industry]'s biggest vendors, rated Proven here, Proven at a peer, Industry player or Unproven; profile the top 4.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Vet a staffing, RPO or IT vendor" on the top 3 vendors and rank them.
```

```text
Repeat the longlist for Pune so we can compare the two cities.
```

```text
Draft ten RFI questions that close the gaps Draup can't answer for these vendors.
```

```text
Which of these vendors are Strategic Partners to our competitors, and in which workloads?
```

## Tips for better results

- Vendors already delivering the same work from the same city to your peers are usually the fastest to ramp; the Fit label puts them first.
- Pick peers of similar size and regulation: a vendor proven at a much smaller company may not have the scale you need.
- Treat the longlist as a starting point for an RFI, not a recommendation; Draup sees relationships, not delivery quality.

## Related prompts

- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Vendor dependency and exit risk](../../prompts/16-contingent-and-vendors/dependency-risk.md): A concentration-risk view of one outsourced workload at your company: how much rests on one vendor, that vendor's workforce trend and risk news, which other vendors already deliver the same work from the same city at peers, and an overall Red, Amber or Green rating.
- [Who could build our centre for us?](../../prompts/04-location-strategy/build-partners.md): A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads.
- [Own centre or partner: decision memo](../../prompts/17-executive-briefings/captive-or-partner-memo.md): A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `get_account_id`, `ecosystem_get_vertical_outsourcing_vendors`, `ecosystem_get_vertical_outsourcing_customers`, `get_outsourcing_engagement_details`, `customers_deals_v3`

Status: **tested live**. Prompt id: `vendors-rfp-shortlist`.

</details>

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
