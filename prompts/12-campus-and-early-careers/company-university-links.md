[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Universities a company hires from

> **The schools one company's people most often studied at (counts only), its early-career share, and how its school mix compares with the market's schools for the same title and place.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want to see a talent competitor's campus relationships, or your own as Draup sees them, before setting target schools or a campus budget. Use "Schools early-career hires come from" for the market-wide view of juniors in a title, "Schools that produce this talent" for all experience levels across employers, "Track a rival's graduate hiring" for its entry-level postings, and "Top universities for a field" for graduate volumes. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | northwindhealth.com |
| `[Job title]` | Optional: software engineer |
| `[Place]` | Optional: Charlotte |
| `[Context]` | Optional: we compete with them for graduates in the Carolinas |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my campus sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. northwindhealth.com]
- Job title (optional): [the title people hold, e.g. software engineer; default: all titles]
- Place (optional): [a metro area or country, e.g. Charlotte; default: all locations]
- Context (optional): [e.g. "we compete with them for graduates in the Carolinas"]

STEPS (about 5 lookups)
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose match, retry once by name, show both and ask me. Resolve Place to Draup's exact name. Say which names were used.
2. Company schools: pull the schools of current Draup profiles at the company (holding the Job title, in the Place, where given). The list is long: keep the top 15 after cleaning.
3. Clean the list: merge campus, faculty, business-school and renamed variants of one university; move high schools, bootcamps, training providers and online courses to an "other routes" line; show affiliating universities and exam boards (degree bodies with many colleges) with a note.
4. Early-career share: for the same people, pull the spread of total years of experience; early-career = 0–3 years as a share of that one spread, with the median.
5. Market schools (only if I gave a Job title): pull the schools of everyone holding the title in the Place, at any employer; clean it the same way and keep the top 30. With no Job title, skip this step and say the comparison needs one.
6. Compare ranks, first match wins (editable defaults): "Company favourite" = top 10 for the company, outside the market top 30; "Over-indexed" = company rank at least 5 places above its market rank; "Under-tapped" = market top 10, outside the company top 15; "In line" = the rest.

OUTPUT
- Bottom line: 2 sentences: the 3 schools this company's people most often come from, and how that differs from the market.
- Recommended next step: who does what, by when, and the number behind it.
- "Where [Company]'s people studied" table: School | Company profiles | Share of the cleaned top 15 | Market rank | Read. Top 10.
- "Market schools they under-use": up to 5 Under-tapped schools with market profile counts.
- "Early careers": one line: early-career share, median years of experience and the profile base.
- "Other routes in": one line on bootcamps, training providers and other non-degree routes.
- Gaps: schools are self-reported on profiles Draup tracks, not hiring records; no graduation year, degree level or campus-hire flag; the early-career share is experience today, not hires from campus; check your own hires by school.
- Detail: schools 11–15, merged variants, market top 30.

RULES
- Shares are within one cleaned list only; never divide a company count by a market count.
- Under 100 company profiles in the cleaned top 15 (editable default): counts only, no shares or reads; suggest dropping the Job title or widening the Place.
- Never infer nationality, ethnicity or any other trait from school names or locations.
- Fewer than 10 profiles in any group: write "fewer than 10" and give no breakdown.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- School breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
From Draup profiles, which schools do [Company]'s people (optionally [Job title] in [Place]) most often come from? Top 10 after merging campus variants, with counts; the share with 0–3 years of experience; and how the list compares with the schools of everyone holding that title in that place. Counts only, no individuals; never infer nationality or ethnicity from schools.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same view for [Second company] and show which schools the two share and which only one uses.
```

```text
Narrow the company list to people with 0–3 years of experience and show how the top 10 changes.
```

```text
For the top Under-tapped school, run "Brief me before a campus visit".
```

```text
Which degrees and fields do this company's people in [Job title] hold most often?
```

## Tips for better results

- Give a job title and a place where you can; a whole company's school list mostly reflects where its biggest sites are.
- Use the title as people write it on profiles ("software engineer", not a job-family name), and add a common variant if the count looks low.
- Community colleges and training providers can be real pipelines for some roles; read the "other routes" line before discarding it.

## Related prompts

- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Track a rival's graduate hiring](../../prompts/12-campus-and-early-careers/rival-graduate-hiring.md): Whether one competitor is hiring more or fewer juniors than a year ago, measured against its overall hiring, plus the entry-level titles, skills and cities behind the change.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
