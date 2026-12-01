[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare HR teams across peers

> **A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Redesigning your HR operating model, building a case for HR shared services or a capability centre, or benchmarking recruiting outsourcing. Use "Where a company's function team sits" to look at one company's HR footprint in more depth. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Company workforce, Hiring demand, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | tailspinbank.com, litwarebank.com, proseware-bank.com |
| `[Focus]` | Optional: where HR shared services sit |
| `[Context]` | Optional: we're moving HR operations to a capability centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR operating-model analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2-4 websites, e.g. tailspinbank.com, litwarebank.com, proseware-bank.com; add your own company if Draup covers it]
- Focus (optional): [e.g. "where HR shared services sit", "recruiting outsourcing"; default: all]
- Context (optional): [e.g. "we're moving HR operations to a capability centre"]

STEPS (first pass: up to 3 companies, about 5 lookups each, so about 16 in all; with 4 companies, run 3 and offer the fourth)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact names.
2. For each: Human Resources headcount (Draup-tracked), number of HR sites and globalization index.
3. For each: top 5 HR sites by site workforce, with workforce range, tag (HQ, capability centre) and HR postings in the last 12 months.
4. For each: HR postings and all postings in the last 12 months; HR share of postings = HR ÷ all (same source, same window).
5. For each: number of recruiting vendors with active talent-acquisition engagements, and the top 3 by engagement count (Draup lists vendors alphabetically: pull up to 40 and sort).
6. Work out per company (editable defaults):
   - Top-3 concentration: share of HR headcount in the top 3 HR sites; if it tops 100%, the bases differ: say so and skip it.
   - Model (first match wins): "capability-centre led" if tagged capability-centre sites hold 30% or more of the top-5 HR workforce; "shared-service hub" if a non-HQ, untagged site is larger than the HQ; otherwise "HQ-centred". If a second rule also fits, name it (e.g. "capability-centre led, with a shared-service hub").
   - Hiring stance: HR share of postings above 2% = "building HR capacity"; under 1% = "holding"; in between = "steady".

OUTPUT
- Bottom line: 2 sentences: how the HR operating models differ and what that means for our own HR design.
- Recommended next step: one action with an owner and a date (e.g. "HR operations lead visits the peer model closest to our plan before the business case is signed off") and the comparison that justifies it.
- "HR teams side by side": Company | HR headcount (tracked) | HR sites | Largest HR site | HR postings (% of all). One row per company.
- "Operating model": one line per company: model, top-3 concentration, recruiting vendors.
- Gaps: HR headcount is Draup's site-tracked estimate, not HR records; HR-to-employee ratios need your own HR data or survey benchmarks (don't build them from Draup's reported headcount); vendor engagements are not contracts.
- Detail: per company, the top 5 HR sites; the vendor lists.

RULES
- Never divide HR headcount by reported company headcount: they are different bases.
- When the companies differ hugely in size, compare HR headcount only as an order of magnitude and say so.
- Use "Human Resources" exactly as the function name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked HR headcount, current"; "HR postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Job postings cover about the last 12 months.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare HR teams at [Companies]: tracked HR headcount, HR sites, top 5 HR sites with tags, HR share of postings (12 months), recruiting vendors, operating model per company (HQ-centred, shared-service hub, capability-centre led), one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the company with a shared-service hub, what HR work areas is that site hiring for?
```

```text
Add [Fourth company] to the comparison and re-rank the operating models.
```

```text
Which recruiting vendors appear at two or more of these companies, and where do they deliver from?
```

```text
Write a one-page benchmark summary for our HR leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- The largest HR site is often not the HQ: shared-service hubs and capability centres frequently hold more HR staff than head office.
- HR share of postings is a like-for-like signal across companies because both numbers come from the same postings data.
- Use your own HRIS for HR-to-employee ratios; Draup's tracked HR headcount and reported company headcount are measured differently.

## Related prompts

- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- [A company's HR tech stack](../../prompts/13-company-workforce/hr-tech-stack.md): The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.
- [Compare how peers use vendors](../../prompts/16-contingent-and-vendors/peer-benchmark.md): A side-by-side benchmark of up to 4 companies: how heavily each relies on outside vendors, which vendors they share, and how each sources one chosen workload (consolidated, core plus tail, mixed or fragmented).
- [Benchmark peers' hiring for a skill set](../../prompts/08-skills-and-roles/peer-skill-benchmark.md): For 2–3 peer companies, the share of their job postings asking for a skill set you choose (e.g. data and AI skills), this year against last, so you can see who is building that capability fastest and how far ahead or behind your own build is.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
