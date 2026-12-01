[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which prospect to pitch first

> **A ranked shortlist of 2–3 named prospects for a staffing or RPO desk, scored on postings for the roles you place, recent momentum, how open the recruiting-vendor bench is, in-house build signals and a dated why-now, with the one to call first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a short list of named prospects and must choose where to spend the next pitch. Use "Find clients for my staffing desk" to discover prospects across a territory, and "Client hiring brief for a staffing pitch" once you have picked one. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Vendors & contingent, Business context, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Prospects]` | vanarsdel.com, fabrikamgoods.com, wideworldimporters.com |
| `[What we place]` | maintenance technicians and warehouse supervisors |
| `[Territory]` | Optional: United States of America |
| `[Context]` | Optional: we already place drivers in the Midwest |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my business-development analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Prospects: [2–3 websites, e.g. vanarsdel.com, fabrikamgoods.com, wideworldimporters.com]
- What we place: [e.g. maintenance technicians and warehouse supervisors — skip if you ran the start-here prompt]
- Territory (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "we already place drivers in the Midwest"]

STEPS (first pass: 3 prospects, about 13 lookups; then offer more)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Say if a country unit or technology arm may hold my territory.
2. Turn What we place into 2–5 title key words; check the top 10 matching titles at the largest prospect and drop words pulling in roles we don't place.
3. Matching postings (titles containing the key words, in my territory) for all prospects: last 12 months, then the last 3 complete months. Momentum = last 3 months vs a quarter of the 12-month total.
4. For each: recruiting vendors with active talent-acquisition engagements: count and the largest vendor's share (listed alphabetically: pull up to 40 and sort); do the top vendors deliver roles like ours?
5. For each: up to 8 Human Resources priorities on talent acquisition, re-sorted newest first (earnings-call items are listed first; date a fiscal quarter by its last month). Flag "in-house build" if one converts its own people into our roles or cuts agency or contractor use.
6. News, last 90 days, company as actor: openings, expansions, cuts. One search for all; if one company fills over half the rows, rerun the others. Keep each one's newest dated item.
7. Score (editable defaults):
   - Volume (matching postings only, 12 months): 3 points at 200+, 2 at 50–199, 1 at 10–49, 0 under 10.
   - Momentum: +1 at 10%+ above the 12-month pace, -1 at 25%+ below, else 0.
   - Bench: +1 if no vendor holds 20%+ of engagements, -1 if one holds 40%+, else 0.
   - Why now: +1 for a dated opening or expansion.
   - In-house build: -2.
   A missing measure scores "unknown", never 0; a prospect with 2+ unknowns can't rank first. Scores within 1 point tie: break on matching postings and say so.

OUTPUT
- Bottom line: 2 sentences: who to pitch first, why, and who to park.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a function and title to approach, never a person.
- "Ranking": Prospect | Matching postings (12 months) | Last 3 months vs pace | Vendors (largest share) | Score. Ties marked.
- "Why now": one dated bullet each, or "nothing in 90 days".
- "Watch-outs": in-house build, cuts to our roles, a separate local profile.
- Gaps: Draup can't see preferred-supplier lists, rate cards or contract end dates.
- Detail: key words, titles, vendors, news kept.

RULES
- A prospect's own subsidiaries or in-house recruiting units aren't vendors.
- If every prospect has under 10 matching postings, show the largest prospect's 10 most common titles and ask me to fix the key words.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months and carry no pay.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- News: state the window (90 days here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Prospects] for [What we place] in [Territory]: matching-title postings (12 months and last 3), recruiting-vendor fragmentation, in-house build signals in HR priorities, dated 90-day why-now. Score, mark ties, name who to pitch first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Client hiring brief for a staffing pitch" for the top-ranked prospect, using the same key words.
```

```text
List every recruiting vendor at the top two prospects with engagements, delivery places and whether they deliver roles like ours.
```

```text
Show monthly postings for our matching titles at the top prospect over the last 24 months, with peak months marked.
```

```text
Draft a 120-word opening email to the top prospect's talent-acquisition function built on the why-now item. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Agree the key words with the desk lead first: one broad word ("technician", "associate") can swamp the count with roles you don't place.
- A fragmented vendor bench is often easier to enter than a large one; a single dominant vendor usually means a displacement pitch with a longer cycle.
- An in-house build priority rarely closes the door; it usually changes the pitch to surge, launch or hard-to-fill support.

## Related prompts

- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Is a client bringing recruiting in-house?](../../prompts/13-company-workforce/recruiting-insourcing.md): A renewal-risk read for an RPO or staffing account: whether the client's own recruiting team is growing (recruiter postings, HR team movement, HR sites), what its HR priorities say about internal hiring, how many recruiting vendors it still uses, and a verdict with the evidence.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your market over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
