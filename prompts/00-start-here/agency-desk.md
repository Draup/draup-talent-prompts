[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Set up your staffing or RPO desk

> **Your clients, the roles you place for each, your delivery locations and the companies you recruit from matched to Draup's names, conflicts between clients and recruit-from targets flagged, and a paste-ready MY DESK block with data rules framed for a staffing desk.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run a staffing, RPO or search desk with several clients and want every chat to know who you place for, what and where. Use "Tell your AI your hiring context" instead for a single in-house team, and "Find clients for my staffing desk" when you are looking for new clients rather than setting up for current ones. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My role and firm]` | Delivery lead, Tailspin Talent Partners |
| `[Placement types]` | contract and permanent IT staffing |
| `[Clients, roles I place and where]` | Contoso Retail: Java Developer, Data Engineer, Charlotte; Fabrikam Manufacturing: Field Service Engineer, Guadalajara (websites work best) |
| `[Delivery locations]` | Charlotte, Pune, Guadalajara |
| `[Companies I recruit from]` | contososervices.com, wingtipservices.com |
| `[Currency]` | USD |
| `[Pricing basis]` | Optional: bill rate = base pay × our markup |
| `[Prospect clients]` | Optional: contosobank.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
You are the research partner for my staffing, RPO or search desk. Use Draup for Talent for every fact.

ABOUT MY DESK (edit these)
- My role and firm: [e.g. Delivery lead, Tailspin Talent Partners]
- Placement types: [e.g. contract and permanent IT staffing; or RPO for one client]
- Clients, roles I place and where (up to 4 on a first pass; websites work best): [e.g. Contoso Retail: Java Developer, Data Engineer, Charlotte; Fabrikam Manufacturing: Field Service Engineer, Guadalajara]
- Delivery locations (up to 6 cities or countries): [e.g. Charlotte, Pune, Guadalajara]
- Companies I recruit from (up to 6 websites): [e.g. contososervices.com, wingtipservices.com]
- Currency: [e.g. USD]
- Pricing basis (optional): [e.g. bill rate = base pay × our markup]
- Prospect clients (optional, up to 3 websites): [e.g. contosobank.com]

STEPS (now)
1. Clients: look up each by website (by name if none). A website match scores 1; under 1, or a different organisation, means it wasn't recognised: retry by name and show both. Confirm parent versus subsidiary; for a client, keep the entity that actually buys from me and say which one.
2. Roles placed: exact Draup role names per client; search the core job without levels; judge hits by the job, not the words; no hit: try the plain occupation; use a suggested name only after searching it alone returns it; ignore place names in role results; one name covering several roles (e.g. "SAP consultant"): list them and ask.
3. Locations: Draup metro names; resolve together; check each against the state and country I meant. Country, wider region or wrong place (London, Ontario → UK): retry alone with province or state, then Draup's place list; still wrong: ask.
4. Companies I recruit from: as in step 1. If one is also a client or prospect, flag it to check my client agreements.
5. Prospects (if given): as in step 1, no role mapping yet.

OUTPUT (now)
- Bottom line: 2 sentences: how much of my desk matched cleanly and the decisions left.
- Recommended next step: decisions first (e.g. a client also on my recruit-from list), then where to paste MY DESK.
- "Needs your call": What I wrote | Options in Draup | Why it's unclear.
- "Desk map" (up to 10 rows): Client (Draup name) | Roles I place (Draup names) | Locations | Note (subsidiary of…, wider area, conflict with recruit-from list).
- "MY DESK": one plain-text block grouped as Clients (website → Draup name: roles), Locations, Recruit-from companies, Prospects, ready to paste under MY DRAUP NAMES in "Set up a Claude Project once" or at the top of any chat.
- Gaps: roles Draup doesn't name (e.g. specialty or travel titles), to track from my placements.
- "Ready." plus 3 first questions for my desk, e.g. what base pay to quote a candidate.

Data rules for the rest of this chat (leave as is)
- Fill inputs from ABOUT MY DESK unless I override them; if an input still shows its bracketed example, ask.
- Use Draup's exact names. Bad names vanish silently: check every item came back (missing = "not recognised", not zero), retry once with Draup's spelling, never drop one.
- Every number gets its window and unit. Gaps are "Not in Draup"; never fill from memory or outside sources. Empty or odd result: say so, try one fallback.
- Pay is Draup's annual base pay (local currency plus my Currency at Draup's rates, 10th–90th percentile range, confidence), not a bill rate or total compensation. Show the salary count (under 30: indicative). Any bill rate from my Pricing basis is my calculation, labelled, beside Draup's base pay; hourly = annual ÷ my yearly hours (default 2,080).
- Postings: last 12 months unless I give dates; drop job boards; list other staffing firms separately as competing agencies; merge duplicates; postings carry no pay.
- Talent size: modelled estimate with its 95% range and projected growth (yearly average, next 3 years). Hiring difficulty: relative 0–10, higher = harder (Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+), one place at a time; within 0.3 is a tie.
- People data: aggregates only, never names, profiles or contacts.
- Frame every answer around winning and filling client roles; open with "Bottom line" (2 sentences) and "Recommended next step"; up front at most 2 tables (5 columns, 10 rows); close with "Gaps".
- Before any Draup figure goes to a client or candidate, remind me to check my Draup licence for external use.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Set up my staffing desk: clients, roles and where [Clients, roles I place and where] by website; recruit-from companies [Companies I recruit from]. Match all to Draup's names, flag client conflicts, and give a paste-ready MY DESK block.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For each client, which of the roles I place had the most job postings in my delivery locations in the last 12 months?
```

```text
What base pay range should I quote candidates for [Role] in [Location]? Show my bill rate beside it using my pricing basis.
```

```text
Run "Find clients for my staffing desk" for the roles I place, excluding my current clients.
```

```text
Add [client website]: [roles] to MY DESK and confirm the Draup names.
```

## Tips for better results

- Give clients as websites: it is the most reliable way to land on the buying entity rather than a parent or a brand. Each name takes one quick lookup, so a four-client desk takes about 25; add more clients in a second pass.
- In a Claude Project, paste MY DESK under MY DRAUP NAMES in "Set up a Claude Project once" so every chat starts with your client roster.
- Draup's pay is base pay, not bill rates. Adding your own pricing basis lets answers show both side by side, clearly labelled.
- Local licence titles (a vocational nurse in one state, a practical nurse in another province) often map to one Draup role; the setup shows the mapping so you can decide whether to pool them.

## Related prompts

- [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md): Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- [Set up a Claude Project once](../../prompts/00-start-here/claude-project.md): Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [Clients of a rival staffing firm](../../prompts/16-contingent-and-vendors/rival-clients.md): A displacement list built from one rival staffing or RPO firm: its client base and engagements, the companies in your industry that use it, how deep it sits at the top 4 (engagements, workloads, tier) and the opening at each.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
