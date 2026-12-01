[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Schools early-career hires come from

> **The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want campus targets based on where working juniors really studied, or to see a competitor's campus pipeline. Use "Top universities for a field" instead when you only need graduate volumes by university. Use "Brief me before a campus visit" for one named university. | Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer | Everyone | 2–4 min | Talent pool profiles, Universities & graduates |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | data analyst |
| `[Place]` | Warsaw |
| `[Company]` | Optional: a competitor's website, e.g. contososervices.com |
| `[Experience band]` | Optional: 0–3 years |
| `[Field of study]` | Optional: Business |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my campus sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [the title people hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add a local-language title if common, e.g. "analityk danych"]
- Place: [a metro area or country, e.g. Warsaw]
- Company (optional): [a competitor's website, e.g. contososervices.com]
- Experience band (optional): [total years of experience; default 0–3 years]
- Field of study (optional): [for the graduate comparison, e.g. Business; default: the field closest to the title]

STEPS
1. Resolve Place to Draup's exact name. If I gave a company, find it by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Say which names were used.
2. Pull the schools of current profiles holding the title in the place (at the company, if given) with total experience in the band; keep the top 15 after cleaning.
3. Clean the list: merge campus, faculty, translated and renamed variants of one university; move schools (including India's junior and coaching colleges), bootcamps, training and online courses to a separate line, and affiliating universities and exam boards (degree bodies, not campuses) to another.
4. Pull the place's universities with the most graduates in the matching field (latest year).
5. Read (editable defaults; first match wins): "Out-of-area" = not in the place's graduate list; "Under-tapped" = top 10 for field graduates, outside the top 15 for profiles (check it isn't mainly online); "Over-performer" = top 5 for profiles, outside the top 10 for graduates; "Steady" otherwise.

OUTPUT
- Bottom line: 2 sentences: the top 3 feeder schools and the clearest under-tapped campus.
- Recommended next step: one action (who, what, by when) and its number.
- "Where early-career [Job title]s studied": School | Early-career profiles | Share of the cleaned top-15 profiles | Field graduates, latest year | Read. Top 10.
- "Other routes in": one line on bootcamps and other non-degree routes.
- Gaps: profiles are self-reported and cover only people Draup tracks; no graduation year or degree level; check your own hires' schools and performance.
- Detail: schools 11–15, merged variants.

RULES
- Shares are within this cleaned list only; never divide them by graduate numbers.
- Under 30 profiles in the cleaned top 15 (editable default): counts only, no shares; then rerun once without the company filter (or with a wider band) and show both.
- Never infer nationality, ethnicity or any other trait from school names or locations.
- In non-English-speaking countries, run the local-language title too if the English title returns few profiles, and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- School breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where did early-career [Job title]s in [Place] (optionally at [Company]) study? Top 15 schools by profiles with 0–3 years' experience, compared with each university's field graduates, flagging under-tapped campuses.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same list for all experience levels so I can see whether the feeder schools have changed.
```

```text
Now run it for a second competitor and show which schools both recruit from.
```

```text
Which employers do early-career people in this role in the same place work for now?
```

```text
Draft a short email to the under-tapped university's careers office proposing a partnership. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- An under-tapped university with large graduate output is often the cheapest campus win: competitors have not built a pipeline there yet.
- A competitor filter often gives small counts; treat it as a direction, not a ranking.
- School names arrive in many spellings and languages; check the merged list before sharing it.

## Related prompts

- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Brief me before a campus visit](../../prompts/12-campus-and-early-careers/visit-brief.md): A one-page profile of one named university: graduates, field strength and rank in its city, research and gender indices, how many early-career people in your role studied there, and which employers and cities its alumni now work in.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
