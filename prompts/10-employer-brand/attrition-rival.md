[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Does brand explain losing people to rivals?

> **Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Exits to one rival are climbing, or leadership asks why so many people go to a particular employer. Use "Employer brand vs three rivals" instead for a general brand comparison not tied to who you are losing people to. Use "Brand problem or pay problem?" when you already know the rival and role and must choose between a pay review and a brand campaign. | CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent flow, Employer brand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Rival (optional)]` | amazon.com (blank = talent flow decides) |
| `[Job family (optional)]` | Software Developers |
| `[Country (optional)]` | United States of America |
| `[Context (optional)]` | regretted engineering exits doubled |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rival (optional): [website, e.g. amazon.com; blank = talent flow decides]
- Job family (optional): [e.g. Software Developers]
- Country (optional): [e.g. United States of America]
- Context (optional): [e.g. "regretted engineering exits doubled"]

STEPS
1. Resolve companies by website (confirm each is the parent company I meant; if not, retry by name, show both, ask me) and match Job family to our company's exact Draup job-family name; say which names were used.
2. Pull our talent flow by company (Job family and Country if given), sorted by moves out (12 rows); drop our parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, keep the top 5 destinations.
3. Pull our total exits and exit rate (same window and filters), and coverage (tracked workforce at window end vs reported headcount).
4. Test up to 2 destinations: the Rival if given (even outside the top 5), plus the top destination.
5. Pull company-level brand scores for us and each destination: index, reviews, pillars, the 18 themes' scores and weights.
6. For each, list themes where it beats us by 0.3+, Solid on both sides, ordered by our weight.
7. Verdict per destination, first match wins: under 300 reviews = "Directional"; leads on 2+ of our 5 highest-weight Solid themes = "Brand gap likely part of it"; leads on none = "Brand gap unlikely"; else "Mixed" (editable).

OUTPUT
- Bottom line: 2 sentences: who we lose most people to, whether brand plausibly explains it, and what it means for retention.
- Recommended next step: one retention action (who, what, by when) on the top theme gap, and the moves-out figure behind it.
- "Where people go": Destination | Moves out | Moves in | Net | Tested? Top 5, window printed.
- "Why they might go": Destination | Theme where they lead (their score vs ours) | Our weight | Verdict. Up to 6 rows.
- One line: total exits and exit rate (window printed) and coverage.
- Gaps: what Draup lacks (individual reasons, offers, recent months); check internally exit interviews, regretted attrition and counter-offers.
- Detail: the full theme comparison; the flow table.

RULES
- Brand gaps make a reason plausible, not proven: write "consistent with", never "because".
- Under 30 moves out to a destination: counts only, brand test directional. Solid = weight 30+ and at least 0.5% of total theme weight. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Tracked profiles above reported headcount: say the counts are built differently; rates are indicative.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage uses the whole company, never a filtered slice; warn if under 30%. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Who do we lose most people to, and does employer brand explain it? Show [Our company]'s top destinations ([Job family], [Country]), then compare our Draup brand themes with [Rival] and the top destination.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Split the moves out to [Destination] by city to see where it's happening.
```

```text
Run the same check for [another job family] to see whether the pattern holds.
```

```text
Draft a retention brief for our [function] leaders on the top theme gap, in under 200 words.
```

```text
Run "Brand problem or pay problem?" for [Role] in [City] against [Destination] to rule pay in or out.
```

## Tips for better results

- Run it with and without a job family: a company-wide pattern can hide one team's problem, and the reverse.
- A destination that leads only on pay-related themes often points to a compensation review rather than a brand campaign.
- Talent flow is built from profiles, so treat it as a strong signal of where people go, not a complete register of leavers.
- A large one-way flow to a single employer is often an acquisition or outsourcing deal moving a team, not a talent competitor; check before acting on it.

## Related prompts

- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- [Which career stage we lose to rivals](../../prompts/05-talent-competitors/career-stage-losses.md): Your exits to your top 5 talent destinations split by experience band in one view, with each rival's pressure band, its net balance per band and the career stage where rivals take the biggest share of your leavers.
- [Keep an employee leaving for a rival](../../prompts/05-talent-competitors/keep-a-leaver.md): A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_insights_companies_v3`, `accounts_talent_flow_top_metrics_v3`, `accounts_talent_flow_workforce_trends_v3`, `get_account_details_v3`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `brand-attrition-rival`.

</details>

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
