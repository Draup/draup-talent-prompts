[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay range for one role and city

> **A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need one set of numbers to quote, file or sanity-check: a new req, a band review, a hiring manager who says the market is higher. Use "Recommend an offer range for a req" when you need offer points for a specific candidate, "Pay by years of experience" when seniority matters more than the overall range, and "Price a role we've never hired" when the title is new and Draup's own figure may be thin. | Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Everyone | 1–2 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[City]` | Dublin |
| `[Peer roles]` | Optional: Data Analyst, Machine Learning Engineer |
| `[Context]` | Optional: our band midpoint for this role is EUR 72,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- City: [a metro or country, e.g. Dublin]
- Peer roles (optional): [up to 3 roles to sanity-check against, e.g. Data Analyst, Machine Learning Engineer]
- Context (optional): [e.g. "our band midpoint is EUR 72,000"]

STEPS
1. Resolve Role, Peer roles and City to Draup's exact names; say which were used. If a title is not a Draup role, show the 2–3 closest, use the best match and say so.
2. In one lookup, pull Draup's pay for Role and Peer roles in City and in City's country: median, 10th and 90th percentiles, confidence, reported salaries, refresh date and exchange rate.
3. If City returns nothing for Role, write "no city-level pay in Draup", use the country as the benchmark and label every number "country".
4. Quality check each row (editable defaults): under 100 salaries = thin; a 10th percentile under 40% of the median or a 90th over 2.5 times it = range unreliable, so lean on the median; a 10th and 90th equal to the median = no usable range.
5. City vs national = city median ÷ national median − 1. Beyond ±10% (editable default), a national pay structure will under- or over-pay in this city: say which.
6. If Context gives a number, place it: below the 10th percentile, 10th to median, median to 90th, or above the 90th; and as a % of the median.

OUTPUT
- Bottom line: 2 sentences: the median and range to quote, and whether the data is solid enough to use.
- Recommended next step: one action with an owner and a date (e.g. "comp lead moves the band midpoint to the market median before Friday's review"), and the number behind it.
- "Benchmark" table: Measure | Local currency | USD | Note. Rows: 10th percentile, Median, 90th percentile, National median, City vs national (%). Note: confidence, salaries behind it, refresh date.
- "Peer check" (only if Peer roles given): Role | Median (local) | Median (USD) | vs Role (%) | Confidence.
- "Where your number sits" (only if Context has a number): one line.
- How to use it: 3 bullets: what to put in the req, what to tell the hiring manager, when not to rely on it.
- Gaps: only the 10th, 50th and 90th percentiles; no pay history; compare with your recent offers, acceptance rates and any salary survey you license.
- Detail: exchange rate, refresh dates, country-level rows.

RULES
- Round local pay to the nearest 100 and USD to the nearest 1,000; percentages to one decimal place.
- Never average Role with Peer roles, and never blend city and country figures into one number.
- A peer role paying clearly more than Role gets one line if candidates may prefer that title.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 350 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup base pay for [Role] in [City]: median, 10th–90th percentile, confidence and salaries behind it, in local currency and USD, plus the national median and [Peer roles] side by side. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Pay by years of experience" for this role and city so I can see the junior-to-senior ladder.
```

```text
Show the same benchmark for [Role] in [Second city] and the gap between the two cities.
```

```text
Run "Who pays most for this role" in the same city and tell me which employers pay above the 90th percentile.
```

```text
Write a three-line pay note for the hiring manager with the median, the range and the confidence level.
```

## Tips for better results

- Use the role name Draup uses; if your internal title is unusual, enter the closest common title and check which Draup role it lands on.
- A HIGH-confidence figure resting on thousands of salaries is safe to quote; a LOW one is often better used as a direction than as a number.
- The national median is a quick sanity check: a city well above it often needs its own differential.

## Related prompts

- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
