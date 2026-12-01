[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare how peers use vendors

> **A side-by-side benchmark of up to 4 companies: how heavily each relies on outside vendors, which vendors they share, and how each sources one chosen workload (consolidated, core plus tail, mixed or fragmented).**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need evidence for a vendor strategy, an RPO or MSP decision, or a board question such as "do our peers outsource recruiting?". Use "Which vendors a company uses" for the full picture of one company, "Outsourcing landscape in an industry" for the whole industry rather than named peers, and "Shortlist vendors for an RFP" when you need names to invite rather than a benchmark. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Vendors & contingent, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | Optional: northwindhealth.com |
| `[Peers]` | tailspinbio.com, proselabs.com, lamnapharma.com |
| `[Workload to compare]` | Talent Acquisition |
| `[Context]` | Optional: moving to a single RPO partner? |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Benchmark vendor use for [Our company] and [Peers]: active vendor engagements per 1,000 reported employees, shared vendors, and for [Workload to compare] each company's vendor count, top-vendor and top-3 shares and sourcing model.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the workload comparison for Payroll and for Software Testing.
```

```text
Which staffing or recruitment firms serve two or more of these peers, and in which workloads?
```

```text
Run "Which vendors a company uses" for the peer with the most consolidated model.
```

```text
Turn this into a one-slide summary for our vendor-strategy review. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick peers of similar size and industry: engagement counts scale with company size, so the per-1,000 index is the fairer comparison.
- A peer that runs a workload through one Strategic Partner while you use many small agencies is often the strongest argument for an RPO or managed-service review.
- Large companies almost always carry a long tail of small suppliers; compare the top-3 share, not the tail, when judging how consolidated a peer is.

## Related prompts

- [Which vendors a company uses](../../prompts/16-contingent-and-vendors/company-map.md): A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- [Outsourcing landscape in an industry](../../prompts/16-contingent-and-vendors/industry-landscape.md): What an industry outsources most, which vendors deliver it (grouped by type, including the leading staffing and RPO firms), which companies outsource most, and who handles one workload you care about at the biggest outsourcers.
- [Compare HR teams across peers](../../prompts/13-company-workforce/hr-team-benchmark.md): A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.
- [Own centre or partner: decision memo](../../prompts/17-executive-briefings/captive-or-partner-memo.md): A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
