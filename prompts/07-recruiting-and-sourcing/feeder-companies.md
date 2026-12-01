[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Feeder companies behind a role

> **The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The obvious target companies are already worked, or you want to understand the career path into the role. Use "Target companies to source from" instead for where the talent sits today. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[City]` | London |
| `[Experience band]` | Optional: 4–12 years |
| `[Exclude]` | Optional: Contoso Retail |
| `[Context]` | Optional: our best hires came from consulting |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Product Manager]
- City: [metro area, e.g. London]
- Experience band (optional): [total years, e.g. 4–12; default: all]
- Exclude (optional): [companies you can't recruit from, e.g. Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "our best hires came from consulting"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used.
2. Pull the previous employers of people who hold [Role] in [City] today (Draup's talent-pool profiles, experience band if given). Work with the top 30 after merging variants and dropping "self-employed", freelance, universities, junk or mis-matched rows and excluded companies.
3. Pull the current employers of the same people with the same filters, cleaned the same way; keep the top 50.
4. Compare ranks, not counts. For each of the top 20 previous employers, note its rank among current employers, or "outside top 50". Label each, first match wins:
   - Feeder: in the top 20 previous employers but outside the top 50 current employers, or 15 or more places lower there (editable default). These companies train the talent and then lose it.
   - Two-way: in the top 20 of both lists (they supply the role and keep many).
   - Neither: the rest.
   Also list Destinations: top 15 current employers that sit outside the top 50 previous employers (people move in and rarely move on).
5. Group the feeders by type (consulting and IT services, banks, telecoms, retailers, product companies and so on), checking Draup's company profile for up to 5 you can't place, and say which type feeds [Role] most.
6. Pick 5 feeder companies to add to my search, largest first; if Context describes my company, favour feeders whose people now sit at companies like mine.

OUTPUT
- Bottom line: 2 sentences: where today's [Role] people came from and what that means for my search.
- Recommended next step: one action (e.g. "add the top 3 feeders to the search this week") and the single data point that justifies it.
- "Feeder companies" (top 10): Company | Past employer of (profiles) | Rank as past employer | Rank as current employer | Pattern.
- "Career paths": the 3 strongest patterns in one line each (e.g. "consulting → banks", "telecoms → product companies").
- Gaps: Draup doesn't show when the move happened, the job held there or whether it was the last move; check where your own successful hires came from.
- Detail: Two-way companies; Destination companies; rows grouped as counts during cleaning.

RULES
- People list several past employers: never total past-employer counts or turn them into shares.
- Past employers cover the whole career with no date window: say "career history", not a period.
- The person may have done a different job at the feeder: write "worked there before", not "did this role there".
- Parent and subsidiary brands appear as separate rows: group them before labelling, and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles, career history"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where did today's [Role] people in [City] work before? Top past employers vs current employers, labelled Feeder, Two-way or Destination, with 5 feeder companies to add to my search.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of these feeder companies are posting [Role] jobs in [City] right now?
```

```text
Run the same analysis for people with 8 or more years of experience.
```

```text
Run "Recruit from one target company" for the top feeder.
```

```text
Write a two-line outreach opener for people at consulting-firm feeders who might want to move in-house. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Feeders often make the best second ring once the obvious target companies have been worked.
- If consulting firms dominate the feeder list, a "build it in-house" message often lands well.
- Run it with an experience band to see the feeders behind mid-career hires, which often differ from the overall picture.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Where women in a role worked before](../../prompts/11-diverse-talent/worked-before.md): The 10–15 earlier employers that women now in a role in one place most often came from (inferred gender, aggregate counts), grouped by type, so you can recruit from proven feeders and spot routes in from other industries.
- [Where early-career talent works now](../../prompts/12-campus-and-early-careers/early-career-employers.md): The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
