[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How much contract labour a company uses

> **Evidence of one company's contingent-labour use: its postings split by work type, contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict, optionally against a peer.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before pitching contract staffing or a managed-service programme to a company (agencies), or when benchmarking your own or a peer's contractor use (employers). Use "Contract, part-time and remote mix" for one role's work-type split across markets, "Staffing suppliers a company uses" for the full list of staffing firms at one company, and "Contract or full-time for this role?" to decide how to hire for a role. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Hiring demand, Vendors & contingent, Company directory |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | cohobio.com |
| `[Peer for comparison]` | Optional: treyresearch.net |
| `[Context]` | Optional: we sell temporary lab and quality staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How much contract labour does [Company] use? From Draup: postings by work type (last 12 months), contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict against [Peer for comparison].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Staffing suppliers a company uses" for this company to see which staffing firms supply it.
```

```text
Show the temp-titled roles by city, with postings for each.
```

```text
Repeat the work-type split for the company's two closest competitors and rank all three.
```

```text
Draft a 100-word note to the company's operations leader on how we could cover its temporary roles. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Many postings leave the work type unstated, so a low contract share is a floor, not proof the company avoids contractors.
- Temp-titled roles in quality, lab or payroll teams are often the most concrete evidence of contingent demand; quote the titles, not just the share.
- Companies that run contractors through a managed-service provider often post few contract roles themselves; check the vendor footprint before calling them a non-user.

## Related prompts

- [Staffing suppliers a company uses](../../prompts/16-contingent-and-vendors/staffing-suppliers.md): The staffing, recruitment and RPO firms one company works with across all its outsourced work, with name variants merged, engagements, tiers, delivery cities, each firm's share and how the list compares with your own supplier list.
- [Bill rate versus market pay](../../prompts/16-contingent-and-vendors/bill-rate-check.md): A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Contract, part-time and remote mix](../../prompts/06-hiring-demand/work-mix.md): How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
