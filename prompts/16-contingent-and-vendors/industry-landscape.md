[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Outsourcing landscape in an industry

> **What an industry outsources most, which vendors deliver it (grouped by type, including the leading staffing and RPO firms), which companies outsource most, and who handles one workload you care about at the biggest outsourcers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When you set a sourcing strategy, prepare a CHRO or board view on how the industry staffs work, or (for agencies) size a vertical. Use "Compare how peers use vendors" for named peers side by side, "Which vendors a company uses" for one company in depth, and "Shortlist vendors for an RFP" to turn the industry's vendors into a longlist for one workload and city. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 2–4 min | Industry ecosystem, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Life Sciences |
| `[Workload focus (optional)]` | Talent Acquisition |
| `[Our company (optional)]` | northwindhealth.com |
| `[Context (optional)]` | board asked whether peers outsource recruiting |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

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
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, workload and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Industry lists cover the top 50 entries only and favour the largest outsourcers; flag defunct or implausible entries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Outsourcing landscape for [Industry] from Draup: top outsourced workloads by active engagements, top vendors grouped by type (incl. top 5 staffing or RPO firms), and who handles [Workload focus] at the 3 biggest outsourcers.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
List every staffing and RPO firm found in this answer, with engagement counts and the companies they serve.
```

```text
Repeat the workload-focus step for Learning & Development.
```

```text
Run "Compare how peers use vendors" for our company and the three biggest outsourcers.
```

```text
Turn this into a five-bullet briefing for our CHRO. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Industry names must match Draup's list: broad industries ("Life Sciences", "Retail") usually work better than narrow ones.
- Recruiting often ranks surprisingly high in an industry's outsourced work; the HR-workload ranks line is a quick answer to "do peers outsource hiring?".
- Global IT-services firms tend to top every industry's vendor list; the staffing and RPO line is usually the more useful one for HR.

## Related prompts

- [Compare how peers use vendors](../../prompts/16-contingent-and-vendors/peer-benchmark.md): A side-by-side benchmark of up to 4 companies: how heavily each relies on outside vendors, which vendors they share, and how each sources one chosen workload (consolidated, core plus tail, mixed or fragmented).
- [Which vendors a company uses](../../prompts/16-contingent-and-vendors/company-map.md): A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [People priorities of our industry's biggest employers](../../prompts/14-industry-outlook/peer-priorities.md): The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `ecosystem_get_vertical_outsourcing_workloads`, `ecosystem_get_vertical_outsourcing_vendors`, `ecosystem_get_vertical_outsourcing_customers`, `get_account_id`, `get_outsourcing_engagement_details`, `get_universe_companies_v3`

Status: **tested live**. Prompt id: `vendors-industry-landscape`.

</details>

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
