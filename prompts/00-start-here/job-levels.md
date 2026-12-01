[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Turn our job levels into experience bands

> **Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After "Match your watch-list to Draup's names", when your roles carry levels and you want later answers to say "a level III Data Engineer" instead of "a Data Engineer". Use "Pay by years of experience" instead for a full pay ladder by years, and "Junior, mid and senior availability" for the seniority mix of a pool. | Total Rewards & Compensation, Workforce Planner & People Analytics, HR Business Partner, Recruiter & Sourcer | Everyone | 4–6 min | Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Data Scientist |
| `[Place]` | Bengaluru |
| `[Our levels, with typical years if you have them]` | Engineer I: 0–2 yrs, II: 2–5, III: 5–8, Senior: 8+ |
| `[Context]` | Optional: offers are made at a level |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles (up to 3): [e.g. Data Engineer, Data Scientist — skip if you ran "Tell your AI your hiring context"]
- Place (one city or country): [e.g. Bengaluru — skip if you ran "Tell your AI your hiring context"]
- Our levels, with typical years if you have them (up to 5): [e.g. Engineer I: 0–2 yrs, II: 2–5, III: 5–8, Senior: 8+]
- Context (optional): [e.g. "offers are made at a level"]

STEPS
1. Resolve inputs to Draup's exact names and say which names were used.
2. For each role, pull Draup's experience spread in the place: the years at which a third and two-thirds of Draup profiles are reached. These marks split Draup's junior, mid and senior bands (to 20+ years): thirds of profiles, not seniority, so several levels can share a band. Counts are profiles, not talent size.
3. Give each of my levels a years range. Use my typical years where I gave them; otherwise spread my levels across Draup's bands, lowest level from 0 years and top level ending at 20+ (editable default), and mark those ranges "proposed". Touching ends (0–2, 2–5) are fine; flag gaps or real overlaps (2–5, 4–8) in my years.
4. For each level, pull talent size (experience filter) and modelled median base pay, all roles in one lookup each. Pull the all-experience pay once, for its 10th percentile.
5. Sense-check the ladder: median pay should rise level by level. Flag a level whose pay falls or stays flat. A role missing from an experience-filtered pull has no experience curve here: show its all-experience median, labelled.

OUTPUT
- Bottom line: 2 sentences: how my levels line up with Draup's experience bands, and the one level that looks out of line.
- Recommended next step: who confirms the ranges, by when, and the data point behind it.
- "Level map" (up to 10 rows): Role · Level | Years (mine or proposed) | Draup band | Talent size (people, Draup estimate) | Median base pay (modelled; local and USD).
- "MY LEVEL BANDS": one plain-text block, e.g. "Data Engineer: I = 0–2 yrs; II = 2–5 yrs", ready to paste under MY DRAUP NAMES in your setup prompt.
- Gaps: what Draup lacks; check internally tenure at each level and recent offers.
- Detail: Role | First mark | Second mark (years) | Profiles; then Level map rows that didn't fit.

RULES
- Say once that Draup holds years, not grades: the map is a proposal for my job-architecture owner, not a Draup fact.
- A level whose median equals the all-experience 10th percentile sits at Draup's pay floor for the role: say so rather than reading it as a market rate.
- A level resting on fewer than 30 Draup profiles is indicative only: mark it.
- Under an experience filter the salary count is the role's total: never quote it for a level.
- First pass: 3 roles, up to 5 levels, one place (about 16 lookups for 4 levels); offer to continue.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role came back in each answer. A missing row means Draup didn't recognise the name or has no data for that filter, not zero: say which ones.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency and the USD equivalent using Draup's own exchange rate. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate. Experience filters shrink the pool and remove the growth figure: say which filter was applied.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map our levels [Our levels, with typical years if you have them] for [Roles] in [Place] to years-of-experience ranges using Draup's experience bands; show talent size and modelled median base pay per level, flag levels out of line, and give a paste-ready MY LEVEL BANDS block.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add MY LEVEL BANDS to my ABOUT ME and use them whenever I mention a level.
```

```text
Run the same level map for [Place 2] and show where the years ranges or pay steps differ.
```

```text
Which level has the smallest talent pool here, and would widening its years range by two years help?
```

```text
Run "Pay by years of experience" for [Role] in [Place] so I can see the full ladder behind these levels.
```

## Tips for better results

- If you know the typical years for each level, give them: the map then checks your architecture rather than proposing one.
- A level whose pay doesn't rise above the one below often means the years ranges overlap in practice; ask your compensation lead before changing grades.
- Draup's bands come from the spread of real profiles in the place, so the same level can map to different years in different countries.
- For niche roles in mid-size cities, Draup may have pay only across all experience levels; the map says so, and your own placement data fills the gap.

## Related prompts

- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md): Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
