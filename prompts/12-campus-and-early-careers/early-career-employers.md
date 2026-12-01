[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where early-career talent works now

> **The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are mapping competitors for graduate talent or sourcing juniors with one to three years' experience. Use "Schools early-career hires come from" instead when you need the universities behind the same people. Use "Brief me before a campus visit" to see where one university's alumni work. | Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | mechanical engineer |
| `[Place]` | Pune, or a country such as Germany |
| `[Experience band]` | Optional: 0–3 years |
| `[Our company]` | Optional: Fabrikam Manufacturing |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [the title people hold, e.g. mechanical engineer; add a local-language title if common, e.g. "Maschinenbauingenieur"]
- Place: [a metro area or country, e.g. Pune, or Germany]
- Experience band (optional): [total years of experience; default 0–3 years]
- Our company (optional): [your employer, e.g. Fabrikam Manufacturing — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact metro-area or country name and say which was used (e.g. Pune → Pune Area, India).
2. Pull the current employers of profiles holding the title in the place with total experience in the band. The list is long: keep the top 15 after merging duplicate and regional names of one company (say which you merged).
3. Label each employer: in-house employer (and its industry); IT services, consulting or engineering services; outsourcing or BPO; staffing firm; public body or university. Mark our own company if it appears.
4. If Place is a country, pull the metro areas where the same early-career profiles live; keep the top 10.
5. Work out the share of the cleaned top-15 profiles held by the top 3 employers.

OUTPUT
- Bottom line: 2 sentences: who employs most early-career people in this role here, how concentrated that is, and what it means for where we recruit.
- Recommended next step: one concrete action (e.g. "sourcing lead to build a junior target list from the top 5 employers, by the end of the month") and the number that justifies it.
- "Who employs early-career [Job title]s": Company | Early-career profiles | Share of the cleaned top 15 | Type. Top 15.
- "Where they are" (country only): Metro | Early-career profiles. Top 10.
- "Pitch angle": 2 bullets on what the employer mix suggests (e.g. many juniors in engineering-services firms may want product work).
- Gaps: profiles cover only people Draup tracks; counts are not the talent pool; no pay or openness-to-move signal; check your own junior attrition and where your leavers go.
- Detail: employers 16–25 and merged names.

RULES
- Profile counts are counts of Draup profiles, not the estimated talent pool; never compare them with talent-size figures.
- Call the market "concentrated" if the top 3 employers hold 40% or more of the cleaned top-15 profiles (editable default), "fragmented" if under 20%, "moderate" otherwise.
- If the cleaned top 15 adds up to fewer than 30 profiles (editable default), show counts only and suggest widening the band or using the country.
- In non-English-speaking countries, run the local-language title too if the English title returns few profiles, and say so.
- Use this list to target employers, not individuals; never output names or profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "early-career profiles, 0–3 years' experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Gender, seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where do early-career [Job title]s (0–3 years) in [Place] work now? Top 15 current employers by profiles, labelled by type, plus the main metros if [Place] is a country.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now show the schools these early-career people studied at.
```

```text
Run the same list for 4–8 years' experience so I can see who keeps this talent as it matures.
```

```text
Which of these employers post the most entry-level jobs for this role?
```

```text
Draft three outreach angles for juniors at engineering-services firms.
```

## Tips for better results

- Employers that hold many juniors but post few entry-level jobs often train and lose their graduates; they can be a good source after one to two years.
- If the English title returns few profiles in a non-English-speaking country, the local title usually fixes it.
- Compare the 0–3 and 4–8 year lists: employers that drop out of the second list are often where juniors leave from.

## Related prompts

- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Brief me before a campus visit](../../prompts/12-campus-and-early-careers/visit-brief.md): A one-page profile of one named university: graduates, field strength and rank in its city, research and gender indices, how many early-career people in your role studied there, and which employers and cities its alumni now work in.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
