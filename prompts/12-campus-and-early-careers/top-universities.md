[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Top universities for a field

> **A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are choosing which campuses to visit, partner with or sponsor for a field or role. Use "Campus plan for a new hub" instead when you are also weighing entry-level demand and junior pay for a new site. Use "Build a target-school list across cities" when you need one tiered list across 2–4 cities. | Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC | Everyone | 2–4 min | Universities & graduates |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Field or role]` | computer science, or Software Development Engineer |
| `[Place]` | Mexico City |
| `[How many universities]` | Optional: 10 |
| `[Context]` | Optional: we hire 40 graduate engineers a year and visit 3 campuses today |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my campus-recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Field or role: [a degree field or a job role, e.g. computer science, or Software Development Engineer]
- Place: [a country or metro area, e.g. Mexico City; states and provinces are not supported]
- How many universities (optional): [default 10]
- Context (optional): [e.g. "we hire 40 graduate engineers a year"]

STEPS
1. Resolve Place to Draup's exact metro-area or country name. For a state or province, ask: main metro or country? If I gave a role, resolve it to Draup's exact role name and look up its job family. Say which names were used.
2. Choose the matching field of study from Draup's US-style field list and say which you used. If a degree major fits the role better (e.g. Mechanical Engineering within Engineering), use it and say so. Outside the US, for technical roles also check "Engineering", where computing degrees are often filed.
3. Pull the universities in the place with the most graduates in that major or field (latest year); keep the top 25. If the major returns fewer than 3 universities (editable default), use the field and say so.
4. Pull Draup's university list for the place, narrowed to the job family if I gave a role, twice: the top 50 ranked by STEM graduates and the top 25 by research index. Draup can't look a university up by name: for a top field university in neither pull, write "outside the lists pulled" in those columns, not "Not in Draup". Keep for each university: total graduates, STEM graduates, enrolment, research index, gender diversity index, public or private, degrees offered and latest academic year.
5. Merge the lists by university; keep separately listed campuses as their own rows and give a group total under "Worth a second look". Rank by field graduates (missing ones last), then STEM graduates.

OUTPUT
- Bottom line: 2 sentences: the top 3 universities by field graduates and what that means for recruiting.
- Recommended next step: one action (who approaches which campus, by when) and its number.
- "Top universities": University (metro) | Field graduates, latest year | STEM graduates | Research index (0–10) | Public/private. Top [How many universities].
- "Worth a second look": up to 3 universities strong on STEM graduates or research index but low on field graduates, one line each.
- Gaps: no graduate trend by year, placement outcomes or university-to-employer hiring links; check your own offers and acceptances by campus.
- Detail: total graduates, enrolment, gender diversity index (0–10), degrees offered and latest academic year.

RULES
- Many large public universities have no research index: show "No index" (never zero) and never drop them for it. A row can be one value short in two ways: only one number before the metro name means no research index (that number is the gender diversity index); no figure at the end of the row means no STEM graduates. Leave only that cell blank ("No index" or "Not in Draup") and don't shift the other figures. Being outside the top-25 research pull does not mean a university has no index. Keep every figure in its own column; write "Not in Draup" for a missing figure.
- Field graduates count every degree level, including certificates and associate degrees, so community and career colleges can rank high. Mark a university "certificate-heavy" when it offers no bachelor's degree. Leave out off-field schools (e.g. music academies).
- Flag universities whose latest academic year is 2+ years older than the newest in the list (editable default), and any outside the place I named.
- If the place returns no field graduates, retry once at country level and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, field and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which universities in [Place] produce the most graduates in [Field or role]? Rank the top [How many universities] by field graduates, with STEM graduates, research index and type, plus 3 campuses worth a second look.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now show which degrees feed this role in the same place, so I know which departments to approach.
```

```text
Compare the top 3 universities on STEM graduates and gender diversity index side by side.
```

```text
Run the same list for a second country so I can compare campus pipelines.
```

```text
Which of these universities do people currently doing this role in this city actually come from?
```

```text
Turn this into a one-page campus shortlist for my campus team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Ranking by field graduates usually beats ranking by research index for volume hiring: many big public universities carry no research index at all.
- Outside the US, try both the computing field and "Engineering" for technical roles; local degree names often map to engineering.
- Graduate counts include certificate programmes, so check degrees offered before booking a campus visit for a degree-level role.

## Related prompts

- [Campus plan for a new hub](../../prompts/12-campus-and-early-careers/hub-plan.md): A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Where the talent sits in a country](../../prompts/01-talent-supply/country-hotspots.md): A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
