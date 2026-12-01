[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which benefits should we lead with?

> **A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are refreshing job-ad templates, a benefits page or a recruiter script for a role where rivals compete on perks. Use "Turn brand strengths into recruiting messages" instead when you want the full message and copy, not just the benefits line-up. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 4–6 min | Employer brand, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com · agency: your client's website |
| `[Role]` | Store Manager |
| `[Rivals]` | fabrikamgoods.com, tailwindtraders.com |
| `[Place]` | Optional: United States of America |
| `[Context]` | Optional: we added paid parental leave |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com; agency: the client employer — skip if you ran the start-here prompt]
- Role: [e.g. Store Manager]
- Rivals: [2 websites, e.g. fabrikamgoods.com, tailwindtraders.com — skip if you ran the start-here prompt]
- Place (optional): [country or metro area, e.g. United States of America]
- Context (optional): [e.g. "we added paid parental leave"]

STEPS
1. Resolve the companies (check each is the one I meant; if not, retry by name, show both, ask me), role and place to Draup's exact names; say which were used.
2. Count all rivals' postings for the role in one request (last 12 months, Place if given); under 30 is anecdotal.
3. For each rival, pull the benefits in those postings as shares of its role postings, banded against its most-named benefit (many ads list none): 80%+ of that = standard block, 20–79% = frequent, under 20% = targeted (editable defaults).
4. Pull the market-wide list for the role (Place if given).
5. Pull company-level brand scores for us and each rival (one per request); keep five themes' scores and weights: Core Benefits, Well-being & Leave, Work Design & Flexibility, Compensation, Learning & Skill Development.
6. Map benefits to themes where obvious: health and retirement → Core Benefits; leave → Well-being & Leave; flexible or remote work → Work Design & Flexibility; training and tuition → Learning & Skill Development; bonuses → Compensation.
7. Call each area, first match wins: Don't lead = we trail a rival by 0.3+, or our theme is thin (still list rivals' standard ones); Match = a rival advertises it as a standard block; Lead with = we beat every rival by 0.3+ (Solid both sides: weight 30+, 0.5%+ of theme weight); else Optional.

OUTPUT
- Bottom line: 2 sentences: the area to lead with (or none), the one we must match, and what it means for our ads.
- Recommended next step: one action (who updates what, by when) and the data behind it.
- "Benefit line-up": Benefit area | Rival A | Rival B | Market rank | Call. Rival columns: share of postings, last 12 months; up to 8 rows.
- "How employees rate it": Theme | Us | Rival A | Rival B. 5 rows, scores 0–10, review counts in the header.
- Targeted offers: each rival's targeted benefits and the gaps they hint at.
- Gaps: what Draup lacks (benefit values, eligibility, uptake); check internally our terms, cost and legal review.
- Detail: each rival's cleaned benefits (counts, shares); market top 10.

RULES
- Benefits are advertised, not proven; use names, not descriptions.
- Country-specific benefits count only in that country.
- Compensation ratings are not pay levels.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings naming it, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Job postings cover about the last 12 months unless I give dates; count a rival's own postings only.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role], which benefits should [Our company] lead with? Compare what [Rivals] advertise in their postings (standard vs targeted) with how employees rate our benefits, flexibility, pay and learning in Draup.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite our job-ad benefits section for [Role] using this line-up, under 70 words. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat the rival benefit pull for [Metro] only to see whether offers change locally.
```

```text
Run the same line-up for [second role].
```

```text
What base pay does the market show for [Role] in [Place]?
```

## Tips for better results

- Look hardest at targeted benefits: a perk a rival adds to only some of its ads often shows where it struggles to hire.
- A benefit everyone advertises still belongs in your ad; candidates notice when it is missing.
- Benefit patterns differ a lot between frontline and corporate roles, so run one role at a time.
- A rival whose ads rarely list benefits isn't targeting the few it names; check its careers site before reading too much into small shares.

## Related prompts

- [Turn brand strengths into recruiting messages](../../prompts/10-employer-brand/messaging.md): Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Benefits offered to juniors](../../prompts/12-campus-and-early-careers/junior-benefits.md): The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
