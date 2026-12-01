[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Risk sweep across my suppliers

> **A Red, Amber or Green row for each of up to five staffing or IT suppliers from recent news and workforce trends, with your engagements alongside and what changed since your last sweep.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly or before a risk committee, to watch several suppliers at once. Use "Vendor dependency and exit risk" when one workload leans on one vendor and you need replacement options, "Vet a staffing, RPO or IT vendor" for a full scorecard on one firm, and "Talent news on one company" for a broad news digest on any single company. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | In-house HR & TA | 4–6 min | News signals, Talent flow, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Suppliers]` | adatumstaffing.com, fabrikamstaffing.com, litwarestaffing.com, northwindstaffing.com, contososervices.com |
| `[Our company]` | Optional: northwindhealth.com |
| `[Delivery city]` | Optional: Hyderabad |
| `[News window]` | Optional: 90 days |
| `[Last sweep]` | Optional: last month's supplier risk table |
| `[Context]` | Optional: monthly report to the third-party risk committee |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my third-party risk monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Suppliers: [up to 5 staffing, RPO or IT-services firms, websites or names, e.g. adatumstaffing.com, fabrikamstaffing.com, litwarestaffing.com, northwindstaffing.com, contososervices.com]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt; adds our engagements with each supplier]
- Delivery city (optional): [e.g. Hyderabad; narrows the workforce check]
- News window (optional): [default 90 days; up to 365]
- Last sweep (optional): [paste last month's table to show only what changed]
- Context (optional): [e.g. "monthly report to the third-party risk committee"]

STEPS
1. Find each supplier by website or name: the operating firm, not its parent group, a sister brand or a client. Flag suggested near matches and ask me if unsure. Find our company the same way and resolve the city.
2. News, all suppliers in one lookup, in my window: a short, general question about workforce changes, layoffs, acquisitions and leadership, limited to these firms. Empty: retry once with a shorter question. If one firm fills over half of the 20 items, run once more without it.
3. Keep only items where the supplier is the actor and sort them: layoffs or exit programmes; mergers, acquisitions or unit sales; leadership changes (by role only); delivery-centre openings or closures; client wins or losses that move work. Drop surveys, awards and the firm's own market reports, whatever their tag.
4. Workforce trend per supplier: tracked-workforce change over the 12 months ending about 3 months ago, in the delivery city if given (else company-wide; say so).
5. If I gave our company: one lookup for our engagements with all suppliers, using the names exactly as Draup lists them: engagements, top workloads, tier.
6. Rate each; name the deciding item.

OUTPUT
- Bottom line: 2 sentences: who needs attention and why.
- Recommended next step: one action (who, what, by when) and the item behind it.
- "Supplier risk": Supplier | Our engagements | Key news (window) | Workforce change, 12 months | Rating. Red first, then Amber, Green, Not rated.
- "What changed" (if I pasted a last sweep): new, worsened and eased items.
- Gaps: no financial health, credit ratings, contract terms, service levels or sanctions screening in Draup; check your third-party risk platform.
- Detail: dated news items per supplier, with source.

RULES (editable defaults)
- Rating, first match wins: Red = layoffs, an exit programme, a merger or a unit sale touching the work we buy or the delivery city, or tracked workforce down over 5%; Amber = other layoffs or restructuring, a CEO or delivery-head change, a delivery-centre closure elsewhere, or workforce down 0–5%; Not rated = no kept news items and no workforce figure; Green = everything else.
- A workforce change under 30 people either way is "flat" and drives nothing.
- No kept items means "nothing in Draup this window", never "no risk".
- Rate what happened, not how many stories there are.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if tracked-workforce coverage is under 30%. No percentages on fewer than 30 moves.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Sweep [Suppliers] (up to 5) in Draup for the last [90] days: layoffs, mergers, leadership changes by role, delivery-centre moves, plus 12-month workforce change and our engagements at [Our company]; rate each Red, Amber or Green.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Vendor dependency and exit risk" for the workload we buy from the Red supplier.
```

```text
Show the Red supplier's tracked-workforce trend month by month for the last 12 months.
```

```text
Repeat the sweep for our next five suppliers.
```

```text
Turn this into a one-paragraph update for our third-party risk committee.
```

## Tips for better results

- Keep last month's table and paste it in next time; the changes are usually what a risk committee wants to see.
- A staffing firm's tracked workforce may include people on client assignments, so read its trend as direction, not precision.
- Sweep your largest suppliers by spend first; five at a time keeps the news list from being crowded out by one big firm.

## Related prompts

- [Vendor dependency and exit risk](../../prompts/16-contingent-and-vendors/dependency-risk.md): A concentration-risk view of one outsourced workload at your company: how much rests on one vendor, that vendor's workforce trend and risk news, which other vendors already deliver the same work from the same city at peers, and an overall Red, Amber or Green rating.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
