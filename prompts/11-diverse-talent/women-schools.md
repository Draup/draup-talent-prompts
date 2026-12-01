[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where women in a role studied

> **The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning campus partnerships, scholarships, women-in-STEM events or referral drives for a role where women are under-represented. Use "Big STEM campuses with gender balance" instead to rank institutions by their graduate gender mix rather than by where today's women professionals studied. Use "Bootcamp and community routes into a role" for the community colleges, bootcamps and non-profit programmes behind the diploma-route and non-degree-route totals. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | mechanical engineer |
| `[Place]` | Pune |
| `[Title variants]` | Optional: design engineer, product engineer |
| `[Experience band]` | Optional: 0–5 years for an early-careers view |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers and diversity partnerships lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. mechanical engineer]
- Place: [city, metro area or country, e.g. Pune]
- Title variants (optional): [up to 3, e.g. design engineer, product engineer]
- Experience band (optional): [total years, e.g. 0–5 years for an early-careers view; default: all]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender and work out women among known.
3. Pull the schools attended by women with those titles in the place. Merge campus, department, abbreviation and former-name variants; drop high schools, school boards, coaching centres, job sites and junk. Group diploma, polytechnic and community-college rows as "diploma route", and bootcamps and coding programmes as "non-degree route". An empty count means a name wasn't recognised, not zero.
4. Keep the top 10 degree-granting institutions after merging, plus the diploma-route total. Show each as a share of the cleaned list.
5. Flag institutions whose name shows they are women-only, and those outside the place or country (where women moved from or studied remotely).
6. Apply any experience band to steps 2 and 3 and say so.

OUTPUT
- Bottom line: 2 sentences: where women in this role studied and what that means for where to invest in campus or community outreach.
- Recommended next step: one concrete action (e.g. which team approaches which 3 institutions, by when) and the single number that justifies it.
- "Where women in this role studied": Rank | Institution | Women (profiles) | Share of list % | Note (women-only, diploma route, outside the place). Top 10.
- "Outreach angles": 3 bullets: the anchor institution, women-only colleges, and the diploma, non-degree or out-of-region routes, each with its count and a concrete idea (e.g. sponsored lab, returner event, diploma-to-degree pathway).
- Gaps: Draup doesn't show graduates by gender per course, current students or scholarship eligibility; check where your own women hires studied and your campus conversion rates.
- Detail: institutions 11–15, the diploma-route breakdown, the context counts, merges made.

RULES
- One base: shares within the cleaned women's school list only; never divide by the role's profile count or a talent estimate.
- If the top 10 institutions hold under 25% of the cleaned list (editable default), call it fragmented: favour associations, online communities and referrals over campuses.
- Describe institutions only: never infer nationality, ethnicity, religion or caste from school names.
- Under 50 profiles in the women's list: directional; suggest title variants or a wider place. A list near 500 rows is cut short; shares are approximate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of the cleaned women's school list"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by school. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows, merge spelling variants, and never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Show the top 10 institutions attended by women (inferred) titled [Job title] in [Place], from Draup profiles: variants merged, schools and junk dropped, women-only colleges and diploma routes flagged, with women's share of the role for context.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run this for the early-career band only (0–5 years) to see which institutions feed recent women hires.
```

```text
Run "Big STEM campuses with gender balance" for this place to find institutions we're not yet reaching.
```

```text
Which employers in this place have the most women in this role?
```

```text
Draft a one-page campus partnership proposal for the top 3 institutions. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Women-only colleges and diploma routes are easy to miss in an all-gender list; they often punch above their size for outreach.
- School names on profiles are messy; the answer merges variants, but check anything surprising with a local campus team.
- Run an early-career band as well as the full list: the full list shows history, the early-career band shows today's pipeline.

## Related prompts

- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Bootcamp and community routes into a role](../../prompts/11-diverse-talent/nondegree-routes.md): The community and technical colleges, bootcamps, non-profit training programmes and certificate programmes that appear most on the profiles of women currently in a role in one place (inferred gender, aggregate counts), ranked as partner channels for routes in that don't need a four-year degree.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
