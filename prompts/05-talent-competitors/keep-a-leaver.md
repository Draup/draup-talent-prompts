[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Keep an employee leaving for a rival

> **A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When an employee (or their manager) tells you they plan to leave for a named employer, and you have a day or two to decide what to do. Use "Counter a competing offer" for a candidate who has not joined yet, "Is a rival targeting our team?" if several people are leaving for the same company, and "Does brand explain losing people to rivals?" for the brand picture across all your leavers. | HR Business Partner, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Pay & rewards, Talent flow, Employer brand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Employee code]` | EMP-1042 |
| `[Role]` | Software Development Engineer |
| `[City]` | Hyderabad |
| `[Years of experience]` | 6 |
| `[Current base]` | INR 2,600,000 |
| `[Destination employer]` | microsoft.com |
| `[Their offer (optional)]` | INR 3,300,000 |
| `[Criticality]` | High: leads the payments platform rewrite |
| `[Our band maximum (optional)]` | INR 3,200,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my retention adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Employee code: [internal code, never a name, e.g. EMP-1042]
- Role: [e.g. Software Development Engineer]
- City: [e.g. Hyderabad]
- Years of experience: [e.g. 6]
- Current base: [annual, local currency, e.g. INR 2,600,000]
- Destination employer: [website, e.g. microsoft.com]
- Their offer (optional): [base, e.g. INR 3,300,000]
- Criticality: [High, Medium or Low, e.g. High: leads a key rewrite]
- Our band maximum (optional): [e.g. INR 3,200,000]

STEPS
1. Find both companies by website; if a match is a subsidiary or another organisation, retry by name, ask me. Resolve the role (nearest Draup role) and city.
2. Market pay for the role in the city (median, 10th–90th, confidence, salaries), then the modelled median for years −1 to +1. Base ratio = base ÷ band median; offer gap = offer ÷ base − 1.
3. The destination's pay for this role (city, else country) with its salary count; if none, write "Not in Draup" and treat band median to 90th percentile as the likely offer zone.
4. Our job moves with the destination (exact name in quotes), latest tracked 12 months: whole company, my city, the employee's band. Read its row only: exits, hires, net.
5. Company-level brand scores for both: themes where either side leads by 0.5+ (editable default), ignoring themes with few mentions.
6. Decide, first match wins (editable defaults):
   a. Criticality Low: "Let go".
   b. Offer above the 90th percentile or our band maximum: "Let go", or "Escalate" if criticality is High (an exception counter needs leader sign-off).
   c. Base ratio under 0.90: "Counter" to the band median, capped at our band maximum (to the offer only if within the 90th percentile).
   d. Destination leads on 2+ themes we can act on (career, leadership, recognition, learning, flexibility): "Retain without a counter" via a stay conversation on them.
   e. Offer gap 15% or under, criticality High: "Counter" up to the offer, capped at the 90th percentile and band maximum.
   f. Else: "Retain without a counter", pay review next cycle.
   No offer skips b and e; under 300 reviews skips d; low-confidence pay skips c: say so.

OUTPUT
- Bottom line: 2 sentences: the call and why.
- Recommended next step: who does what by when and the number behind it.
- "Pay position": Measure | Local | USD | vs band median. Rows: base, offer, band median, market 10th / median / 90th, destination (salaries).
- "Why they may go or stay": Theme | Us | Destination | Gap. Top 3 each way; review counts in heading.
- Talking points: 3, each tied to a number above.
- Gaps: Draup can't see bonus, equity or manager issues: ask what matters most.
- Detail: moves with the destination, windows, skipped tests, names used.

RULES
- Employee code only: never ask for or repeat a name; keep pay inside HR.
- Destination pay under 3 salaries is anecdotal and never decides the call.
- "Net taker" only if our exits to it are 10+ and at least twice our hires from it (editable default): put it in the bottom line; under 30 moves, say "small sample".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name and say which was used; retry once with Draup's closest spelling. A missing row means no match or no data, not zero: say so and write "Not in Draup".
- Put the window and unit on every number; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- An experience-band figure is a modelled median, with no range.
- Talent flow counts job moves, not people, in the 12 months ending about 3 months ago: print the window; no percentages under 30 moves.
- Brand scores are Draup's 0–10 index from employee reviews: show review counts; under about 300, call it directional. Never quote reviews.
- About 400 words including tables; at most 2 tables up front (5 columns, 10 rows).
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Employee code], a [Role] in [City] with [Years] years on [Current base], is leaving for [Destination]. From Draup pay, job moves and brand scores, should we counter, retain without a counter or let go? Give three talking points.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write the three talking points as a short script for the manager's conversation this week.
```

```text
Run the same check for the other two people in this team most likely to get a similar approach, using their codes.
```

```text
Run "Is a rival targeting our team?" for this destination and our key titles in this city.
```

```text
Draft a one-paragraph note to the business leader explaining the call, with no pay figures.
```

## Tips for better results

- Act within a day or two; a counter made after the employee has accepted elsewhere usually fails.
- Draup rarely has many salaries for a single employer and role, so the market range is often a better guide to the likely offer than the destination's own figure.
- Counters that fix pay alone often buy only a few months; pair any counter with the career or manager theme where the destination scores higher.
- If several people leave for the same company within a quarter, treat it as a team issue rather than case by case.

## Related prompts

- [Is a rival targeting our team?](../../prompts/05-talent-competitors/targeting-our-team.md): An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.
- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Counter a competing offer](../../prompts/03-pay-benchmarks/counter-offer.md): A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `get_base_pay_compare_roles_v3`, `get_talent_base_pay_by_companies_roles`, `accounts_talent_flow_insights_companies_v3`, `accounts_talent_flow_top_metrics_v3`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `rivals-keep-a-leaver`.

</details>

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
