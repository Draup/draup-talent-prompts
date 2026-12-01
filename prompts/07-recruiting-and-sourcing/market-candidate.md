[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which employers to market a candidate to

> **For up to 5 anonymised candidate profiles, the in-house employers posting that profile now in the candidate's city, which of them are new or ramping up, and how hard the role is to hire there, so you know where to send each profile first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a strong candidate or a consultant coming off assignment and want to market them to employers (a most-placeable-candidate or bench-placement push). Use "Find clients for my staffing desk" for desk-level business development across the roles you place, and "Client and candidate map for one role" to work clients and candidate sources for one role at once. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Hiring difficulty, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Candidate profiles]` | C1 \| Data Engineer \| Snowflake, Python, dbt \| Atlanta \| 7 years |
| `[Do not approach]` | Optional: C1: Fabrikam Manufacturing (current employer) |
| `[Our clients]` | Optional: Northwind Health, Contoso Retail |
| `[Context]` | Optional: C1 open to hybrid, not to relocation |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my candidate-marketing analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate profiles: [up to 5, anonymised: code | role | 3–5 skills | city | years, e.g. "C1 | Data Engineer | Snowflake, Python, dbt | Atlanta | 7"]
- Do not approach (optional): [per code, current employer and employers ruled out, e.g. "C1: Fabrikam Manufacturing"]
- Our clients (optional): [e.g. Northwind Health, Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "C1 open to hybrid, not to relocation"]

STEPS
1. Resolve each profile's role, skills and city to Draup's exact names; say which were used. Common titles may not be Draup roles: use the nearest role and say so. First pass: 3 profiles (editable default); offer the rest.
2. Match: for each profile, postings for the role in the city asking for its two most distinctive skills (both required), in two windows: the last 6 months and the 6 months before. Top 25 employers per window, job boards excluded.
3. Clean: remove remaining job boards, aggregators and staffing or search firms (flag unknown names that look like agencies); merge parent and subsidiary; drop employers implausible for the role and Do-not-approach names. List IT-services and consulting firms separately as subcontracting leads (both? count as services; flag, don't drop, unsure names).
4. Under 5 in-house employers with 3+ recent postings? Rerun once with the role and the single most distinctive skill, and say the match was widened.
5. Momentum, first match wins (editable defaults): New = 3+ recent postings and absent from the earlier top 25; Ramping = 3+ recent and at least 1.5 times its earlier count; Cooling = earlier count 6+ and recent at most half of it; Steady = 3+ recent; Light = 1–2. An employer absent from either list had at most that list's lowest count: say "at most N".
6. Pitch strength: hiring-difficulty score for each role in its city (roles in one city share a lookup), band and strongest driver.

OUTPUT
- Bottom line: 2 sentences: which profile is easiest to place and where, and which needs a wider net.
- Recommended next step: one action (e.g. "Recruiter sends C1 to the top 3 New or Ramping employers by Thursday") and the number behind it.
- One block per profile, headed with code, role, city and difficulty (score, band). Table "Send to first": Employer | Postings, last 6 months | Prior 6 months | Momentum | Our client? Top 8 in-house, New and Ramping first, then by recent postings; Cooling last.
- "Pitch line" per profile: one sentence on its difficulty band and skills match, no identifiers.
- Gaps: postings show demand, not budget, openness to agency candidates or whether a role is filled; check your CRM for past submissions.
- Detail: IT-services and consulting leads; widened matches; staffing firms posting the same profile (your competitors).

RULES
- Phone-first: full tables for the first 2 profiles; later profiles as a short list (top 5 employers with momentum), tables in Detail.
- Never output a candidate's name, current employer or other identifiers; use the codes.
- List Light employers only when fewer than 5 others exist.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "postings, 6 months to [month]"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Job postings: use the two explicit 6-month windows. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers; scores within 0.3 points are a tie.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For up to 5 anonymised candidate profiles (role, skills, city, years): in-house employers posting that role and skill pair in the city, last 6 months vs prior 6, momentum flags, hiring difficulty and a pitch line.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the next profiles: [C4] and [C5].
```

```text
Draft a 90-word marketing email for C1 to the top New employer, with no candidate identifiers. Check your Draup licence before publishing Draup data externally.
```

```text
Widen C2's match to the whole state or country and show any new employers.
```

```text
Run "Client hiring brief for a staffing pitch" for the top Ramping employer that is not yet our client.
```

## Tips for better results

- Pick the two skills that set the candidate apart (for example a specific platform rather than a general language): common skills match almost every posting.
- New and Ramping employers are often more open to agency candidates than steady posters, which may already have preferred suppliers.
- Get the candidate's consent before sending even an anonymised profile, and log every send in your CRM.
- IT-services and consulting firms in Detail can be subcontracting routes for contract consultants.

## Related prompts

- [Client and candidate map for one role](../../prompts/07-recruiting-and-sourcing/client-candidate-map.md): One page for a staffing or RPO firm: the employers posting most for a role in a city (client leads) next to the employers holding the most people (candidate sources), with overlaps, your own clients and staffing competitors flagged.
- [Candidate pitch versus target employers](../../prompts/07-recruiting-and-sourcing/pitch-angles.md): Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
