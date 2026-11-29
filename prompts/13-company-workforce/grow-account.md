[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Grow an existing client account

> **For a client you already recruit for: the role groups it posts most that your desk doesn't yet fill, ranked by volume, growth and hiring difficulty, the sites behind them, the recruiting vendors already there, your coverage share and an upsell pitch.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a quarterly business review, account plan or renewal with a client you already serve. Use "Client hiring brief for a staffing pitch" to win a client you don't serve yet, "Is a client bringing recruiting in-house?" when the account's volume is falling, "When a client's hiring peaks" to time the ask, and "A client's hardest roles to fill" for difficulty scores alone. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Hiring difficulty, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | fabrikam.com |
| `[Roles we already fill]` | warehouse associate, delivery driver (illustrative) |
| `[What our desk can place (optional)]` | supervisors, drivers, technicians |
| `[Territory (optional)]` | United States of America |
| `[Our firm (optional)]` | Tailspin Talent Partners |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my account-growth analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. fabrikam.com]
- Roles we already fill: [titles as the client posts them, e.g. warehouse associate, delivery driver (illustrative)]
- What our desk can place (optional): [e.g. supervisors, drivers, technicians; default: any role]
- Territory (optional): [country or metro, e.g. United States of America; default: global]
- Our firm (optional): [e.g. Tailspin Talent Partners]

STEPS (about 11 lookups)
1. Find the client by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me.
2. The client's top 25 job titles in the territory, last 12 months, with monthly counts. Merge level and part-time variants (II, senior, "pt") into role groups; keep seasonal titles separate; drop non-jobs.
3. Label groups "ours" (roles we fill), "out of scope" (outside our desk) or "open". Coverage = "ours" postings ÷ all 25 titles' postings.
4. Growth: the same titles, previous 12 months, both from the client-filtered postings search; a title missing from a full earlier top-25 list is "unknown". Under 30 postings in both windows: "too few"; none earlier: "new".
5. Map the top 5 open groups to Draup roles (flag AI-suggested matches); pull their hiring difficulty in one lookup (country level if the metro is empty).
6. Where: the client's sites for the function holding most open postings (up to 25, re-ranked by postings); then the top titles at the top 2 sites.
7. Incumbents: talent-acquisition vendors: pull up to 40, sort by engagements yourself; total, top 5, how many have 1–2 engagements, our firm if listed. Flag broad outsourcing partners: their count may include non-recruiting work.
8. Score each open group (editable defaults): Volume 2/1/0 by rank third of postings; Growth 2 at +20% or more, 1 from −20% to +20%, 0 below; Difficulty 2 High or Very High, 1 Moderate, 0 Low. Unknowns score 0 (marked); two unknowns can't rank first. First match wins: Lead with (5–6), Pitch next (3–4), Watch (0–2). Ties: more postings first.
9. Angle, first match wins: our firm in the top 5 vendors → extend scope; one vendor with 30%+ of engagements → complement it; 8+ vendors, most on 1–2 engagements, none with 20% → consolidate; a top-5 open group at Very High difficulty → specialist; an open group with over half its postings in 3 months → surge capacity; else → volume.

OUTPUT
- Bottom line: 2 sentences: biggest open group, our coverage share, the angle.
- Recommended next step: one action, owner, date and the data point behind it; name a function or title, never a person.
- "Open roles ranked": Role group | Postings (12 mo) | Growth vs prior 12 mo | Difficulty (band) | Verdict. Top 5.
- "Who's already there": Vendor | Engagements | Delivery locations | Type. Top 5 plus total.
- "Where": up to 3 sites with postings and open groups seen.
- "Upsell pitch": the angle, then 3 talking points (fact, number, window → our offer).
- Gaps: no requisitions, fill rates, supplier lists or rate cards.
- Detail: all groups with labels; full vendor list.

RULES
- Never claim a vendor fills a particular role; the client's subsidiaries and in-house recruiting arms aren't vendors.
- If "ours" plus the top 5 open groups fell over 30% year on year (editable default), lead with that and pitch fewer, harder roles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the nearest name, else write "Not in Draup"; never drop an item silently.
- Put the window and unit on every number. If a step is empty or odd, say so and try one fallback; never fill gaps from memory or outside sources.
- Postings cover about 12 months; edge months are partial; they carry no pay.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, with its main driver; one location per lookup.
- Outsourcing engagements are Draup-derived records, not contracts: use counts and vendor names, not headcount.
- Keep to about 500 words, 2 tables up front. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Grow [Client]: its top 25 posted titles in [Territory], which we already fill ([Roles we already fill]), the open role groups ranked by postings, growth and difficulty, sites behind them, incumbent recruiting vendors, our coverage share and an upsell pitch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For [role group], which other employers post it in [client's top site]? Top 10, staffing firms flagged, so we can reuse the same talent pool.
```

```text
Run "When a client's hiring peaks" for the top 3 open role groups so we time the ask before their busy season.
```

```text
What base pay should we quote for [role group] in [site]? Show the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
```

```text
Draft a 150-word note to our sponsor proposing a pilot on the top open role group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Clients often post one job under several titles (part-time, shift, level); merge them before judging volume, or the biggest opening can hide in the long tail.
- Opening a business review with your coverage share frames the conversation around the roles you don't yet fill.
- Roles next to the ones you already fill (supervisors over the handlers you place) are often the easiest upsell: the client already trusts your sourcing in that pool.
- A bench of many one-engagement suppliers is often the easiest place to win extra scope; one large partner usually means pitching a complement, not a replacement.

## Related prompts

- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Is a client bringing recruiting in-house?](../../prompts/13-company-workforce/recruiting-insourcing.md): A renewal-risk read for an RPO or staffing account: whether the client's own recruiting team is growing (recruiter postings, HR team movement, HR sites), what its HR priorities say about internal hiring, how many recruiting vendors it still uses, and a verdict with the evidence.
- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your territory over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `accounts_hiring_demand_category_v3`, `talent_demand_visualize_job_title_v3`, `search_talent_entities_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_account_key_locations`, `get_outsourcing_engagement_details`

Status: **tested live**. Prompt id: `company-grow-account`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
