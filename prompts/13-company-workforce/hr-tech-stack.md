[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# A company's HR tech stack

> **The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an HR technology selection, when benchmarking a peer's HR systems, or when an HR-tech, RPO or staffing firm prepares for an account. Use "What's on a company's HR agenda" for what the HR team is trying to achieve, and "Compare HR teams across peers" for HR team size and sites. | CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Business context, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | contosoconsumer.com |
| `[Focus area]` | Optional: recruiting |
| `[Products to check]` | Optional: Workday, SAP SuccessFactors, Eightfold |
| `[Context]` | Optional: we're replacing our ATS and want to see what peers run |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR technology analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Focus area (optional): [core HR, recruiting, learning, payroll and time, pay and benefits, engagement; default: all]
- Products to check (optional): [vendor or product names, e.g. Workday, SAP SuccessFactors, Eightfold]
- Context (optional): [e.g. "we're replacing our ATS and want to see what peers run"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name.
2. Pull the HR technology products Draup has detected (the human capital management category), up to 80 products in two batches of 40; with a focus area, narrow to its sub-categories.
3. Clean the list:
   - Move products with no usage label, or last evidence more than 18 months ago, to "Past or retired".
   - Mark one-off sightings (first and last evidence on the same day).
   - Flag products that don't fit the company: staffing-agency software at a company that isn't a staffing firm, unrelated software filed under HR, generic "applicant tracking system" entries from integrators.
   - Note products seen in only one country: they may belong to a local entity or franchise partner.
   - Ignore the confidence score.
4. Group what's left by area, reading the product name, not only Draup's sub-category (some products are filed oddly): core HR and HRIS; recruiting (ATS, recruiting CRM and automation, assessments, job advertising); learning; payroll and time; pay and benefits; engagement, recognition and wellbeing; HR service delivery and analytics.
5. For each area, name the likely main platform: the High-usage product, else Medium. Two different suites both at High or Medium in one area = "dual stack or migration under way".
6. New in the last 12 months: first evidence within 12 months and usage Medium or High, or seen more than once.
7. If I named products, check the whole stack (any category) by developer and report each as detected (usage, last seen) or not detected.
8. Count recruiting vendors with active talent-acquisition engagements and list the top 5 by engagement count (Draup lists vendors alphabetically: pull up to 40 and sort).

OUTPUT
- Bottom line: 2 sentences: the core platforms Draup detects and the one change worth knowing about, and what it means for me.
- Recommended next step: one action with an owner and a date (e.g. "HR systems lead asks the peer's HRIS team about their recruiting platform at next month's forum") and the evidence behind it.
- "Core systems": Area | Likely main platform | Usage | Last seen | Others detected. Up to 7 rows.
- "Recent additions and checks": up to 5 bullets: new products, my named products, dual stacks.
- "Recruiting vendors": one line: count and top names.
- Gaps: Draup infers products from public evidence (job ads, case studies, partner pages); it can't confirm contracts, licensed modules, seat counts or renewal dates.
- Detail: the full cleaned list by area; "Past or retired"; flagged misfits.

RULES
- Usage labels: High = broad, active use; Medium = in use somewhere; Low = mentioned or possible. Write "detected", never "uses", for Low products.
- The 18-month cut-off and the 12-month "new" window are editable defaults.
- Don't infer a product from a vendor's name alone (e.g. a payroll vendor's consulting arm).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, product and vendor to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "last seen Nov [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map [Company]'s HR tech stack (optional [Focus area]): likely main platform per area with usage and last seen, products added in 12 months, dual stacks, whether [Products to check] are detected, recruiting vendor count, one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [Peer 1] and [Peer 2] and show which core HR and recruiting platforms we share.
```

```text
List every recruiting product Draup detects at [Company], with sub-category, usage and last seen.
```

```text
Which HR priorities did [Company] announce that line up with the products added in the last 12 months?
```

```text
Draft five discovery questions for a call with [Company]'s HR systems team, based on the gaps above.
```

## Tips for better results

- Treat this as a map of evidence, not an inventory: a product with Low usage may be a pilot, one country's tool or a past project.
- Name the platforms you care about in Products to check; an absence is often as useful as a hit.
- Two core HR suites at Medium or High often mean a migration or a merged business; worth asking about before you benchmark.

## Related prompts

- [What's on a company's HR agenda](../../prompts/13-company-workforce/hr-agenda.md): A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.
- [Compare HR teams across peers](../../prompts/13-company-workforce/hr-team-benchmark.md): A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.
- [Which vendors a company uses](../../prompts/16-contingent-and-vendors/company-map.md): A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
