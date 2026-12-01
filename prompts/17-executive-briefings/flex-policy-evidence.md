[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hybrid and remote evidence for leadership

> **An evidence page for a hybrid or remote policy decision: the explicitly remote share of job ads at you and up to 3 peers, the market floor for your key roles, and Draup's Work Design & Flexibility employee score for each company, with a read-out and three implications.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| ExCo debates an office-attendance or remote policy and asks what peers offer. Use "Contract, part-time and remote mix" for the work mix of one role across markets, "Remote employers competing for a role" to see who advertises remote roles nationally, and "Employer brand vs three rivals" for the full brand comparison. | CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Peers]` | cohoindustrial.com, adventure-works.com, wingtipindustrial.com |
| `[Country]` | Germany |
| `[Key roles]` | Software Development Engineer, Data Analyst, Project Manager |
| `[Policy under discussion]` | Optional: four office days a week from January |
| `[Context]` | Optional: engineering exits rose after the last office mandate |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner preparing evidence for a leadership discussion on hybrid and remote work. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. cohoindustrial.com, adventure-works.com, wingtipindustrial.com — skip if you saved talent competitors]
- Country: [full name, e.g. Germany]
- Key roles: [up to 3, e.g. Software Development Engineer, Data Analyst, Project Manager]
- Policy under discussion (optional): [e.g. "four office days a week from January"]
- Context (optional): [e.g. "engineering exits rose after the last office mandate"]

STEPS
1. Find each company by website; if the name returned is a subsidiary, brand or different organisation, retry once by name, show both and ask me; drop any peer that is us. Resolve the country and roles. First pass: us and 2 peers; then offer the third.
2. Per company: its job postings in the country by location type, last 12 months (one lookup each). Explicitly remote share = remote postings ÷ all postings in that answer × 100, reported as "at least X%".
3. Per key role: the same split for all employers in the country (one lookup each), as the market floor.
4. Per company: Draup's employer-brand score, review count and the Work Design & Flexibility sub-score; keep nothing else.
5. Read-out for us (editable defaults; first match wins): under 100 postings = "Too few to call"; our share under half the peer average and at least 2 points lower = "Behind peers in ads"; over double and at least 2 points higher = "Ahead of peers in ads"; else "In line".
6. Flexibility score: within 0.3 of a peer = tie; otherwise say which companies score higher or lower than us.

OUTPUT
- Bottom line: 2 sentences: how our explicit remote offer and employees' flexibility score compare with peers, and what that means for the policy under discussion.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Remote in job ads": Company | Postings, last 12 months | Explicitly remote, at least % | Read-out.
- "Employee view": Company | Brand index (reviews) | Work Design & Flexibility (0–10) | vs us.
- "Key roles in the market": Role | Postings, last 12 months | Explicitly remote, at least %.
- "What it means": 3 bullets: fact → implication for attraction, retention or the policy wording.
- Gaps: hybrid and office-day rules are rarely captured in ads; actual attendance, policy documents and exits by work pattern aren't in Draup; check works-council or consultation duties before changing policy.
- Detail: raw counts per company and role; names used.

RULES
- Ads show what employers advertise, not what they allow: never state a peer's actual policy.
- Never report hybrid or on-site shares: most ads don't state them.
- A missing sub-score = "Not in Draup", never ranked.
- Keep the policy under discussion out of the tables; test it only in "What it means".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name first and say which name was used.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months. Treat remote shares as "at least X% explicitly remote"; leave out job boards.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Hybrid and remote evidence for [Our company] vs [Peers] in [Country]: explicitly remote share of each company's job ads, the market floor for [Key roles], and each company's Work Design & Flexibility score, with a read-out for leadership.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the remote-share check for [Key role] only, at us and each peer.
```

```text
Which employers advertise the most explicitly remote roles for [Key role] in [Country]?
```

```text
Draft three talking points for managers explaining the policy, using only these figures. Check your Draup licence before publishing Draup data externally.
```

```text
Compare our Work Design & Flexibility score in [Country] with our score in [Second country].
```

## Tips for better results

- Explicit remote shares are a floor; the gap between companies is usually more telling than the level.
- Pair the ad evidence with your own exit interviews: the employee score shows sentiment, your data shows behaviour.
- Re-run it a quarter after a policy change; a drop in the flexibility score often shows up before exits do.

## Related prompts

- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Answer a leader's talent question](../../prompts/17-executive-briefings/leader-question.md): A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.
- [Contract, part-time and remote mix](../../prompts/06-hiring-demand/work-mix.md): How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.
- [Remote employers competing for a role](../../prompts/06-hiring-demand/remote-employers.md): The employers posting explicitly remote roles for one role across a country, this year vs last, with a New / Ramping / Steady / Slowing label each, and the explicitly remote share of all postings, so you know who competes with every local market for your candidates.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
