[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Price a role we've never hired

> **A starting base-pay benchmark for a new or emerging role in one place: whether Draup has the role itself, the 2–4 closest Draup roles chosen from its role family with the reason for each, their pay and evidence, a blended midpoint and a confidence label.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager wants a role you've never had (a new AI, data or retail-media role, say) and there is no internal pay history. Use "Pay range for one role and city" when the role is already well covered in Draup, and "Which of these roles pays more" to compare roles you already know. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Pay & rewards, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[New role]` | Prompt Engineer |
| `[What the role does]` | writes and tests prompts for our customer-service assistant; Python; works with product and data science |
| `[Place]` | Bengaluru |
| `[Candidate roles]` | Optional: Generative AI Engineer, NLP Engineer |
| `[Context]` | Optional: first two hires; we expect 3–5 years' experience |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation analyst pricing a new role. Use Draup for Talent for every fact.

INPUTS (edit these)
- New role: [the business's title, e.g. Prompt Engineer]
- What the role does: [2–3 lines, e.g. "writes and tests prompts for our customer-service assistant; Python; works with product"]
- Place: [one city or country, e.g. Bengaluru]
- Candidate roles (optional): [Draup roles you think are close, e.g. Generative AI Engineer, NLP Engineer]
- Context (optional): [e.g. "first two hires, 3–5 years' experience"]

STEPS
1. Search Draup for New role. If it is a Draup role, it is the anchor; if not, say so, show the closest roles returned and use the best fit as the anchor.
2. Pull Draup's description and peer roles for the anchor. The peer list is long and not ordered by closeness: pick the 2–4 peers that best fit What the role does, plus any Candidate roles, with one line on why each fits.
3. One lookup for the anchor and chosen peers in Place: median, 10th and 90th percentiles, confidence, salaries and exchange rate.
4. Evidence (in this order, first match wins; editable defaults): no pay = "not in Draup"; placeholder, under 30 salaries, or a 10th under 40% of the median = "weak"; under 100 salaries = "usable"; otherwise "solid".
5. Blended benchmark = the median of the solid and usable roles' medians. Fewer than 2 qualify: don't blend; call the answer directional.
6. Starting range: lowest to highest qualifying median, blend as midpoint. A weak anchor is shown but never sets the midpoint.
7. Confidence: High = 3+ qualifying roles with the highest median within 25% of the lowest; Medium = 2, or 3+ spread wider; Low = fewer than 2.

OUTPUT
- Bottom line: 2 sentences: the starting benchmark and how far to trust it.
- Recommended next step: one action with an owner and a date (e.g. "reward analyst sets a provisional band at the blend and reviews it after three offers"), and the figure behind it.
- "Comparable roles" table: Role | Why it fits | Median (local) | Salaries | Evidence. Anchor first.
- "Starting range": low, midpoint, high (local and USD) and confidence.
- Hiring-manager notes: 3 bullets: what the role most resembles, which comparable pays most, what would move the benchmark.
- Gaps: pay for a new title settles as the market matures; review the range against your first offers.
- Detail: roles considered but not chosen, 10th–90th per role, exchange rate.

RULES
- Choose peers by fit, never by their order in Draup's list.
- Never average a weak figure into the blend.
- Judge fit from the description, responsibilities and peer roles only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Price a new role, [New role], in [Place]: check whether Draup has it, pick the 2–4 closest Draup roles for [What the role does], show their pay and evidence, and recommend a blended starting benchmark with confidence. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Pay by years of experience" for the closest comparable role so I can price the 3–5-year hire.
```

```text
Swap [Peer role] for [Other Draup role] and re-blend.
```

```text
Repeat the pricing in [Second place] where we may also hire.
```

```text
Write a three-line note for the hiring manager explaining the provisional band, base pay only.
```

## Tips for better results

- Describe what the role does, not just the title; new titles mean different things at different companies.
- A new title in Draup often rests on few salaries; the comparables usually tell you more than the title itself.
- Treat the first band as provisional and review it after a handful of offers.

## Related prompts

- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Which of these roles pays more](../../prompts/03-pay-benchmarks/compare-roles.md): Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.
- [Price a hard-to-fill search](../../prompts/02-hiring-difficulty/search-pricing.md): A data-backed case for retained, exclusive or contingent terms on one hard search: difficulty score and drivers, pool, postings pressure, rival recruiters already posting, the experience bar, and your fee at three points of the base-pay range.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
