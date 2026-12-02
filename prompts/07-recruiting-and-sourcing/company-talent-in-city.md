[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent at one company in one city

> **An aggregate view of one company's people in a role in one place: how many Draup tracks, their experience mix and tenure, hires and exits, and the companies joiners came from and leavers went to. Counts only.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need to understand a named team before sourcing from it, competing with it or benchmarking against it: how large, how senior, how settled, and who it trades people with. Use "Recruit from one target company" when you also want a go or no-go verdict with pitch hooks, "Who we lose to and hire from" for the company-wide picture, and "Profile the talent pool" for everyone in the role across employers. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner, Staffing & RPO Firms | Everyone | 4–6 min | Talent pool profiles, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | fabrikam.com |
| `[Job title]` | software engineer |
| `[City]` | Hyderabad |
| `[Context]` | Optional: we are opening a team of 40 nearby |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikam.com]
- Job title: [the title people hold, or a function, e.g. software engineer]
- City: [metro area or country, e.g. Hyderabad]
- Context (optional): [e.g. "we are opening a team of 40 nearby"]

STEPS (about 9 lookups)
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose match, retry once by name, show both and ask me. Resolve City to Draup's exact name. Say which names were used.
2. How many and how experienced: pull the spread of total years of experience for current Draup profiles holding the Job title at the company in the City. The sum of that spread is the profile count. Group the years into 0–2, 3–5, 6–10, 11–15 and 16+ and give the median.
3. Tenure: for the same people, years at the company: median, and shares under 3 years, 3–5 and over 10, from that one spread.
4. Job family: pull the company's main job families in Draup and pick the one that holds this title; say which. If none fits, run steps 5–6 for all functions and label them so.
5. Totals: hires into and exits from that job family at the company in the City over the talent-flow window, each with its rate.
6. Where leavers went and where joiners came from, same filters: top 10 companies by exits, and top 10 by hires, each with the opposite direction and net.
7. Clean both lists: drop the company's own parent, subsidiaries and same-name units; flag IT-services and staffing firms; flag any company with a large one-way flow.

OUTPUT
- Bottom line: 2 sentences: how big and how settled this team is, and which way people are moving.
- Recommended next step: who does what, by when, and the number behind it.
- "The team" table: Measure | Value | Base. Rows: profiles holding the title; median experience; experience mix (5 bands); median years at the company; under 3 years; over 10 years; hires and hire rate (flow window, job family); exits and exit rate.
- "Moves" table: Company | Joined from | Left to | Net (moves). Top 5 sources and top 5 destinations, own group removed.
- What it suggests: 2 bullets, e.g. a young or settled team, a feeder relationship, a rival pulling people out.
- Gaps: profiles are people Draup tracks, not headcount; flow is by job family, wider than one title; no reasons for leaving, pay or intent to move; check your own exit and hire records.
- Detail: experience by year, remaining sources and destinations, names dropped as own group.

RULES
- Counts only: never name, list or describe individuals, and never pair one person's title, employer and school.
- Fewer than 10 profiles: write "fewer than 10", give no breakdown and suggest a wider title or place. Under 50: call every share directional.
- Profile counts (by title) and flow counts (by job family) are different bases: never divide one by the other.
- A destination or source with under 5 moves is noise: group it under "others".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries, parent and same-name units before naming destinations; flag large one-way flows as likely transfers, divestitures or layoff waves. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Aggregate Draup view of [Company]'s [Job title] people in [City]: how many profiles, experience mix and median, years at the company, hires and exits over the latest talent-flow window, the top 5 companies joiners came from and the top 5 leavers went to, own group removed. Counts only: no individuals, names or profiles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same view for [Second city] and compare size, tenure and net moves.
```

```text
Run "Recruit from one target company" for this company, title and city to get a go or no-go call and pitch hooks.
```

```text
Split the hires and exits by experience: under 5 years against 5 years and over.
```

```text
Which other cities does this company employ this title in? Top 8 metros with profile counts.
```

## Tips for better results

- Use the title as people write it on profiles; if the count looks low, add the most common variant (for example "software developer") and rerun.
- Read tenure before the move lists: a team with many people under one year is usually growing, not restless.
- Small move counts are normal at city level; lean on the totals and treat single-digit company rows as colour.

## Related prompts

- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
