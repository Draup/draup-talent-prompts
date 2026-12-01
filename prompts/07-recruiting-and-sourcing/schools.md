[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Schools that produce this talent

> **The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want alumni networks to search, or partners for a pipeline. Use "Feeder companies behind a role" instead when you want the employers people worked at before, and "Degree mix of the talent pool" when the question is degree level (master's, PhD). | Recruiter & Sourcer, Talent Acquisition Leader, DEI & Early Careers | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[City]` | Washington DC |
| `[Experience band]` | Optional: 3–10 years |
| `[Purpose]` | Optional: alumni outreach |
| `[Context]` | Optional: we sponsor apprenticeships |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Cyber Security Analyst]
- City: [metro area, e.g. Washington DC]
- Experience band (optional): [total years, e.g. 3–10; default: all]
- Purpose (optional): [alumni outreach, campus partnership or bootcamp partners; default: alumni outreach]
- Context (optional): [anything else, e.g. "we sponsor apprenticeships"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used.
2. Pull the schools listed by people who hold [Role] in [City] today (Draup's talent-pool profiles, experience band if given). The raw list can run to hundreds of rows: work with the top 40.
3. Clean before ranking: merge campus, department and school-within-university entries into the parent institution (e.g. "<University> – College of Engineering" into "<University>"), merge renamed institutions where both names appear, and drop high schools, certification names, employer names and junk rows. Re-rank after merging and note how many variants each row absorbed.
4. Label each institution only from what its name shows: University; Community or technical college; Online-first university (only when the name says so, e.g. "Global Campus" or "Online"); Bootcamp or training programme; Military or government school. Write "unclear" rather than guess.
5. Put institutions outside [City]'s country into one line, "institutions abroad", with a combined count and no conclusion about the people.
6. Pick 3 institutions for alumni outreach (largest cleaned counts, universities first). If Purpose is campus or bootcamp partners, also pick the 3 community colleges, bootcamps or programmes with the most current role holders.

OUTPUT
- Bottom line: 2 sentences: where [Role] people in [City] studied and the best alumni network to work first.
- Recommended next step: one concrete action (who runs which alumni search or partner call, by when) and the data point behind it.
- "Where they studied" (top 10 after merging): Rank | Institution | Type | Current role holders (profiles) | Variants merged.
- "Use these for": alumni outreach (3) and early-career or skills-based pipelines (3), one line each.
- Gaps: this view has no graduation year, degree level or field of study; people who studied here but left [City] aren't counted; check your own hires' schools and campus results internally.
- Detail: rows 11–20; rows dropped by type (high schools, certifications, junk).

RULES
- Counts are people who list the school, at any level and any year; a person can list several schools, so never total the column or turn it into shares.
- Never infer nationality, ethnicity, age or any protected trait from schools.
- This ranks where your talent studied, not school quality: don't add rankings or reputations from memory.
- If one online-first university tops the list, say so: its alumni may not be local.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing the school, current role holders"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- School counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Schools most listed by current [Role] people in [City], merged and labelled (university, community college, bootcamp), top 10 with counts, plus 3 for alumni outreach and 3 for early-career pipelines.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same list for people with under 5 years of experience.
```

```text
Which of these schools also appear for [Peer role] in [City]?
```

```text
Draft an 80-word alumni-network outreach note for the top university. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Credential stack for a role" for the same role and city.
```

## Tips for better results

- Community colleges and bootcamps are often strong pipelines for skills-based or early-career hiring.
- Use a mid-career experience band to see the schools behind experienced hires, not just recent graduates.
- When an online-first university tops the list, pair the alumni search with a location filter.

## Related prompts

- [Feeder companies behind a role](../../prompts/07-recruiting-and-sourcing/feeder-companies.md): The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- [Degree mix of the talent pool](../../prompts/07-recruiting-and-sourcing/degree-mix.md): The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Where early-career talent works now](../../prompts/12-campus-and-early-careers/early-career-employers.md): The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
