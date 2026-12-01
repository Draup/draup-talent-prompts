[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Clients of a rival staffing firm

> **A displacement list built from one rival staffing or RPO firm: its client base and engagements, the companies in your industry that use it, how deep it sits at the top 4 (engagements, workloads, tier) and the opening at each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You plan a competitive campaign against one rival agency or RPO, or want to know where a rival is strong before a pitch. Use "How much hiring runs through agencies" to see which rival agencies post most in a job market, "Vet a staffing, RPO or IT vendor" for an employer's due-diligence view of one vendor, and "Recruiting vendors across my target accounts" to start from your own account list instead of the rival's. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership, Staffing & RPO Firms | Staffing & RPO firms | 2–4 min | Vendors & contingent, Company directory |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival firm]` | contosostaffing.com |
| `[Our industry focus]` | Life Sciences |
| `[Our firm]` | Optional: Tailspin Talent Partners |
| `[Context]` | Optional: planning a displacement campaign next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Clients of [Rival firm] from Draup: active clients and engagements, top client industries and workloads, up to 8 clients in [Our industry focus], and for the top 4 its engagements, workloads and tier, each with an Opening label.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Recruiting vendors across my target accounts" for the four checked clients to see who else holds their recruiting work.
```

```text
Repeat this for our second-biggest rival and show clients both rivals serve.
```

```text
Show the rival's clients in our industry beyond the first 8, largest first.
```

```text
Turn the displacement list into a one-page campaign brief for our sales team.
```

## Tips for better results

- A rival with many clients but one or two engagements at each is usually easier to displace than one with a few deep, Strategic Partner relationships.
- Staffing groups often list their parent or a name-alike company as a top client; the prompt flags it so the client base isn't overstated.
- Directory links without engagement detail can be stale; confirm the relationship before naming it in a pitch.

## Related prompts

- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Recruiting vendors across my target accounts](../../prompts/16-contingent-and-vendors/target-benches.md): For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
