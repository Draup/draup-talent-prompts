[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Why candidates turn down our offers

> **For one role and city: our offer against the market and against the employers candidates chose instead, the terms those employers advertise that we don't, their brand edge on the themes that matter, and a Pay, Terms or Brand verdict on the main reason offers are declined.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Offer acceptance for one role is slipping, or decline notes keep naming the same two or three local employers. Use "Counter a competing offer" for a single candidate with an offer in hand, "Brand problem or pay problem?" when the issue is employees leaving for one rival rather than candidates declining, and "Market problem or our process?" when declines are only one of several slow funnel stages. | Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Pay & rewards, Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[City]` | Nashville |
| `[Our offer]` | USD 84,000 |
| `[Where decliners went]` | vumc.org, hcahealthcare.com |
| `[Our company]` | northwindhealth.example |
| `[Decline reasons logged (optional)]` | pay 40%, schedule 25%, other offer 20% |
| `[Beyond base (optional)]` | USD 10,000 night sign-on bonus, tuition support |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-acquisition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job losing offers, e.g. Registered Nurse]
- City: [metro area, e.g. Nashville]
- Our offer: [typical annual base offered, e.g. USD 84,000]
- Where decliners went: [up to 3 employers' websites from your decline notes, e.g. vumc.org, hcahealthcare.com; or "unknown"]
- Our company: [your website, e.g. northwindhealth.example — skip if you ran the start-here prompt]
- Decline reasons logged (optional): [e.g. "pay 40%, schedule 25%, other offer 20%"]
- Beyond base (optional): [what we offer, e.g. "USD 10,000 night sign-on bonus, tuition support"]

STEPS
1. Resolve Role, City and each employer. After a website lookup, check the name returned is the one I meant; if not, retry once by name, show both and ask me. Employers unknown: use the 3 in-house employers posting most for Role in City (last 12 months), and say so.
2. Market pay for Role in City: median, 10th–90th percentile, salaries, confidence. Place Our offer in that range with its % gap to the median.
3. Employer pay for Role in City: for each named employer, merge local divisions Draup lists separately (say which); show median and salaries. Systems not operating in City: flag as likely remote or travel pay; leave out. A named employer with no pay row for City: write "Not in Draup for this city"; don't pull country-wide employer lists (very long) unless I ask.
4. Terms: share of each named employer's postings for Role in City (last 12 months; base = that employer's posting count for Role in City over the same window) mentioning sign-on bonus, relocation, education assistance, flexible hours or child care.
5. Brand: index and review count in City for each named employer and Our company (company level if under about 300 local reviews, labelled); compare Compensation, Work Design & Flexibility, Career Advancement, Work Environment & Safety, Learning & Skill Development.
6. Verdict per lever, first match wins (editable defaults):
   - Pay: "Unclear" if market confidence is Low and no named employer figure rests on 30+ salaries; "Behind" if Our offer is under the market 10th, more than 5% under the market median, or more than 5% under a named employer's median resting on 30+ salaries; "Level" within 5% of every figure used; else "Ahead". Employer figures on under 30 salaries, or missing, are shown but never decide the verdict.
   - Terms: "Unknown" if I gave nothing beyond base; "Behind" if a named employer mentions a benefit we lack in 25%+ of its postings; else "Level".
   - Brand: "Directional" if reviews are thin; "Behind" if a named employer is 0.5+ higher on Compensation or on 2+ of the five sub-scores (editable default); else tie.
7. Main reason: the first "Behind" lever in the order Pay, Terms, Brand (the three gaps are in different units, so don't compare their sizes). None behind: point to offer speed, schedule fit or interview experience.

OUTPUT
- Bottom line: 2 sentences: the likeliest market reason for declines and what it means for our offers.
- Recommended next step: one change (who, what, by when) and the number behind it.
- Table "Our offer vs the employers candidates choose": Employer | Median base, USD (salaries) | Gap to our offer % | Terms they mention more | Brand edge.
- "Three levers": Pay, Terms, Brand: verdict and one line of evidence each.
- Decline reasons (if given): one line on where they match the data.
- Gaps: no offer, acceptance or bonus amounts in Draup; a benefit mention is not its value; city brand scores lean on the largest local workforce (branch, store or ward staff), so read them with care for office roles.
- Detail: sub-scores; benefit shares.

RULES
- Employer pay mixes all experience levels: for a junior offer, say the gap overstates the problem.
- Benefit shares use each employer's own posting count as the base; never divide across employers.
- Never quote individual reviews.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation. Employer pay shows its salary count; under 30 is indicative only and must not drive advice.
- Job postings cover about the last 12 months; leave out job boards and aggregators, flag staffing firms.
- Employer-brand scores are Draup's 0–10 index from reviews: show the review count; under about 300 reviews or missing sub-scores = directional.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Candidates for [Role] in [City] decline our [Our offer] offers for [employers]. Compare our offer with market and their pay, the benefits they advertise and their brand scores: is pay, terms or brand the main reason?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a one-page note to Total Rewards proposing the offer change, with the market and employer figures behind it.
```

```text
Rewrite our job-ad benefits section to lead with the terms where we match or beat these employers. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Recommend an offer range for a req" for this role at 2, 5 and 8 years so offers follow experience rather than one flat figure.
```

```text
Run the same check for our next most-declined role in this city.
```

```text
Turn this into a three-bullet update for the CNO and CHRO.
```

## Tips for better results

- Bring at least a quarter of decline notes; the employers candidates name are often a better input than a guess at your rivals.
- Employer pay mixes all experience levels, so a large gap on a junior offer often shrinks once you compare like for like.
- Sign-on bonuses are mentioned in postings far less than core benefits; a rival that does advertise one widely is usually signalling a hard-to-fill unit.
- If no lever comes out behind, look at offer speed and schedule fit before raising pay.

## Related prompts

- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Keep an employee leaving for a rival](../../prompts/05-talent-competitors/keep-a-leaver.md): A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.
- [Counter a competing offer](../../prompts/03-pay-benchmarks/counter-offer.md): A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `get_base_pay_compare_roles_v3`, `get_talent_base_pay_by_companies_roles`, `talent_demand_top_companies_v3`, `talent_demand_top_benefits`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `rivals-offer-declines`.

</details>

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
