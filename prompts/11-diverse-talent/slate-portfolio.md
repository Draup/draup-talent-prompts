[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Slate odds for all open requisitions

> **One table of gender-balanced slate odds across up to 5 open requisitions (inferred gender, Draup profiles): women's share of each qualified pool, the chance a slate meets its target, the longlist needed, a feasible, stretch or unrealistic verdict, and one tested lever for the hardest requisitions.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You track several open requisitions with slate goals and want one view for a weekly TA review or a DEI council. Use "Is a balanced shortlist realistic here?" instead for a deep check of one requisition with a market cross-check and three levers, and "Set a realistic representation goal" for a target across a whole hiring plan. | Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Requisitions]` | Data Engineer · data engineer · Chicago · 7+ years · 2 women in 5; Product Manager · product manager, senior product manager · Bengaluru · 5–12 years · 2 women in 5 |
| `[Default slate target]` | Optional: at least 2 women in a final slate of 5 |
| `[Context]` | Optional: Q3 requisition review; 14 open |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-acquisition analyst for diverse slates. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Requisitions: [up to 5, one per line: name · titles as written on profiles (up to 3) · place · experience band · slate target, e.g. "Data Engineer · data engineer · Chicago · 7+ years · 2 women in 5"]
- Default slate target (optional): [for lines without one, e.g. 2 women in a slate of 5]
- Context (optional): [e.g. "Q3 requisition review" — skip if you ran the start-here prompt]

STEPS
1. Resolve all places to Draup's exact names in one lookup; say which were used. First pass: 5 requisitions (editable default); list any left out.
2. Per requisition, count Draup profiles holding its titles in its place and band by inferred gender. p = women among known = women ÷ (women + men). A missing unknown row means 0 unknown. An empty count means a name wasn't recognised, not zero: retry once with the closest title.
3. From each target take n (slate size) and k (women wanted): expected women per slate = n × p; chance of at least k women if candidates mirror the pool (binomial); longlist = the smallest number of qualified candidates giving an 80% chance (editable default) of k or more.
4. Verdict, first match wins: "Not in Draup" if still empty; "Thin" if under 50 women profiles (editable default), odds directional; "Feasible" at 60%+; "Stretch" at 30–59%; "Unrealistic" under 30% (editable defaults).
5. For up to 3 requisitions that are not Feasible (lowest chance first), test one lever each with one count: the band widened 2 years each side, or, without a band, the whole country (Draup's exact name). Report the new p, change in points and new chance; offer the rest.

OUTPUT
- Bottom line: 2 sentences: how many requisitions are feasible, stretch, unrealistic or thin, the hardest one, and what it means for slate commitments.
- Recommended next step: one concrete action (who changes what on which requisition, by when) and the single number that justifies it.
- "Slate odds": Requisition | Women among known % | Chance slate meets target % | Longlist (80%) | Verdict. Unrealistic, Thin, Stretch, Feasible, then lowest chance first; "Not in Draup" last.
- "Levers tested": one bullet each: lever, new women among known %, change (pts), new chance.
- Gaps: Draup doesn't see who applies or is open to a move; check pass-through rates by gender and local rules on slate goals.
- Detail: gender counts, n, k, expected women per slate, the formula with numbers, requisitions left out.

RULES
- Odds depend on slate size: say so when sizes differ.
- The odds assume candidates mirror the market; if my funnel loses women faster, real odds are lower.
- A lever can lower p (a country can be less balanced than a city): report it either way; recommend it only if p rises 3+ points (editable default).
- Word this as a sourcing-effort estimate, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 7+ years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every requisition, title and place came back; a missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling or title, else write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band each row used.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For each open requisition [Requisitions] (role · titles · place · band · slate target), up to 5, show women's share (Draup, inferred), the chance a slate meets its target, the longlist needed, a verdict, and one lever for the hardest.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the hardest requisition, run "Is a balanced shortlist realistic here?" to test titles and geography as well as the band.
```

```text
Write a short note to each hiring manager whose requisition is a stretch or unrealistic, with the longlist we need and the lever we recommend.
```

```text
Add the next 5 requisitions and merge them into the same table.
```

```text
Turn this table into one slide for the DEI council. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Paste requisitions in the same format every cycle so the table compares cleanly from one review to the next.
- A longlist far larger than your usual pipeline is often the clearest way to show a hiring manager why a band or location needs to change.
- Thin pools often move more with a wider geography or a remote option than with more sourcing hours in the same city.

## Related prompts

- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [Outreach volume for one req](../../prompts/07-recruiting-and-sourcing/outreach-volume.md): How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
