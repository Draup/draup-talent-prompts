[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where women in a role work

> **The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are building a diverse sourcing target list, briefing an agency, or looking for employers whose teams are more balanced than the market. Use "Benchmark gender mix against rivals" instead when you already know which companies to compare. Use "Women's share by industry for a role" first if you want to choose industries before employers. | Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | data scientist |
| `[Place]` | Bengaluru |
| `[Title variants]` | Optional: senior data scientist, applied scientist |
| `[Exclude]` | Optional: our own company, e.g. Northwind Health |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data scientist]
- Place: [city, metro area or country, e.g. Bengaluru]
- Title variants (optional): [up to 3, e.g. senior data scientist, applied scientist]
- Exclude (optional): [our own company, e.g. Northwind Health — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. Market baseline: count profiles with those titles in the place by inferred gender; market share = women ÷ all.
3. Pull the current employers of women with those titles in the place. Keep the top 15 after merging spelling variants; if a list is too long to read in full, say so and work from its top 100 rows. Flag parent and subsidiary listed separately; list training institutes, bootcamps, staffing and outsourcing firms, "self employed" and odd names separately; label government and universities "public sector".
4. Pull the same employer list for everyone (no women filter).
5. For each top-15 employer: women, all, women ÷ all (steps 3 and 4) and the gap to the market in points; "Not in Draup" for its share if it isn't in the everyone list.
6. Keep my Exclude company out of the ranking; report its share against the market.

OUTPUT
- Bottom line: 2 sentences: where women in this role work, which employers run more balanced teams, and what that means for my target list.
- Recommended next step: one concrete action (e.g. which recruiter targets which 5 employers, by when) and the single number that justifies it.
- "Where women in this role work": Rank | Employer | Women (profiles) | Women % of all | vs market (pts). Top 10 by number of women.
- "More balanced teams": up to 5 employers 5+ points above the market (editable default) with 50+ profiles: recruit from, learn from, or both.
- Gaps: Draup doesn't show official headcount by gender, pay equity, retention or who is open to a move; check where your past women hires came from.
- Detail: employers 11–15; the separate list; the market baseline with unknown share; my Exclude company.

RULES
- Use women ÷ all (unknown included) for employers and the market alike.
- No share under 30 profiles in the everyone list (editable default): counts only.
- Keep training institutes, bootcamps, staffing and outsourcing firms out of both tables.
- Use this for outreach targeting only, never to single out or profile individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of the estimated talent pool or of official headcount; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same employer from the same search run with and without the women filter.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
List the top 10 employers of women (inferred) titled [Job title] in [Place] from Draup profiles, with women's share of each employer's team against the market; flag training institutes and staffing firms; exclude [Exclude].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the top 10 into a sourcing target list with one pitch angle for each employer.
```

```text
Which of these employers are growing or shrinking their workforce, so we know where people may be open to a move?
```

```text
Run "Benchmark gender mix against rivals" for our company and the top 4 balanced employers.
```

```text
Where did women in this role study? Show the top 10 institutions.
```

```text
Combine the top cities from "Cities with more women in a role", these employers and the top schools from "Where women in a role studied" into a 30-day recruiter plan: weekly targets, channels and owners.
```

## Tips for better results

- Employers with a high share are useful twice: as places to recruit from, and as peers whose policies are worth studying.
- Lists include training institutes and contractors because people list courses and agencies as employers; the answer separates them so your target list stays clean.
- Add your market's title variants; the employer picture can shift a lot when the search is broader.

## Related prompts

- [Benchmark gender mix against rivals](../../prompts/11-diverse-talent/rival-benchmark.md): Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.
- [Women's share by industry for a role](../../prompts/11-diverse-talent/industry-mix.md): For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
