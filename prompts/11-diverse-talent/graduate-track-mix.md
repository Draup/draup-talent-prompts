[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Balance the intake across graduate tracks

> **For a graduate intake split across several tracks in one place, the women's share a market-mirroring intake would deliver, a range, and whether shifting places between tracks or stronger campus work is the bigger lever for your goal.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a year when places per graduate track (software, data, design, test) are being set for one country or city and leadership wants a gender-balance goal. Use "Gender goal for our graduate intake" instead for one graduate role split across several cities, and "Adjacent roles with more women" to widen an experienced-hire search through neighbouring roles. | DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Talent pool profiles, Talent supply, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | London |
| `[Graduate tracks and places]` | Software Development Engineer 14; Data Analyst 4; UI/UX Designer 2 |
| `[Entry titles per track]` | Optional: graduate software engineer, junior software engineer; junior data analyst; junior ux designer |
| `[Proposed goal]` | Optional: 35% of the intake are women |
| `[Context]` | Optional: Northwind Health can move 2 places between tracks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers planner with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one metro area or country, e.g. London]
- Graduate tracks and places: [up to 4 roles with places, e.g. "Software Development Engineer 14; Data Analyst 4; UI/UX Designer 2"]
- Entry titles per track (optional): [as on profiles, e.g. "graduate software engineer; junior data analyst"; blank = role name with graduate, junior, associate, trainee forms]
- Proposed goal (optional): [women's share of the intake, e.g. 35%]
- Context (optional): [e.g. "only 2 places can move" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place and tracks to Draup's exact names (nearest role where needed); say which names and titles were used. First pass: 3 tracks (editable default), about 13 lookups; offer the rest.
2. Per track: Draup profiles holding the entry titles in the place with 0–2 years' experience (editable default), by inferred gender (women, men, unknown). p = women ÷ (women + men).
3. Per track: Draup's all-experience gender split for the role there; gap to p in points.
4. Per track: postings for the role in the place asking for 0–2 years, last 12 complete months (sum all industries, including none).
5. Expected women hires = Σ places × p; intake share; 80% range = expected ± 1.28 × √(Σ places × p × (1 − p)), rounded.
6. Mix test: move 2 places (editable default) from the lowest-p track to the highest-p non-thin track; show the change in expected women hires and share.
7. Campus test: gain from lifting the largest track's p by 5 points (editable default) = its places × 0.05. With a goal, also the p that track needs to reach the goal with the mix unchanged, and its gap to today's p.
8. With a goal: goal hires (rounded up); multiple = goal hires ÷ expected. Verdict (editable defaults; first match wins): "Within market" at 1.0 or below; "Realistic stretch" up to 1.25; "Stretch: needs a campus and sourcing plan" up to 1.5; "Beyond the market" above.
9. Main lever: "Mix" if step 6 gains more expected women hires than step 7, "Campus" otherwise; within 0.2 hires is "Both, equally".

OUTPUT
- Bottom line: 2 sentences: the women's share a market-mirroring intake delivers and the main lever.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Intake by track": Track | Places | Women among known, 0–2 yrs (%) | Expected women hires | Entry postings, last 12 months. Plus Total.
- "Levers": goal check, mix test, campus test, main lever; one line each.
- Gaps: no applicant, offer or acceptance data by gender; figures reflect who holds those titles today, not who applies. Check your funnel and local law on goals and positive action.
- Detail: titles, counts, splits, formulas.

RULES
- Under 100 early-career profiles or over 15% unknown (editable defaults) is "Thin": directional, never the mix-test destination.
- Under 100 entry postings: extra places may be hard to fill; never the mix-test destination.
- Track sizes are a business decision: the mix test informs planning; it is never a reason to cut a track, a quota or a selection rule.
- A missing split is "Not in Draup": exclude its places and say how many.
- If p and the all-experience share differ by 3+ points, say the plan uses p.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data, not zero; retry once with the closest spelling or nearest role, then write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Gender figures are inferred shares of Draup profiles (with an unknown share), not of the talent pool. Aggregate counts only, never individuals; never infer ethnicity, age or other protected traits.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 420 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For a graduate intake in [Place] of [Graduate tracks and places], show each track's early-career women's share (inferred), expected women hires with a range, and whether moving places or campus work does more for [Proposed goal].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Big STEM campuses with gender balance" for the largest track in this place to plan the campus work the campus test assumes.
```

```text
Repeat the plan for our India intake with Indian entry titles and compare the main lever with this one.
```

```text
Show the result if the largest track's entry titles include apprentice and trainee forms.
```

```text
Turn the levers into a half-page note for the early-careers steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Moving places between tracks is often a smaller lever than it looks; campus and sourcing work in the biggest track usually matters more.
- Agree track sizes with the business first and use this as input to that conversation, not a substitute for it.
- Use the entry titles juniors actually hold in each country; generic titles can move a track's figure by several points.
- Small tracks with very balanced pools are worth protecting, but check their junior market is big enough to fill.

## Related prompts

- [Gender goal for our graduate intake](../../prompts/11-diverse-talent/graduate-intake-goal.md): For a graduate intake split across up to 3 cities, the women hires and share you can expect if each city's early-career pool is mirrored, an 80% range, a verdict on your proposed goal, and the campuses in each city that combine scale with gender balance.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Graduate job titles by country](../../prompts/12-campus-and-early-careers/graduate-titles.md): The titles early-career people actually hold and the titles entry-level postings use for one graduate role in up to 3 places, merged into a paste-ready title set per place for sourcing, adverts and every gender, school or employer check.
- [Split a graduate intake across cities](../../prompts/12-campus-and-early-careers/split-intake.md): A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
