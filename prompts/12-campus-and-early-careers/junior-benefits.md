[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Benefits offered to juniors

> **The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are designing or refreshing a graduate or intern package. Use "Benefits rivals advertise for a role" instead for benefits across all experience levels, and "Junior pay benchmark" for base pay. Use "Check our graduate offer package" to test one draft offer end to end. | Total Rewards & Compensation, DEI & Early Careers, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Software Development Engineer |
| `[Place]` | Bengaluru |
| `[Entry-level band]` | Optional: 0–2 years required |
| `[Our current graduate benefits]` | Optional: health insurance, learning budget, relocation support |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire graduates into, e.g. Software Development Engineer]
- Place: [a metro area or country, e.g. Bengaluru]
- Entry-level band (optional): [years a posting asks for; default 0–2 years]
- Our current graduate benefits (optional): [e.g. health insurance, learning budget, relocation support]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Posting totals for the role in the place, last 12 months, for the entry-level band and for all levels: add up the industry breakdown each time, including postings with no industry.
3. Benefits named in the entry-level postings and in all postings for the same role and place (two lists).
4. Clean both lists the same way: merge variants of one benefit and drop junk. Outside the US, flag US-only items (e.g. health savings or flexible spending accounts) as likely tagging errors and leave them out. Use benefit names only, never their descriptions.
5. Turn each count into a share of its band's postings from step 2, and work out the ratio: junior share ÷ all-level share.
6. If I listed our current benefits, match each one to the cleaned list.

OUTPUT
- Bottom line: 2 sentences: the benefits graduates are most likely to compare us on, and the one that stands out for juniors.
- Recommended next step: one action (e.g. "rewards lead to add the stand-out benefit to the graduate offer letter before the spring intake") and the number behind it.
- "Benefits in entry-level postings": Benefit | Junior share | All-level share | Ratio | Read. Top 10 by junior share.
- "Shape the offer": 3 bullets: what to keep, add or say louder in adverts; mark what we already offer.
- Gaps: postings show benefits employers mention, not what they provide or its value; many postings name none; no benefit costs here. Check your own offer-decline reasons.
- Detail: both cleaned lists with counts, posting totals per band, removed items.

RULES
- "Read" (editable defaults; first match wins): "Too rare to read" if the junior share is under 1% (Detail only); "Stands out for juniors" if the ratio is 1.25 or more; "Less common for juniors" if 0.8 or less; "Same at all levels" otherwise.
- Tag the 3 highest junior shares "table stakes", whatever their Read.
- Compute shares only when the entry-level band has at least 200 postings (editable default); otherwise show counts and say the sample is thin.
- A posting counts once for every benefit it names, so shares don't add to 100%. Never present a share as "X% of employers offer".
- Equity, bonus and allowance mentions are benefits named in adverts, not pay data: keep them out of base-pay comparisons.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "share of entry-level postings, last 12 months, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting where the data allows.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which benefits do entry-level [Role] postings in [Place] mention most? Show junior vs all-level shares, flag benefits that stand out for juniors, and compare with [Our current graduate benefits].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same comparison for a second city where we hire graduates.
```

```text
Show junior base pay for this role in the same place so I can see the whole graduate offer.
```

```text
Turn the 'Shape the offer' bullets into a one-page graduate package proposal for hiring managers.
```

```text
Draft the benefits section of our graduate advert from the table-stakes and stand-out items. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Learning and training benefits often appear in junior postings as often as health cover; graduates tend to read them as a career signal.
- A benefit that stands out for juniors in one city is often a cheap way to differentiate a graduate offer there.
- Many postings name no benefits at all, so treat small differences between shares as noise.

## Related prompts

- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.
- [Check our graduate offer package](../../prompts/12-campus-and-early-careers/offer-check.md): A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Benefits norms across countries for a role](../../prompts/03-pay-benchmarks/benefits-by-country.md): The benefits employers name most in job postings for one role in 2–4 countries side by side, banded as norm, common or niche within each country, sorted into global and local norms, with your own gaps per country.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
