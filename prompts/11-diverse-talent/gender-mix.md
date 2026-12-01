[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Gender mix of a talent pool

> **The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need a defensible baseline before setting a representation goal, briefing a hiring manager or answering "what does the market look like?". Use "Compare gender mix across cities" instead when you are choosing between several locations. Use "Set a realistic representation goal" when you have a whole hiring plan to set a goal against. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Talent supply, Talent pool profiles, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[Place]` | Toronto |
| `[Job titles]` | Optional: product manager, senior product manager |
| `[Context]` | Optional: our product team is 30% women; our goal is 40% by 2028 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Product Manager]
- Place: [city, metro area or country, e.g. Toronto]
- Job titles (optional): [up to 3, as written on profiles, e.g. product manager, senior product manager]
- Context (optional): [e.g. "our product team is 30% women; our goal is 40% by 2028" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. Note the place's country.
2. Pull Draup's gender split (% women, men, unknown) for the role in the place, in the country (enter the country as the place) and worldwide (no place). A split identical to the worldwide one means the place wasn't applied: retry once with Draup's spelling.
3. Count Draup profiles currently holding the job titles in the place by inferred gender (women, men, unknown); with no titles given, search the role name.
4. For scale only, pull Draup's talent estimate for the role in the place (95% range, growth, profile count).
5. Pull women's share of the country's workforce (latest value; year only if shown).
6. For every split, work out women among known = women ÷ (women + men), then the place's gap in points to the country, the role worldwide and the workforce share.

OUTPUT
- Bottom line: 2 sentences: women's share of this pool (among known gender) and what it means for a realistic goal.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Gender mix": View | Women % | Men % | Unknown % | Women among known %. Rows: role in place; role in country; role worldwide; profiles with the job titles in place.
- "How it compares": 3 bullets: place vs country, worldwide and the workforce share, each in points with what it means.
- Gaps: what Draup doesn't have (self-reported gender, non-binary identities, ethnicity, disability, pay equity) and what to check internally (representation by level; applicant and offer data by gender).
- Detail: the talent estimate (scale only), profile counts, workforce share (year if shown).

RULES
- Call the split directional if unknown is above 15% or the job-title count or the estimate's profile count is under 200 (editable defaults).
- Gaps under 2 points are "in line" (editable default).
- If my Context gives a current share or goal, compare it in points with women among known here; don't turn it into a hiring number.
- The workforce share covers every job in the country: treat it as context for parity, never as this role's target.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "% of workforce, latest"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Label every location figure city or country.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Show the inferred gender split of [Role] in [Place] from Draup: women, men and unknown shares and women profiles counted, against the country, the role worldwide and women's share of the national workforce, with pool size for scale.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Women's share by career stage" for this role and place: is women's share lower among people with 10+ years' experience?
```

```text
Which employers in this place have the most women in this role, and what share of their team is women?
```

```text
Is a shortlist with at least 2 women out of 5 realistic for this role here?
```

```text
Write a one-paragraph summary of this for our diversity report. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Add the two or three title variants your market uses; profile counts match titles as people write them, so variants can change the count.
- Lead with women's share among known gender and keep the unknown share visible: it is the honest way to present inferred data.
- A gap to the national workforce share can reflect the education pipeline as much as the local market; check both before choosing a fix.

## Related prompts

- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.
- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
