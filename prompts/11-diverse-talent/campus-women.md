[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Big STEM campuses with gender balance

> **A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning a campus calendar, women-in-STEM events or graduate-programme targets for a city or country: leave Role blank to scan all STEM output, or name the role you hire graduates into to narrow the list and add the early-career gender check. Use "Where women in a role studied" instead to see which institutions today's women professionals in a role came from, and "Build a target-school list across cities" (Campus and early careers) to compare 2–4 cities side by side. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Universities & graduates, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Hyderabad |
| `[Role you hire graduates into]` | Optional: Data Engineer |
| `[Minimum STEM graduates]` | Optional: 300 a year |
| `[Job title for the early-career check]` | Optional: data engineer |
| `[Context]` | Optional: graduate engineering programme of 60 hires; aiming for 40% women |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers strategist with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [city, metro area or country, e.g. Hyderabad]
- Role you hire graduates into (optional): [e.g. Data Engineer; blank = all STEM output]
- Minimum STEM graduates (optional): [per year; default 300]
- Job title for the early-career check (optional): [e.g. data engineer; default: the role, if used as a title]
- Context (optional): [e.g. "60 graduate hires; aiming for 40% women"]

STEPS
1. Resolve Place and Role to Draup's exact names; for a role, find its job family. Say which names were used.
2. Pull the place's institutions by STEM graduates, top 25: STEM and total graduates, gender index, research index, academic year. With a role, narrow to its job family; if empty, drop the filter and say so.
3. Pull the same list by gender diversity index, top 15, same filter.
4. Merge, taking gender indexes from the step-3 ranking where present. Build:
   - "Balanced and big": STEM graduates at or above the minimum and index at or above the list's median, by STEM graduates. If under 3 qualify, add the 3 closest as "near miss".
   - "Women-led options": step-3 institutions with 50+ STEM graduates (editable default) not already listed; flag women-only colleges.
   - In both lists, flag institutions that list no bachelor's degree (postgraduate-only) or only diplomas: they rarely supply graduate-programme hires.
5. Early-career check (if a role or title is given): female, male and unknown profiles with the title in the place, 0–3 years vs all experience; women's share of known and the gap in points.

OUTPUT
- Bottom line: 2 sentences: the best campuses for scale and women's share, whether early-career talent is more balanced than experienced (if checked), and what it means for my campus plan.
- Recommended next step: one action (who adds which 3 campuses to the calendar, by when) and the number behind it.
- "Balanced and big": Institution | STEM graduates | Gender index (0–10) | Total graduates | Academic year. Up to 10.
- "Women-led options": up to 5 bullets with index and STEM graduates.
- "Early-career check" (if run): Group | Female | Male | Unknown | Women's share of known (%). Rows: 0–3 years; all experience.
- Gaps: no women graduates by course or placement outcomes; check your offer and acceptance rates by campus and gender.
- Detail: rest of the list, institutions listed for the place, local median index, job family used.

RULES
- The gender diversity index is Draup's 0–10 score from women's share of all an institution's recent graduates (higher = more women), not the chosen field's. It is not a percentage: never convert it or compare it with early-career shares.
- The field filter only decides which institutions appear; counts stay whole-institution; say so.
- A missing or indistinguishable score or STEM count is "Not in Draup"; don't rank on it. Flag rows over a year older than the newest (editable default) as dated.
- Under 15 institutions here (editable default): coverage is thin; offer the country or a neighbouring area, never names from memory.
- Early-career check: under 30 profiles in a group (editable default), counts only. A gap under 3 points (editable default) is "about the same".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and title to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "STEM graduates, latest academic year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every role, title and place came back; a missing row means unrecognised or no data, not zero: retry once with the closest spelling, nearest role or the country, else write "Not in Draup".
- University data is graduate completions for the latest year shown, using US field names (non-US mapping can be off). Research-index rankings are indicative; never rank on them alone.
- People data is aggregate only; never output individuals' names or profiles. Gender is inferred, with an unknown share; never infer ethnicity, age or other protected traits. Splits are shares of Draup profiles, not of the talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Shortlist universities in [Place] with big STEM output and a high Draup gender diversity index (0–10), narrowed to [Role you hire graduates into] if given, plus women-only colleges; then compare women's share of early-career vs all [Job title for the early-career check] profiles there.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Where women in a role studied" for [Job title] in this place to see which of these campuses already feed the role.
```

```text
Repeat this for a second city we recruit from, including the early-career check, and merge the two shortlists.
```

```text
Draft a women-in-STEM campus event plan for the top 3 campuses, with timing around the placement season.
```

```text
Turn the shortlist into a one-page brief for our campus team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Women-only colleges often have small STEM intakes but very high women's representation; one or two can lift a campus mix noticeably.
- Large engineering campuses with an index near the local median can still supply more women in absolute numbers than a small high-index college.
- If the early-career pool is more balanced than the experienced one, retention and progression, not campus attraction, are often the bigger lever.
- Report gender as inferred and keep the unknown share visible when you share the results.

## Related prompts

- [Where women in a role studied](../../prompts/11-diverse-talent/women-schools.md): The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.
- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
