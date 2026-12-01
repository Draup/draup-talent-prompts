[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# A client's hardest roles to fill

> **For one client or prospect: what it posted most in your market over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a pitch, account review or account plan with a company where you place talent. Use "Rank open roles by hiring difficulty" when you already have the client's requisition list, "Why is this role hard to hire?" to build the full case for one role, "Price a hard-to-fill search" once you know the role and need to set fee terms, and "Hardest roles across a company's sites" when the client hires in two or three markets. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Hiring difficulty, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | wingtipbio.com |
| `[Market you serve]` | Minneapolis–St. Paul |
| `[Function focus]` | Optional: R&D and engineering |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-firm account strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [target company website, e.g. wingtipbio.com]
- Market you serve: [the city or country you recruit in, e.g. Minneapolis–St. Paul]
- Function focus (optional): [e.g. R&D and engineering]

STEPS
1. Find the company by website; with no match or only loose name matches, retry once by name and ask me if they differ. Confirm it's the parent, not a subsidiary. Resolve the market.
2. Pull the company's postings in the market (last 12 months).
3. Pull its top 15 posting titles in the market (last 12 months), within the function focus if given (matched to one of its top business functions there). Drop junk titles, merge level and specialty variants ("senior", "II", "emergency department") into title groups with summed postings, keep the top 5 and say what share of market postings they cover.
4. Map each group to the closest Draup role; flag approximate matches. A pool smaller than the group's own postings means a bad match: leave it unranked.
5. Pull Draup's hiring-difficulty score for all mapped roles in the market in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top driver. Pull their talent pools in one lookup.
6. For the 2 hardest roles, pull the top 8 employers posting in the market (last 12 months). Keep staffing firms, flagged: they compete with us. Note the company's own rank (role-mapped counts, so higher than the title group).
7. Rank groups hardest first, each with a one-line pitch angle (difficulty, postings, rivals chasing the same pool).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the company's hardest roles in the market, and where we can help first.
- Recommended next step: one action (who, what, by when), and the figures behind it.
- Table "Roles ranked by difficulty": Title group (postings) | Draup role | Score and band | Talent pool (95% range) | Pitch angle.
- Table "Who else is hiring [hardest role]": Employer | Postings (last 12 months) | Type (in-house, staffing, consulting).
- "Pitch talking points": 3 bullets, each with one number and its window.
- Gaps: Draup has no fill rates, current-vendor or pay-on-posting data; confirm with the client.
- Detail: top-15 titles before merging; mapping notes; second-hardest role's competitors; driver scores.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Company job postings carry no pay, and posting counts are postings, not open requisitions or hires.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Company] in [Market you serve]: its top posting titles in the last 12 months, merged and mapped to Draup roles, ranked by 0–10 hiring-difficulty score with pool size, plus who else hires the 2 hardest roles. Give pitch angles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write a 120-word outreach email to the company's hiring leader for [hardest role]. Check your Draup licence before publishing Draup data externally.
```

```text
Compare base pay for the 3 hardest roles in [Market you serve] so we can price our offer.
```

```text
Run the same analysis for [Second company], a peer in the same industry.
```

```text
Which adjacent roles could we present if the hardest role stays unfilled?
```

## Tips for better results

- Start with the company website; if Draup offers only near matches, the company name often finds the exact one. Check you landed on the parent, not a subsidiary.
- Set a function focus to match what your firm places; otherwise sales and admin titles can crowd the list.
- Other staffing firms in the competitor list show where the client may already be using agencies: worth asking about in the pitch.

## Related prompts

- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
