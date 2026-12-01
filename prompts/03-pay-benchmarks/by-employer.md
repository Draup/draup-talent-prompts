[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Who pays most for this role

> **Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're losing candidates to specific employers, or a hiring manager asks what a rival pays across the market. Use "Counter a competing offer" when one candidate holds a specific rival offer. Use "Is our posted pay range competitive?" to compare with the pay ranges rivals advertise in job postings, and "Pay range for one role and city" for the market benchmark alone. | Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Place]` | New York (or a country, e.g. Germany) |
| `[Competitors]` | Optional: Woodgrove Bank, Capital One, Fabrikam Bank |
| `[Minimum salaries]` | Optional: 3 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- Place: [one city or country, e.g. New York]
- Competitors (optional): [up to 5 employers, e.g. Woodgrove Bank, Capital One, Fabrikam Bank]
- Minimum salaries (optional): [salaries needed to rank an employer; default 3 for a city, 30 for a country]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Pull the market benchmark for Role in Place: median, 10th and 90th percentiles, confidence and reported salaries.
3. Pull Draup's employer pay list for Role in Place, with salaries per employer. Keep only employers with at least Minimum salaries, plus my Competitors whatever their count. If the list is too long to read in full, say so and report Competitors and the biggest evidence base first.
4. If Place returns no employer data, say so and try the country once; then label every employer figure "national" and measure vs market against the country benchmark.
5. Match Competitors to employer names in the list; say which matched. Absent means not in Draup's list, not zero: retry once with the parent or main brand.
6. Clean before ranking:
   - Set aside staffing, recruitment and contractor firms (judge by name too; an industry tag can miss them): their figures reflect placements, not their own staff.
   - Flag employers that don't plausibly employ this role here, or whose salary count far exceeds plausible headcount.
   - Keep business units separate, but say when two rows belong to one group.
   - A figure exactly equal to the market median, 10th or 90th percentile = filled-in value: mark it "not employer-specific", unranked.
7. Rank the remaining employers by median; vs market = employer median ÷ market median − 1.

OUTPUT
- Bottom line: 2 sentences: who pays most on solid evidence, and where my competitors sit against the market.
- Recommended next step: one action with an owner and a date (e.g. "recruiter leads with the gap to [Competitor] in the next three screens"), and the number behind it.
- "Your competitors" table (if Competitors given): Competitor | Median (local) | vs market (%) | Salaries | Evidence (solid 30+, indicative 3–29, anecdotal under 3; editable default).
- "Top-paying employers" table: Employer | Median (local) | vs market (%) | Salaries | Industry. Top 10 by median among employers meeting Minimum salaries.
- "Biggest evidence base": the 5 employers with the most salaries and their medians.
- Gaps: reported salaries, not offers; no level split by employer; check what candidates tell you in offer conversations.
- Detail: staffing firms set aside, rows excluded and why, USD equivalents.

RULES
- Never place an anecdotal row in the top-10 table; show it only under competitors, labelled.
- Employer rows have no range: compare medians only.
- Fewer than 5 employers meeting Minimum salaries: say the employer view is thin; lean on the market benchmark.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Employers paying most for [Role] in [Place] per Draup: median base pay and salaries behind each, anecdotal rows (under 3 salaries) flagged, staffing firms set aside, [Competitors] placed against the market median. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same list for [Second place] and tell me which employers pay above market in both.
```

```text
Run "Is our posted pay range competitive?" for the same role and place.
```

```text
Run "Benefits rivals advertise for a role" for [Competitor] so I can see the full offer, not just base pay.
```

```text
Write a recruiter talking point for candidates coming from [Competitor], using only the base-pay gap. Check your Draup licence before sharing Draup data outside the company.
```

## Tips for better results

- Large markets return hundreds of employers; naming 3–5 competitors keeps the answer focused on who you actually lose candidates to.
- Employers with many salaries are steadier benchmarks than the top payers, which often rest on small samples.
- If a city's employer list is thin or empty, try the country: the list is longer, but check that each employer really has staff there.

## Related prompts

- [Counter a competing offer](../../prompts/03-pay-benchmarks/counter-offer.md): A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- [Is our posted pay range competitive?](../../prompts/03-pay-benchmarks/posted-range-check.md): How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
