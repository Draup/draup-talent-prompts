[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Women's share by career stage

> **Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting representation goals by level, designing a returner or leadership programme, or explaining why senior slates lack women. Use "Is a balanced shortlist realistic here?" instead when you have one requisition and a slate target. | DEI & Early Careers, HR Business Partner, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | software engineer |
| `[Place]` | Warsaw |
| `[Leadership title]` | Optional: engineering manager |
| `[Experience bands]` | Optional: 0–3, 4–9 and 10+ years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner for diversity. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. software engineer; add local entry-level forms such as "associate software engineer" (India) or "graduate software engineer" (UK), or run "Graduate job titles by country" first]
- Place: [city, metro area or country, e.g. Warsaw]
- Leadership title (optional): [the title people move up into, e.g. engineering manager]
- Experience bands (optional): [total years, no overlaps; default: 0–3, 4–9 and 10+ years]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the job titles as written on profiles; say which were searched.
2. For each band, count Draup profiles holding the job title in the place by inferred gender (women, men, unknown). Bands must not overlap. An empty count means a name wasn't recognised, not zero.
3. Count any leadership title in the place by inferred gender (all experience).
4. For each row, work out women among known = women ÷ (women + men), and the unknown share.
5. Work out: the change in points between adjacent bands (drop or rise); the senior-to-early ratio (senior band share ÷ earliest band share; 0.55 means the senior share is 55% of the early one, above 1 means higher); and the leadership share against the senior band.
6. Reference: Draup's gender split for the nearest Draup role in the place; say whether it sits close to the all-band picture.

OUTPUT
- Bottom line: 2 sentences: where women's share is lowest and where it falls most, and what that implies for where to act (entry hiring, mid-career retention, promotion or senior hiring).
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Women by career stage": Stage | Profiles | Women | Women among known % | Unknown %. One row per band, plus the leadership title.
- "Where it breaks": 3 bullets: the biggest change between adjacent stages, the senior-to-early ratio, and leadership against the senior band, each with its number and a practical implication (e.g. entry channels, sponsorship for promotion, a returner programme).
- Gaps: a snapshot of today's profiles, not a tracked cohort: a lower senior share can reflect who entered the field years ago, not only who left; check your promotion, exit and pay-equity data by gender.
- Detail: the reference role split; titles and bands used.

RULES
- A change of 3+ points between adjacent stages is meaningful (editable default); smaller moves are "broadly flat".
- A band under 100 profiles (editable default) is directional: show it, but don't build the conclusion on it.
- Use snapshot language: "a lower share among senior profiles", never "women leave" or "women aren't promoted".
- If the share rises between stages, say so plainly; the weakest stage may be entry, not seniority.
- Keep one title and one place per table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 10+ years' experience"; "% of known gender"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which bands were applied.
- People data is aggregate only: counts by experience band and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Show women's share (inferred, among known gender) of [Job title] in [Place] by career stage, 0–3, 4–9 and 10+ years, plus [Leadership title], and say where the share is lowest and where it changes most.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same stages for [Second place] so we can see whether the pattern is local or market-wide.
```

```text
Which employers in this place have the highest share of women among senior profiles in this title?
```

```text
Draft three programme ideas aimed at the weakest stage, each tied to the number behind it.
```

```text
Turn this into a slide for our DEI council. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it for your own hub and one comparison city; a gap that appears everywhere is a market pattern; one that appears only at home deserves an internal look.
- Compare the leadership title with the senior band, not with the early band: the fair question is whether senior women reach management at the same rate.
- Keep the snapshot caveat in any summary; it stops the data being read as a claim about any one employer.

## Related prompts

- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Which career stage we lose to rivals](../../prompts/05-talent-competitors/career-stage-losses.md): Your exits to your top 5 talent destinations split by experience band in one view, with each rival's pressure band, its net balance per band and the career stage where rivals take the biggest share of your leavers.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
