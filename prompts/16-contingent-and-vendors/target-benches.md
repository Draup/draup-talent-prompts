[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Recruiting vendors across my target accounts

> **For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a named account list and want to know where the recruiting bench is open before you plan outreach. Use "Which prospect to pitch first" to rank 2–3 prospects on hiring demand and why-now news, "Client hiring brief for a staffing pitch" for a full evidence pack on one target, and "Staffing suppliers a company uses" for one company's whole staffing supplier base across all work. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Vendors & contingent, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target companies]` | treyresearch.net, contosobio.com, northwindpharma.com |
| `[Our firm]` | Optional: Tailspin Talent Partners |
| `[Rivals to watch]` | Optional: Cielo, Alexander Mann Solutions |
| `[Context]` | Optional: we sell project RPO for clinical and manufacturing hiring |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Target companies] (up to 5), from Draup's recruiting-vendor data: vendor count, largest vendor and share, RPO-scale incumbent, whether [Our firm] or [Rivals to watch] appear, and a Consolidation, In-house, Incumbent or Mixed label; rank as a pitch list.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Client hiring brief for a staffing pitch" for the top-ranked target.
```

```text
Repeat this for five more targets in the same industry and merge the ranking.
```

```text
For the Incumbent targets, show which workloads beyond recruiting the incumbent also holds.
```

```text
Draft a two-line opening for each target built on its pitch line. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A long list of recruiting vendors with one or two engagements each is often the clearest consolidation opening; lead with the count.
- IT-services and marketing firms sometimes appear under recruiting work; the typing step keeps them out of the counts, so check Detail before quoting a number.
- A newly formed partnership with an RPO provider is often the sign of a live tender; move fast or plan for the next cycle.

## Related prompts

- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Which prospect to pitch first](../../prompts/13-company-workforce/prospect-rank.md): A ranked shortlist of 2–3 named prospects for a staffing or RPO desk, scored on postings for the roles you place, recent momentum, how open the recruiting-vendor bench is, in-house build signals and a dated why-now, with the one to call first.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
