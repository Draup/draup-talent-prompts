[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Junior pay benchmark

> **Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting graduate or junior offer bands, or checking whether your entry salaries compete. Use "Campus plan for a new hub" instead when junior pay is one input to a wider site decision. Use "Benefits offered to juniors" for the rest of the graduate package. Use "Check our graduate offer package" to test one draft offer against pay, benefits and rivals at once. | Total Rewards & Compensation, Talent Acquisition Leader, DEI & Early Careers | Everyone | 1–2 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Analyst, Software Development Engineer, Business Analyst |
| `[Places]` | Kraków (or, for one role: Kraków, Warsaw, Manila, Bengaluru, Mexico City) |
| `[Junior band]` | Optional: 0–2 years |
| `[Our current offer]` | Optional: PLN 7,000 a month in Poland; INR 6 lakh a year in India |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [1–4 roles, e.g. Data Analyst, Software Development Engineer, Business Analyst]
- Places: [one place for several roles, or up to 5 for one role, e.g. Kraków]
- Junior band (optional): [default 0–2 years]
- Our current offer (optional): [e.g. PLN 7,000 a month in Poland; INR 6 lakh a year in India]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. Keep to 4 roles × 1 place or 1 role × 5 places; offer to continue.
2. Pull all-experience base pay for each role and place: median, 10th and 90th percentiles, confidence level, currency, Draup's exchange rate and reported salaries (fetch per place if the view omits them, else "not shown").
3. Pull the modelled median for the junior band for the same roles and places.
4. Classify each junior figure (first match wins):
   - "No junior estimate": the role or place is missing from the junior answer, or the junior figure equals the all-experience median exactly.
   - "At the floor": the junior figure is within 5% of the all-experience 10th percentile (editable default).
   - "Below the range": the junior figure is under the all-experience 10th percentile.
   - "Within the range": anything else.
5. If I gave our current offer (one per country if needed), convert it to annual base in local currency (show the maths) and compare it with the junior figure or rough floor. Over 30% apart (editable default): say to check the role match and recent local offers first.

OUTPUT
- Bottom line: 2 sentences: the junior pay level for the main role (local and USD) and whether our offer, if given, competes.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Junior pay": Role, place | Junior median, 0–2 yrs (local, USD) | All-experience median (local) | 10th–90th, all experience (local) | Read (classification and confidence).
- "Our offer" (if given): one line per role: offer vs junior median, as a % difference.
- Gaps: no bonus, allowances or sign-on; no posted graduate salaries; Draup's junior figure is modelled, not surveyed; check your last cycle's offers, declines and reasons.
- Detail: salary counts, confidence and update dates per row.

RULES
- Never show the all-experience 10th percentile as junior pay. Where there is no junior estimate, show the 10th percentile labelled "rough floor (all experience)".
- Mark a row "indicative" (not for advice) if confidence is LOW, fewer than 30 salaries are reported (editable default), several places share the identical median, or the 10th and 90th percentiles are equal, implausibly far apart, or implausibly close (90th under 1.5× the 10th; editable default).
- Compare places in USD at Draup's rates; cost of living is not included.
- Round local figures to 3 significant figures in tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, PLN, 0–2 years, modelled"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Junior base pay (0–2 years) for [Roles] in [Places]: modelled junior median in local currency and USD, all-experience median and 10th–90th range, confidence, and where Draup has no junior estimate.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same roles at 3–5 years so I can see the first promotion step.
```

```text
Compare junior pay for this role across three cities in USD.
```

```text
How many entry-level postings does this role get in the same place?
```

```text
Draft a short note to hiring managers explaining the proposed graduate band. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- If Draup's junior figure sits on the 10th percentile, treat it as a rough floor rather than a target: some entry offers in the market are likely lower, so check recent local offers.
- Junior estimates are often missing for niche roles; a broader sibling role frequently has one.
- Convert monthly offers to annual base before comparing; many countries quote graduate pay monthly.

## Related prompts

- [Campus plan for a new hub](../../prompts/12-campus-and-early-careers/hub-plan.md): A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target.
- [Benefits offered to juniors](../../prompts/12-campus-and-early-careers/junior-benefits.md): The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.
- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
