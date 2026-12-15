[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Brand problem or pay problem?

> **For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Exits to one rival keep coming up for one role and leadership is debating a pay review against a brand or retention campaign. Use "Does brand explain losing people to rivals?" instead to find which employers you lose people to and test brand across several of them, and "Benefits rivals advertise for a role" when the question is the benefits line-up. | Talent Acquisition Leader, Total Rewards & Compensation, CHRO & HR Leadership, HR Business Partner | Everyone | 4–6 min | Employer brand, Pay & rewards, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com · agency: your client's website |
| `[Rival]` | Optional: fourthcoffeehealth.org (blank = the employer we lose most people to in the metro) |
| `[Role]` | Registered Nurse |
| `[Metro area]` | Charlotte |
| `[Context]` | Optional: nurse exits to the rival doubled this year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards and employer-brand advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Rival (optional): [one website, e.g. fourthcoffeehealth.org; blank = our top local destination]
- Role: [e.g. Registered Nurse]
- Metro area: [one metro, not a country, e.g. Charlotte]
- Context (optional): [e.g. "exits to the rival doubled"]

STEPS
1. Resolve the companies by website (wrong organisation, subsidiary or loose name match: retry by name, show both, ask me), the role and the metro; say which were used.
2. Pull our talent flow by company in the metro (12 rows, by moves out); drop our own units and bulk moves; merge duplicates. No Rival given: take the top destination. Record moves with the Rival.
3. Pull market base pay for the role in the metro (median, 10th–90th, confidence, salaries), then base pay by employer, keeping only our row and the Rival's.
4. Pay gap = Rival's median minus ours, as % of ours. Pay signal, first match wins: "Unknown" = a row missing, under 30 salaries, or equal to the market median; "Behind" = Rival 5%+ higher; "Ahead" = we are 5%+ higher; else "Level".
5. Pull company-level brand scores for both, one per request. "Brand gap" = the Rival leads by 0.3+ on 2+ of our 5 highest-weight Solid themes other than Compensation. Note Compensation separately.
6. Verdict, first match wins: Behind = "Pay problem" (add "brand too" with a Brand gap); Brand gap = "Brand problem" (add "confirm pay internally" if Unknown); Unknown with the Rival 0.3+ higher on Compensation = "Pay problem likely"; Unknown = "Unclear"; else "Neither: look at schedules, location, role design".

OUTPUT
- Bottom line: 2 sentences: the verdict and what to fund (pay review, brand campaign or neither).
- Recommended next step: who does what by when, and the deciding figure.
- "Pay": Employer | Median base pay (local, USD) | Salaries | Gap to market. Us, the Rival, then the market (10th–90th, confidence).
- "Brand": Theme | Us | Rival | Gap | Our weight. Compensation first, then up to 5 themes the Rival leads.
- Gaps: what Draup lacks (bonus, shift pay, why people leave); check our pay, offer declines, exit interviews.
- Detail: moves with the Rival (in, out, net, window); flow rows removed; both companies' themes.

RULES
- Compensation ratings are sentiment, not pay levels.
- Solid = weight 30+ and 0.5%+ of total theme weight; gaps under 0.3 are ties; bulk move = 100+ moves one way, under 10% back (set aside, say so). These and the 5% and 30-salary cut-offs are editable defaults.
- Under 30 moves with the Rival: counts only. Write "consistent with", never "because".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, role and place came back. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Show how many salaries each employer figure rests on; under 30 is indicative only.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Metro area], is losing people to [Rival] a pay problem or a brand problem? Put Draup employer base pay and the market range next to the brand themes where [Rival] leads [Our company]; give one verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the market base pay for [Role] in [Metro area] by experience band so I can see where our range falls behind. Base pay only: not bonus, equity or total compensation.
```

```text
Run the same check against our second-biggest destination in [Metro area].
```

```text
Build a "Recruiter pitch card against a rival" against [Rival] for [Role].
```

```text
Draft a 200-word note for our CHRO recommending a pay review, a brand campaign or neither, with the two figures behind it.
```

## Tips for better results

- Employer pay in Draup rests on reported salaries: large local employers usually have enough, smaller ones often don't, so check the salary count before reading the gap.
- Run it for the metro where the exits happen; pay by employer across a whole country mixes very different local markets.
- A "Neither" verdict is useful too: exits that neither pay nor brand explain often trace to schedules, commute or role design, which exit interviews can confirm.
- Before asking for budget on a "Pay problem" verdict, check your own offer and pay data; Draup shows base pay only.

## Related prompts

- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
