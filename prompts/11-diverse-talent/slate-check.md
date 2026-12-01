[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is a balanced shortlist realistic here?

> **A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you commit to a diverse-slate goal on a requisition, or promise one to a hiring manager or client. Use "Gender mix of a talent pool" instead for a general market baseline without a slate target, "Set a realistic representation goal" for a whole hiring plan, and "Pitch a client on a diverse slate" if you are a staffing or search firm briefing a client. Use "Slate odds for all open requisitions" to check up to 5 requisitions in one table. | Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers | Everyone | 2–4 min | Talent pool profiles, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[Job titles]` | cyber security analyst, security analyst, soc analyst |
| `[Place]` | London |
| `[Experience band]` | 3–8 years |
| `[Slate target]` | at least 2 women in a final slate of 5 |
| `[Context]` | Optional: no women on our last 4 final slates |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-acquisition analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Role: [Draup role name, e.g. Cyber Security Analyst]
- Job titles: [up to 3, as written on profiles, e.g. cyber security analyst, security analyst, soc analyst]
- Place: [city, metro area or country, e.g. London]
- Experience band: [total years the requisition needs, e.g. 3–8 years]
- Slate target: [e.g. at least 2 women in a final slate of 5]
- Context (optional): [e.g. "no women on our last 4 final slates"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Count Draup profiles with the job titles in the place and band by inferred gender (women, men, unknown). Set p = women among known = women ÷ (women + men). An empty count means a name wasn't recognised, not zero.
3. Repeat with no band (whole pool).
4. Cross-check: Draup's gender split for the role in the place (women among known).
5. From the slate target take n (slate size) and k (women wanted). Work out:
   - expected women per slate = n × p;
   - chance of at least k women if candidates mirror the pool (binomial);
   - longlist needed: k ÷ p qualified candidates, rounded up, to expect k women; and the smallest longlist with an 80% chance of at least k (editable default).
6. If the target is a stretch or unrealistic, test up to 3 levers, one count each: band widened 2 years each side; up to 2 extra titles; the whole country (Draup's exact country name). Report which moves p most.

OUTPUT
- Bottom line: 2 sentences: feasible, stretch or unrealistic, with p and the odds, and what it means.
- Recommended next step: one concrete action (who changes what, by when) and the single number that justifies it.
- "The numbers": Measure | Value. Rows: women profiles in band; women among known %; unknown %; expected women per slate; chance a slate meets the target; longlist needed (expected / 80% chance).
- "Levers": Lever | Women among known % | Change in points. Up to 3 (or "not needed").
- Gaps: Draup doesn't see who applies or is open to a move; check pass-through rates by gender at each stage, and local law and policy on slate goals.
- Detail: whole-pool counts, the cross-check, the formula with your numbers.

RULES
- Feasible if the chance is 60% or more, stretch at 30–59%, unrealistic under 30% (editable defaults).
- Say the odds assume candidates mirror the market; if my funnel loses women faster, real odds are lower.
- Under 50 women profiles in the band (editable default) is thin: the slate may depend on relocation, remote candidates or adjacent titles.
- Word this as a sourcing-effort estimate, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 3–8 years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band was applied.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Can we get [Slate target] for [Role] in [Place] at [Experience band]? Use Draup's inferred gender counts to show women's share of the qualified pool, the odds a slate meets the target, the longlist needed, and the best lever.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which cities in this country have more women in this role? Use them as a second sourcing market.
```

```text
Which employers in this place have the most women in this role, so we can build a target list?
```

```text
Run "Women's share by career stage" for this title to see whether the senior band is the problem.
```

```text
Write a two-paragraph note to the hiring manager explaining the slate odds and the lever we recommend.
```

## Tips for better results

- Run it for the experience band the role truly needs; inflated requirements often shrink women's share faster than the overall pool.
- If the odds are low, widening the band or adding a second city usually helps more than adding more sourcing hours in the same pool.
- Pair this with your own pass-through rates by gender: if women drop out at screening, fix that before sourcing harder.

## Related prompts

- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
