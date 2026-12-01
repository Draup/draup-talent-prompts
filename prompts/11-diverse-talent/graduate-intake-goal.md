[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Gender goal for our graduate intake

> **For a graduate intake split across up to 3 cities, the women hires and share you can expect if each city's early-career pool is mirrored, an 80% range, a verdict on your proposed goal, and the campuses in each city that combine scale with gender balance.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a year, when the graduate intake and its cities are agreed and leadership wants a gender-balance goal for it. Use "Set a realistic representation goal" instead for experienced hiring plans, "Big STEM campuses with gender balance" for a deeper campus list in one place, and "Graduate job titles by country" first if you are unsure which titles juniors hold in each country. Use "Balance the intake across graduate tracks" when one country's intake is split across several graduate roles. | DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent pool profiles, Talent supply, Universities & graduates |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Graduate role]` | Software Development Engineer |
| `[Intake by city]` | Bengaluru 30; London 15; Austin 10 |
| `[Graduate titles per city]` | Optional: India: associate software engineer, software engineer trainee; UK: graduate software engineer, junior software engineer |
| `[Proposed goal]` | Optional: 40% of the intake are women |
| `[Context]` | Optional: last year's intake was 28% women; Contoso Retail's graduate programme starts in September |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers planner with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [e.g. Software Development Engineer]
- Intake by city: [up to 3, e.g. "Bengaluru 30; London 15; Austin 10"]
- Graduate titles per city (optional): [as on profiles, e.g. "India: associate software engineer"; blank = role name with junior, graduate, associate, trainee forms]
- Proposed goal (optional): [women's share of the intake, e.g. 40%]
- Context (optional): [e.g. "last intake was 28% women" — skip if you ran the start-here prompt]

STEPS
1. Resolve the role and cities to Draup's exact names; say which were used and the titles searched. Look up the role's job family. First pass: 3 cities (editable default).
2. Each city: Draup profiles holding those titles with 0–2 years' experience (editable default), by inferred gender (women, men, unknown). p = women ÷ (women + men).
3. Reference: Draup's all-experience gender split per city, and the gap in points.
4. Campus, one city per pull: job-family institutions, top 10 by STEM graduates, with gender diversity index and degrees offered. Mark those at or above the median index "balanced and big" (missing index = unknown; all within 0.3 = no meaningful difference); flag postgraduate-only, diploma-only, women-only and out-of-metro institutions.
5. Expected women hires = places × p per city; total, share and an 80% range of expected ± 1.28 × √(Σ places × p × (1 − p)), rounded.
6. With a goal: goal hires (rounded up), multiple = goal hires ÷ expected women hires, verdict (first match wins): "Within market" at 1.0 or below; "Realistic stretch" up to 1.25; "Stretch: needs a campus and sourcing plan" up to 1.5; "Beyond the market" above 1.5 (editable defaults). No goal: propose expected share to 1.25× it.
7. The city with the largest shortfall (places × (goal share − p); within 0.3 hires, name both), and the expected-share effect of moving 5 places (editable default) from the lowest-p to the highest-p city.

OUTPUT
- Bottom line: 2 sentences: what a market-mirroring intake delivers (women hires, share, range) and whether the goal is realistic.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Intake by city": City | Places | Women among known, 0–2 yrs (%) | Expected women hires | Gap to all-experience (pts). Plus Total.
- "Goal check": goal hires, expected (80% range), multiple, verdict.
- "Campus lever": per city, 2–3 balanced-and-big campuses (STEM graduates, index), plus any women-only college in the list.
- Gaps: no applicant, offer or acceptance data by gender; the gender index covers whole institutions, not the field. Check your funnel and local law on goals and positive action.
- Detail: titles, counts, splits, campus lists, formulas.

RULES
- Under 100 early-career profiles or over 15% unknown (editable defaults): directional; never sets the verdict alone.
- A missing split is "Not in Draup": exclude its places and say how many.
- The gender diversity index is a 0–10 score, not a percentage: never turn it into an expected share.
- If early-career and all-experience shares differ by 3+ points (editable default), say the verdict uses early-career.
- Frame it as a planning range for campus effort, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "% of known gender, profiles, 0–2 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Gender splits are shares of Draup profiles, not the talent pool; aggregate only, never individuals' names or profiles. Gender is inferred, with an unknown share; never infer ethnicity, nationality, age or other protected traits.
- University data is graduate completions for the latest year shown, using US field names (non-US mapping can be off).
- Phone-first: at most 2 tables up front (5 columns, 10 rows). About 500 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For a graduate intake of [Intake by city] as [Graduate role], show expected women hires from each city's early-career pool (inferred gender), an 80% range, whether [Proposed goal] is realistic, and balanced-and-big campuses per city.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the plan with the intake moved towards the city with the highest early-career women's share and show the new expected share and verdict.
```

```text
For the city with the biggest shortfall, run "Big STEM campuses with gender balance" with our graduate role and a minimum of 300 STEM graduates.
```

```text
Turn the goal check into a half-page note for the early-careers steering group explaining the range, the verdict and the campus plan. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Bootcamp and community routes into a role" for the weakest city to find non-degree routes that could add women to the intake.
```

## Tips for better results

- Graduate pools are often more balanced than the experienced market in some countries and less in others, so a single global goal can hide very different city targets.
- Agree the title set per country before setting the goal: local entry titles can move the baseline by several points.
- Set the goal as a range; with small intakes, a fair process can still land several points either side of the expected share.
- Track offer acceptance by gender alongside hires; graduate goals often slip at the offer stage rather than at sourcing.

## Related prompts

- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Split a graduate intake across cities](../../prompts/12-campus-and-early-careers/split-intake.md): A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
