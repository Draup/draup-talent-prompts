[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# People due diligence for a deal

> **An integration-risk scorecard for a buyer and a target: momentum, capability overlap, location overlap, culture gap, HR systems and the employers already recruiting the target's people, rated Low, Medium or High with the evidence.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a deal is rumoured or announced, before integration planning, or when a partner company is up for sale. Use "Is a deal's integration under way?" in the first 12 months after closing, "Talent risk after a rival's acquisition" 6-24 months after a deal closes to track whether the target's people are leaving, and "A company's acquisitions and talent impact" to screen all of a buyer's recent deals. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Company workforce, Talent flow, Employer brand, Business context, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Buyer]` | novartis.com |
| `[Target]` | aviditybiosciences.com |
| `[Deal stage (optional)]` | closed |
| `[Context (optional)]` | a peer's deal; which of the target's people may come to market? |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my M&A people-integration analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Buyer: [website, e.g. novartis.com]
- Target: [website or name, e.g. aviditybiosciences.com]
- Deal stage (optional): [e.g. closed]
- Context (optional): [e.g. "a peer's deal; which of the target's people may come to market?"]

STEPS (first pass: steps 1-4 and 7, about 11 lookups; then offer steps 5-6)
1. Find both companies by website; if a buyer's country unit made the deal, use it and say so. If the target's website lands on the buyer, the profiles are merged: retry by name and say so. If the target lists the buyer as parent, the deal has closed: say so up front; if it lists another parent, say so and don't infer. If a name isn't the company I meant, show both and ask me.
2. Scale, for both: reported headcount, people Draup tracks, hires, exits and net change (flow window).
3. Capabilities: postings by business function, last 12 months, top 5 each. Overlap = in both top 5; target-only = in the target's top 5 only.
4. Locations: the target's top 6 metros by hires, then the buyer's hires and exits in those metros. Target-only = no buyer moves there.
5. Culture, for both: employer-brand score, review count, 5 pillar scores and the 3 largest sub-pillar gaps (skip low-weight ones).
6. HR systems, for both: core HR, applicant tracking and payroll products at High or Medium usage, seen in 18 months.
7. Who recruits from the target: top 15 destinations by exits (flow window); remove the buyer and its units, flagged parents or subsidiaries, and one-way bulk moves (flag them); keep the top 8; plus moves between the two.

OUTPUT
- Bottom line: 2 sentences: overall risk (Low, Medium, High) and the biggest driver.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Risk scorecard": Area | Rating | Evidence. Rows: momentum, capability overlap, locations, culture gap, HR systems, competing employers.
- "Side by side": Measure | Buyer | Target. Rows: headcount (reported, tracked), net change, EVP (reviews), top function, core HR platform.
- Gaps: no pay, retention terms or org charts.
- Detail: function, metro, destination and product tables.

RULES (editable defaults)
- Momentum: High if the target's net change is below -5% of people tracked at the start; Medium from -5% to 0%.
- Capability: High if 2+ of the target's top 5 functions are target-only; Medium if 1.
- Locations (metros with 10+ target hires): High if 3+ are target-only; Medium if 1-2.
- Culture: High if the EVP gap is 0.7+, or compensation, career advancement or leadership differ by 1.0+.
- HR systems: Medium if core HR platforms differ; High if each runs a different suite at High usage.
- Competing employers: High if one destination took 15%+ of the target's exits; Medium at 8-15%.
- Overall: High with 2+ Highs; Medium with 1 High or 3+ Mediums; otherwise Low. An area with no data is "unknown", never Low.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage (tracked ÷ reported) is under 30%. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0-10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
People due diligence for [Buyer] buying [Target]: momentum, capability and location overlap, EVP gap, core HR and recruiting systems, who recruits the target's people; each rated Low, Medium or High, overall risk and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the target-only metros, how many of the target's people sit there and how long have they been at the company?
```

```text
Which roles is the target still hiring for, and do any of them duplicate open roles at the buyer?
```

```text
Run "Talent risk after a rival's acquisition" for this deal once 6 months have passed since closing.
```

```text
Turn the scorecard into a one-page integration briefing for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it before the deal closes if you can: once Draup merges the profiles, pre-deal comparisons get harder.
- Small targets often have few employee reviews, so treat their employer-brand score as a direction to probe in interviews, not a verdict.
- The "competing employers" row is your retention watch-list: those companies already know how to recruit the target's people. If the target's job ads stop while the buyer's jump, hiring has often already been merged.

## Related prompts

- [Is a deal's integration under way?](../../prompts/13-company-workforce/deal-integration.md): For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the buyer, talent-acquisition leader moves (counts only), integration news and an integration stage.
- [A company's acquisitions and talent impact](../../prompts/13-company-workforce/acquisitions.md): Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.
- [Talent risk after a rival's acquisition](../../prompts/05-talent-competitors/acquisition-talent.md): For a deal a rival closed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- [Deals that move talent in my market](../../prompts/15-talent-signals/deals-that-move-talent.md): Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_hiring_demand_category_v3`, `accounts_talent_flow_insights_locations_v3`, `Account_Candidate_Attraction`, `get_account_tech_stack_products_v3`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `company-deal-diligence`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
