[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Client and candidate map for one role

> **One page for a staffing or RPO firm: the employers posting most for a role in a city (client leads) next to the employers holding the most people (candidate sources), with overlaps, your own clients and staffing competitors flagged.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You place this role in this city and want to work both sides at once: who to pitch and where to source. Use "Who is hiring this role most" instead for posting trends over time, and "Target companies to source from" for an in-house sourcing list. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[City]` | Dallas–Fort Worth |
| `[Specialty words]` | Optional: ICU, critical care |
| `[My clients]` | Optional: Northwind Health |
| `[Context]` | Optional: we place contract and permanent staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you place, e.g. Registered Nurse]
- City: [metro area, e.g. Dallas–Fort Worth]
- Specialty words (optional): [title words that narrow it, e.g. ICU, critical care]
- My clients (optional): [companies you already serve, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "we place contract and permanent staff"]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used. With specialty words, keep only titles containing them in steps 2 and 3.
2. Client side: the top 20 companies posting for [Role] in [City], last 12 months (job boards excluded). Merge duplicate names, brands and subsidiaries into the parent where Draup or the name shows the link; drop look-alikes (a name that only resembles a known employer); move staffing firms to their own list. Rank the rest by postings.
3. Candidate side: current employers of people holding [Role] in [City] (Draup profiles). Work with the top 30: merge variants and brands into parents the same way; drop junk, freelance and staffing rows; rank the top 20 by profiles.
4. Label every company in the top 10 of either list, in this order, first match wins (editable defaults):
   - Off-limits: one of My clients that appears on the candidate side (you can't recruit its people).
   - Both: top 10 in one list and top 20 in the other (hiring hard and holding talent).
   - Client lead: top 10 by postings, outside the top 20 by profiles.
   - Candidate source: top 10 by profiles, outside the top 20 by postings.
5. Staffing competition: the staffing firms from step 2 with posting counts, and their combined share of the top 20's postings.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 client leads and the best 2–3 candidate sources for [Role] in [City].
- Recommended next step: one action (e.g. "pitch Company A this week; source from Company B and Company C") and the data point behind it.
- "The map" (up to 15 rows, Both first): Company | Postings rank (count) | Profiles rank (count) | Label.
- "Staffing competition": firms, postings and combined share.
- Gaps: postings are adverts, not open reqs; profile counts aren't headcount; Draup can't see client agreements or no-recruit clauses, so check them before sourcing from any client.
- Detail: companies 16–20 on each side; merges and look-alikes dropped.

RULES
- Compare by rank only: never add, divide or ratio a posting count against a profile count.
- Never suggest recruiting from a company labelled Off-limits, and say once that Both companies may become clients.
- If a parent merge moves a company between labels, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [City]: top posting companies (client leads, last 12 months) next to top current employers (candidate sources), each labelled Both, Client lead, Candidate source or Off-limits, plus staffing competitors.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the client side on the last 90 days versus the 90 days before and mark which client leads are ramping.
```

```text
Run "Candidate pitch versus target employers" for the top 3 candidate sources.
```

```text
Draft a short business-development note to the top client lead on what the market looks like for this role. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat the map with specialty words added to see whether the leads change.
```

## Tips for better results

- Keep My clients up to date: it protects client relationships by marking their people off-limits.
- A company in Both is often struggling to fill the role itself: a warm client lead, but handle its people carefully.
- Add specialty words when you place a niche: broad-role maps can hide very different specialty markets.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Find a specialty inside a broad role](../../prompts/07-recruiting-and-sourcing/specialty-pool.md): The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
