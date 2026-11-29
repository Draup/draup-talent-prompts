[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Retention brief for a team's manager

> **A one-page brief a people manager can use before stay conversations: how hard the market is pulling at the team's main role in its city, who could recruit the team, where its pay sits, where our people have gone, the brand themes we win or lose on, a High, Elevated or Normal pressure call and five talking points.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a manager's stay conversations, a talent review for one critical team, or after a couple of resignations in the same team. Use "Rank our teams by attrition pressure" to decide which of several teams needs this first, "Keep an employee leaving for a rival" when one person has already resigned, and "Is a rival targeting our team?" when one named rival is the worry. | HR Business Partner, Talent Acquisition Leader, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Hiring difficulty, Hiring demand, Pay & rewards, Talent flow, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Team's main role]` | Embedded Software Engineer |
| `[Team's city]` | Detroit |
| `[Team's median base pay (optional)]` | USD 132,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my HR business partner preparing a manager for retention conversations. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Team's main role: [e.g. Embedded Software Engineer]
- Team's city: [e.g. Detroit]
- Team's median base pay (optional): [one figure for the team, not individuals, e.g. USD 132,000]
- Context (optional): [e.g. "two resignations to carmakers"]

STEPS
1. Find our company by website; if the match is another organisation, a subsidiary or fuzzy, retry by name, show both and ask me. Resolve the role (nearest Draup role if needed; say so) and the city.
2. Market heat: hiring difficulty for the role in the city, with drivers; monthly city postings for the last 24 complete months, last 12 vs previous 12.
3. Who could recruit the team: the 20 employers posting most for the role in the city, last 12 months, job boards excluded (also drop any job board that still appears by name). Flag staffing, engineering-services and IT-services firms and mis-matched names ("check postings"); keep the top 8 hiring for themselves.
4. Pay: median base pay for the role in the city; a team median I gave as % of it.
5. Where our people go: pick the 1–3 of our job families closest to the role (Draup's exact names); if none of our most common families fits, search Draup's family names and say which you used. Pull our top 10 destinations for them, latest 12 tracked months, in the team's country; if none has 10+ exits, rerun over 36 months and label it. If the country is still too thin, say so and rely on postings; show whole-company destinations only labelled "company-wide, mostly other countries", never as this team's rivals. Merge a destination's own units before ranking (e.g. a company and its cloud arm) and say so. Remove our parent, subsidiaries, own-brand units, one-way bulk flows (hundreds out, almost none back: a spin-off or transfer), "Self Employed" and universities.
6. Brand: company-level scores for us and one rival (top in-house destination with 10+ exits, else the largest in-house poster). Themes where either side leads by 0.5+ (editable default), ignoring themes with under 1% of the company's theme mentions (editable default).
7. Pressure call (editable; first match wins):
   - "High": postings Heating and (difficulty High+ or team pay under 95% of median).
   - "Elevated": any one of those three.
   - "Unknown": two or more missing; never Normal.
   - "Normal": none of the three; if one is missing, say which (e.g. "Normal, pay not checked").
   Heating = postings up 10%+, Cooling = down 10%+, else Flat.

OUTPUT
- Bottom line: 2 sentences: how hard the market pulls at this team and the manager's first move.
- Recommended next step: one action (who, what, by when) and its number.
- "Market pull on your team": Measure | Value | What it means. Rows: difficulty (band, top driver); postings trend (%); median base pay (local, USD, 10th–90th); team pay vs median; pressure call.
- "Who could recruit your people": Employer | Postings (12 months) | Type | Our exits to them. Top 8 in-house; then a count of staffing and services firms.
- "Five stay-conversation points": each tied to one number above; no pay promises without budget.
- Gaps: Draup can't see this team's engagement, individual pay or exit reasons; brand scores cover the whole company, not this team, and at manufacturers they often lean on plant and hourly staff reviews, so read them with care for engineers.
- Detail: drivers, monthly postings, destinations removed, theme scores.

RULES
- If exits to every employer are under 10 even over 36 months, say flows are too thin to name a rival; rely on postings.
- Never name or describe individual employees; team-level figures only.

STANDARD RULES (leave as is)
- Bracketed example still showing: use my saved context or ask me first.
- Check the role, city and company came back in each answer. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Hiring difficulty: Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay, local currency and USD at Draup's rate, 10th–90th percentile, confidence and salaries (under 30 = indicative; Low confidence = placeholder, never rated on). Base pay only: not bonus, equity or total compensation.
- Postings: last 12 months; job boards out, staffing flagged, duplicates merged.
- Talent flow counts job moves, not people: print the window. No percentages on fewer than 30 moves.
- Brand scores are Draup's 0–10 index from employee reviews: show the review count (under about 300 = directional; gaps under 0.5 = tie); scores only, never quote reviews.
- Keep to about 550 words including tables; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Retention brief for my [role] team in [city] at [company]: hiring difficulty, postings trend, top local employers, market pay vs team median [pay], where our people go, brand vs top rival, pressure call, five talking points.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the five talking points into a one-page guide the manager can take into each stay conversation.
```

```text
Run the same brief for my team's second role and show both side by side.
```

```text
Price the pay fix: what would it cost to move the team's median to the market median, by currency?
```

```text
Run "Is a rival targeting our team?" for the top in-house employer in the list.
```

```text
Turn this brief into one slide for the division head.
```

## Tips for better results

- Give the team's median pay rather than individual salaries: it keeps the brief shareable with the manager.
- Brand scores are company-wide; a manager's own team experience often matters more, so use them to pick themes, not to promise change.
- For mid-size companies, flows for one function are often thin; the postings and pay sections usually carry the brief.
- Re-run each quarter before talent review so the pressure call is current.

## Related prompts

- [Rank our teams by attrition pressure](../../prompts/05-talent-competitors/team-attrition-pressure.md): Your 3–5 teams ranked by external pull: each team's exits and attrition rate against your local or company-wide baseline, the company taking the biggest share of its leavers, whether the market for its main role is heating up, and a High / Elevated / Normal pressure call.
- [Is a rival targeting our team?](../../prompts/05-talent-competitors/targeting-our-team.md): An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Check staff pay against market](../../prompts/03-pay-benchmarks/staff-market-check.md): For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_visualize_job_post_ym`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_insights_companies_v3`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `rivals-team-retention-brief`.

</details>

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
