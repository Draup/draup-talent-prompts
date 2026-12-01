[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Contract, part-time and remote mix

> **How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Deciding whether to offer contract, part-time or remote roles, pitching contingent or flexible staffing (agencies), or explaining why candidates expect flexibility. Use "How much hiring runs through agencies" for the agency share of postings, "Shift and sign-on terms in job ads" for schedules and hiring incentives, "How much experience postings ask for" for the experience bar, and "Hiring demand snapshot for one role" for the overall picture; use "Remote employers competing for a role" for who posts remote roles nationally. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Accountant |
| `[Markets]` | London, Manchester, Dublin |
| `[Context]` | Optional: we are deciding whether to use interim accountants for year-end |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-mix analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Accountant]
- Markets: [up to 3 cities, metros or countries, e.g. London, Manchester, Dublin]
- Context (optional): [e.g. "we are deciding whether to use interim accountants for year-end"]

STEPS
1. Resolve [Role] to Draup's exact role name and each market to Draup's exact location: a metro (e.g. "Greater London, United Kingdom", "Dublin, Ireland") or a full country name (e.g. "United States of America"; a short form such as "United States" can return nothing). Say which names you used.
2. For each market, pull the work-type split for the 12 most recent complete months and for the 12 months before. Compute each type's share of postings that state a type, and the share of all postings that state none.
3. For each market, pull the location-type split for the latest 12 months and report only the explicitly remote share of all postings, as "at least X%". Ignore hybrid and on-site figures: they are barely captured.
4. For the market with the highest contract-plus-temporary share, pull the top 15 employers posting contract or temporary roles (latest 12 months, job portals excluded). Drop job boards and non-company entries (e.g. email addresses) still listed, merge name variants and named sites, and split staffing and recruitment firms from employers posting directly.
5. Only if I ask (it adds a lookup): the top 5 employers posting explicitly remote roles in that market.

OUTPUT
- Bottom line: 2 sentences: how much of this market hires on contract, part-time or remote terms and what that means for my offer or pitch.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Work-type mix": Market | Contract + temporary (change in points vs prior year) | Part-time | Full-time | Share stating a type. One row per market, latest 12 months.
- "Remote": one line per market: at least X% of postings explicitly remote, latest 12 months.
- "Who posts contract roles" (one market): Employer | Contract + temporary postings (last 12 months) | Type (staffing or direct). Top 8.
- Gaps: no contract day rates, conversion to permanent or hybrid policies; check your contingent spend and agency data.
- Detail: the full split for each market and window (Type | Postings | Share of stated).

RULES
- If fewer than 40% of a market's postings state a work type (editable default), call its mix directional.
- Report change in percentage points, only when both windows have at least 200 postings stating a type (editable default); flag it if the share stating a type moved more than 10 points.
- If no employer has 20+ contract or temporary postings (editable default), say posting is fragmented and summarise by type instead of ranking.
- Keep interns out of the contract figure; report them in Detail.
- Never write "X% are remote" or quote a hybrid share: only "at least X% explicitly remote".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a type, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Work-type mix for [Role] in [Markets] (up to 3): full-time, contract, temporary, part-time and intern shares, last 12 months vs prior 12; share explicitly remote; and the top contract posters with staffing firms flagged.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which employers posting directly (not staffing firms) use contract roles most for this role?
```

```text
Run the same mix for a related role and tell me whether contract hiring is specific to this role or the whole function.
```

```text
Draft a short business case for using contractors for this role, using only these figures.
```

```text
Agencies: list the staffing firms posting most contract roles here as a competitor list, with their volumes.
```

## Tips for better results

- Many postings never state a work type; the mix describes the postings that do, so read it as a strong hint rather than a census.
- A rising contract share often shows up a quarter or two before permanent hiring picks up again: worth watching if you plan headcount.
- Remote is under-reported in postings; "at least X%" is a floor, and the real share of roles open to remote work is usually higher.

## Related prompts

- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Shift and sign-on terms in job ads](../../prompts/06-hiring-demand/shift-terms.md): For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most.
- [How much contract labour a company uses](../../prompts/16-contingent-and-vendors/contract-footprint.md): Evidence of one company's contingent-labour use: its postings split by work type, contract-tagged and temp-titled roles, active vendor engagements and top contingent providers, recruiting vendors, and a verdict, optionally against a peer.
- [Hybrid and remote evidence for leadership](../../prompts/17-executive-briefings/flex-policy-evidence.md): An evidence page for a hybrid or remote policy decision: the explicitly remote share of job ads at you and up to 3 peers, the market floor for your key roles, and Draup's Work Design & Flexibility employee score for each company, with a read-out and three implications.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
