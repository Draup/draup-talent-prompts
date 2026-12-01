[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Check our graduate offer package

> **A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have a draft graduate offer and want one answer on whether it competes before offers go out. Use "Junior pay benchmark" instead for pay bands across several roles or places, "Benefits offered to juniors" for the full benefits analysis, and "Graduate pitch against rival employers" when you need campus messages rather than an offer review. | Total Rewards & Compensation, Talent Acquisition Leader, DEI & Early Careers | In-house HR & TA | 4–6 min | Pay & rewards, Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | Atlanta |
| `[Our offer]` | USD 72,000; health insurance, retirement match, learning budget |
| `[Rivals]` | Optional: northwindservices.com, northwindbank.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Data Analyst]
- Place: [a metro area or country, e.g. Atlanta]
- Our offer: [annual base and main benefits, e.g. USD 72,000; health insurance, retirement match, learning budget]
- Rivals (optional): [up to 2 websites of employers you lose graduates to, e.g. northwindservices.com, northwindbank.com]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Pay: all-experience base pay (median, 10th–90th, confidence, salary count or "not shown") and the modelled 0–2-year median (editable default).
3. Junior figure (first match wins): "No junior estimate" if missing or equal to the all-experience median; "At the floor" if within 5% of the 10th percentile (editable default); "Below the range" if under it; "Within the range" otherwise. Give our offer's % gap to it in annual local base (no estimate: to the 10th percentile, labelled "rough floor").
4. Benefits: 0–2-year postings for the role in the place, last 12 months (sum the industry breakdown, including no industry), and the benefits they name; merge variants, drop junk and, outside the US, US-only items. Top 10 as shares; mark ours.
5. Rivals, if given: find each by website; if the name returned is another organisation, a subsidiary or a loose name match, retry once by name and ask me. Keep only each company-level brand index, review count, and the Compensation, Career Advancement, Learning & Skill Development and Work Design & Flexibility sub-scores.
6. Verdicts (editable defaults; first match wins): base "Competitive" if at or above the market figure, "Close" if up to 5% below, "Behind" otherwise; against a rough floor or an "At the floor" figure, "Below floor: check locally" instead of "Behind". Over 30% apart: check the role match first. Each top-5 benefit we lack is a "Gap".

OUTPUT
- Bottom line: 2 sentences: whether the package competes and the biggest change.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Offer check": Element | Market (unit, window) | Ours | Gap | Verdict. Rows: base pay; top 5 benefits; each rival's weakest of the four sub-scores.
- "What to change": 3 bullets: pay, a benefit, and a message tied to a rival weakness.
- Gaps: no bonus, sign-on or equity values; benefits are mentions, not provision. Check last cycle's offer declines.
- Detail: pay range, salary counts, cleaned benefits list, rival sub-scores.

RULES
- Pay is "indicative" (not for advice) if confidence is Low, under 30 salaries, or the 10th equals the 90th.
- Benefit shares need 200+ junior postings (editable default), else counts only, marked "small base".
- A sub-score is "weak" only 0.5+ below its company's index; within 0.3 is a tie; never base a message on a directional score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check our graduate offer for [Role] in [Place] ([Our offer]) against Draup's junior base pay, the top benefits in junior postings and [Rivals]' brand weak spots. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun the check for a second city where we also hire graduates.
```

```text
Draft the offer-letter paragraph that describes our benefits, leading with the ones juniors see most.
```

```text
Show junior pay for two adjacent roles we could use as a fallback title.
```

```text
Draft a graduate careers-page section on our package. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- When junior pay sits at the bottom of the range, a small base increase can move an offer from the floor to the middle of what juniors see.
- Benefits that most junior postings name are table stakes; a benefit few postings name is often the better message.
- Base pay only: not bonus, equity or total compensation. Add your own sign-on and relocation figures before deciding.

## Related prompts

- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.
- [Benefits offered to juniors](../../prompts/12-campus-and-early-careers/junior-benefits.md): The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Which benefits should we lead with?](../../prompts/10-employer-brand/benefits.md): A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
