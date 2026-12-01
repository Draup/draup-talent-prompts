[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Are we hiring from the right companies?

> **A side-by-side of the companies your last year's hires for one role came from and the companies where that role's talent actually works in your city, showing the big employers you never recruit from, how much you lean on two or three sources, and three companies to add next quarter.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At a quarterly sourcing review, or when a role keeps filling from the same few companies. Use "Target companies to source from" for the pool view on its own, "Feeder companies behind a role" for the companies that train the talent and then lose it, and "Check our exit data against Draup" for the same check on leavers. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[City]` | London |
| `[Our hires by previous employer]` | Fabrikam Services 4; Contoso Services 3; Contoso Bank 3; Adatum Bank 2; a startup 5; unknown 4 |
| `[Our company]` | Optional: contosoretail.com |
| `[Context]` | Optional: we avoid consultancies |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [a role we hire often, e.g. Data Engineer]
- City: [metro area, e.g. London]
- Our hires by previous employer: [last 12 months, ATS company counts, no names, e.g. "Fabrikam Services 4; Contoso Services 3; Contoso Bank 3; Adatum Bank 2; a startup 5; unknown 4"]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we avoid consultancies"]

STEPS
1. Resolve Role and City; say which names were used. Find Our company by website; if the match looks wrong (a subsidiary, another organisation, a loose name match), retry by name, show both and ask me.
2. Pool: current employers of people holding Role in City (Draup profiles), top 30 after dropping self-employed, freelance, universities, our group and mis-matched rows (a generic name or foreign unit with an implausibly high count: set aside, say so). List academies and graduate programmes that place trainees at clients separately; never Untapped unless we hire at entry level. Merge group units; tag each: bank or fintech, consulting or IT services, product or tech, other.
3. Our list: total hires; set aside unknown and generic rows ("a startup") with their share. Each named company: pool rank (1–30) or "outside top 30", exact name matches only.
4. Measures:
   - Concentration: share of named hires from our top 3 sources.
   - Coverage: how many of the pool's top 10 supplied a hire.
   - Untapped: pool top 15 that supplied none, largest first.
   - Off-map: our sources outside the top 30 with 15%+ of named hires (editable default): niche routes, not errors.
5. Verdict, first match wins (editable defaults):
   - "Unreadable": under 10 named hires, or unknown and generic rows over half of hires.
   - "Narrow": top 3 sources over 50% and coverage 2 of 10 or fewer.
   - "Well spread": coverage 5 of 10 or more and top 3 at 50% or less.
   - "Partly tapped": everything else.
6. Optional, with Our company: Draup's top 10 sources of hires into us (City's country, latest 12 tracked months, the 1–3 job families closest to Role (search family names), named; group units merged; staffing firms flagged). Note overlaps and Draup sources missing from our list; under 30 moves in total, directional only.
7. Pick 3 Untapped companies to add next quarter, favouring the types of our top sources unless Context rules them out.

OUTPUT
- Bottom line: 2 sentences: the verdict, and the biggest pool we don't recruit from.
- Recommended next step: who adds which companies to which search, by when, and the rank behind it.
- "Our sources vs the pool": Company | Our hires (share of named) | Pool rank (profiles) | Type. Our top sources, then untapped top-10 employers; 10 rows max.
- "Add next quarter": Company | Pool rank (profiles) | Why. 3 rows.
- One line: concentration, coverage, verdict.
- Gaps: profiles show where people work, not whether they'll move; Draup has no applicant or offer data.
- Detail: cleaned pool top 30; academies and set-aside rows; Draup's hires-into-us table if run.

RULES
- Our counts are people; Draup's are profiles or job moves: compare ranks and shares within each list, never divide one by the other.
- Work only from the company counts I pasted; never ask for or repeat candidate names or records.
- A staffing firm or consultancy on our list may be the route, not the employer: flag it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; a missing row is not zero: retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only (counts by employer); never individuals' names or profiles. Profile counts are not the talent pool.
- Talent flow counts job moves over 12 months ending about 3 months ago: print the window; no percentages on fewer than 30 moves.
- Keep to about 500 words, at most 2 tables before Gaps; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare where our [Role] hires in [City] came from ([Our hires by previous employer]) with where that talent works now: concentration, coverage of the top 10 employers, untapped pools, verdict and three companies to add.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Recruit from one target company" for the first company on the add list.
```

```text
Repeat the check for [Second role] and show which untapped employers appear for both roles.
```

```text
Run "Candidate pitch versus target employers" for the three companies to add next quarter.
```

```text
Turn the side-by-side into one slide for the quarterly sourcing review.
```

## Tips for better results

- Export source-of-hire from your ATS as company counts only; candidate names are never needed.
- Clean 'previous employer' in your ATS first: agencies and recruitment firms recorded as the source hide the real employer.
- A narrow source list is not always bad: if two sources convert well, keep them and add one new type rather than many companies.
- Run it each quarter with the same role and city so you can see whether the add list actually changed where hires came from.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Feeder companies behind a role](../../prompts/07-recruiting-and-sourcing/feeder-companies.md): The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- [Check our exit data against Draup](../../prompts/05-talent-competitors/exit-data-check.md): A side-by-side of where your HR system says leavers went and where Draup sees them go, with the matches and gaps per company and a short guide to which source to quote for which question.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
