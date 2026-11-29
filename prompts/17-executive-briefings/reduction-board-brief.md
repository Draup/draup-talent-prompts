[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Workforce reduction brief for the board

> **A board brief for a planned reduction: how easily the local job market can absorb each affected role (postings, share, employers hiring, pay), how peers handled recent reductions as reported, your employer-brand exposure, and the conditions the board should set.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When the board or ExCo must approve a planned reduction or site closure and wants the external picture first. Use "Where can our affected staff find work?" for the detailed outplacement map with adjacent roles, "Redeployment memo for roles at risk" to make the case for moving people internally first, and "Layoff tracker for an industry or region" for layoffs across a market. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | News signals, Hiring demand, Pay & rewards, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Affected roles and places]` | 120 Customer Service Representatives in Manchester, 40 Accountants in Leeds |
| `[Industry and country]` | Banking & Financial Services, United Kingdom |
| `[Peers for precedent (optional)]` | Barclays, Lloyds Banking Group, NatWest Group |
| `[News window (optional)]` | 180 days |
| `[Context (optional)]` | voluntary scheme first; consultation starts in February |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my HR strategy lead writing a board brief on a planned workforce reduction. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Affected roles and places: [up to 3 pairs with numbers, e.g. 120 Customer Service Representatives in Manchester, 40 Accountants in Leeds]
- Industry and country: [e.g. Banking & Financial Services, United Kingdom]
- Peers for precedent (optional): [up to 3, e.g. Barclays, Lloyds Banking Group, NatWest Group]
- News window (optional): [default 180 days, since reductions are planned over quarters]
- Context (optional): [e.g. "voluntary scheme first; consultation starts in February"]

STEPS
1. Find our company by website; if it returns a subsidiary or different organisation, retry once by name, show both and ask me. Resolve each role, place (metro) and peer.
2. Precedents: layoff news in the window for our industry in the country, plus the peers and us (one or two lookups). One row per company and event: date, size as reported, stated reason and approach (voluntary, phased, site closure) where stated.
3. Per pair: job postings for the role in the place, last 12 months, all industries summed (one lookup); share = affected people ÷ postings × 100.
4. Per pair: top 15 employers posting for the role there, last 12 months. Drop us, keep the top 5 in-house; staffing firms are temporary routes.
5. Per place: median base pay for the affected roles (one lookup per place).
6. Our employer-brand score: the 0–10 index, review count, and the Leadership & Management, Career Advancement and Work Environment & Safety sub-scores.
7. Outlook per pair (editable defaults; first match wins): under 30 postings = "Thin"; share 10%+ = "Tight"; 3–10% = "Workable with support"; else "Absorbable".
8. Overall: 2+ Tight or Thin pairs = "High local impact: phase it and fund outplacement"; one = "Mixed: targeted support for that pair"; else "The local market can absorb it".

OUTPUT
- Bottom line: 2 sentences: how hard the local markets will be for the people affected, and what the board should require before approving.
- Recommended next step: one action (owner, what, by when) and its number.
- "Local absorption": Role, place | Affected | Postings, last 12 months (share %) | Median base pay | Outlook.
- "Who else is hiring them": top 5 in-house employers per pair (postings); staffing firms in one line.
- "Peer precedents": Company | Date | Size as reported | Stated reason | Approach. Up to 6 rows, peers first.
- "Brand exposure": index (reviews) and the three sub-scores, with the lowest named.
- "Board considerations": 3 bullets: phasing, outplacement and redeployment, reputation.
- Gaps: severance cost, consultation and notice law, union positions, internal redeployment options and our own exit data aren't in Draup.
- Detail: employer lists, pay ranges and confidence, merged or dropped stories.

RULES
- Postings show demand, not guaranteed jobs: never forecast how many people will find work or how fast.
- A peer's approach is precedent, not a recommendation.
- Use neutral language: "roles affected", "colleagues leaving".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name first and say which name was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Pay is annual base pay in local currency: show the currency, the USD equivalent at Draup's rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries, Low confidence or 10th = 90th: indicative only.
- Postings: leave out job boards, flag staffing firms, merge duplicate names before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews, call it directional. Use scores only; never quote or paraphrase individual reviews.
- News: state the window; the company must be the actor; drop duplicates, re-dated and mis-tagged stories; cuts "as reported", noting conflicts. Never output individuals' names.
- Keep to about 600 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Board brief on reducing [Affected roles and places] at [Our company]: local postings and share per role, who else hires them, base pay, peer reductions in [Industry and country] as reported, our brand exposure, and an overall local-impact call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the tightest pair, run "Where can our affected staff find work?" with adjacent roles and pay.
```

```text
Draft a one-page outplacement briefing for the affected colleagues using the employer lists. Check your Draup licence before publishing Draup data externally.
```

```text
Which of our own open roles could take some of these people? Compare their difficulty and pay with the affected roles.
```

```text
Turn the brief into one slide with the board's conditions as the ask.
```

## Tips for better results

- Boards often ask how peers did it; precedent on phasing and voluntary schemes is usually more persuasive than the headline number.
- Run it before consultation starts, so outplacement support is budgeted rather than improvised.
- A role with plenty of postings can still be hard for long-tenured staff to move into; pair this with your own skills data.
- Re-run the brand section six months later to see whether the reduction moved employee sentiment.

## Related prompts

- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Where can our affected staff find work?](../../prompts/09-workforce-planning/outplacement-map.md): An outplacement map for up to 4 roles being cut in up to 2 cities: how many openings exist for each role now and whether demand is rising or falling, the in-house employers hiring it, adjacent roles worth pointing people to, and the local base-pay range, with a Tight/Workable/Absorbable outlook per role and city.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `build_news_filters_v3`, `get_signal_news_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `exec-reduction-board-brief`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
