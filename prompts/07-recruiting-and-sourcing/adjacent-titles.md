[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Adjacent titles to widen the search

> **The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your search returns too few people or the hiring manager's title is unusual. Use "Build a Boolean search string" instead when you're ready to turn the titles into a ready-to-paste string. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand, Talent pool profiles, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | UX Designer |
| `[City]` | Berlin |
| `[Must keep]` | Optional: design-system experience |
| `[Context]` | Optional: current search returns under 50 people |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the req's title, e.g. UX Designer]
- City: [metro area, e.g. Berlin]
- Must keep (optional): [non-negotiables, e.g. design-system experience]
- Context (optional): [anything else, e.g. "current search returns under 50 people"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used (e.g. "UX Designer" may resolve to "UI/UX Designer").
2. From Draup's role definition for [Role], take the description, responsibilities and peer roles (roles in the same job family). Ignore any skill list in the definition.
3. Posting titles: the normalised job titles in postings for [Role] in [City] in the last 12 months (top 15, job boards excluded).
4. Profile titles: the titles people holding [Role] in [City] use on their profiles. Merge punctuation and word-order variants ("ux/ui designer", "ui/ux designer"), drop freelance and multi-job strings, set seniority words aside, and keep the top 15.
5. Compare the two lists: where does employers' wording differ from what people call themselves? That gap is where searches miss people.
6. From the peer roles, pick up to 4 whose responsibilities overlap most with [Role] and say why in a few words. Size [Role] and these peers in [City]: talent size, 95% range and projected supply growth (yearly average, next 3 years), in one pass for the one place.
7. Classify every candidate title: Same job, different label (add); Overlap (add with a skill screen, and name the screen); Different job (leave out). Base it on the description, responsibilities and Must keep; when unsure, choose Overlap.

OUTPUT
- Bottom line: 2 sentences: how much wider the search can go and the one title most worth adding.
- Recommended next step: one action (e.g. "add these 4 titles to the live search today") and the single data point that justifies it.
- "Titles to add" (up to 10): Title | Seen in (postings, profiles or both) | Count (say postings or profiles) | Fit | Screen for.
- "Peer roles by local pool": Role | Talent size (95% range) | Growth/yr (projected) | Fit.
- "Label gap": one or two lines on how employers and candidates word this job differently.
- Gaps: Draup doesn't show internal job titles at target companies; check your ATS for the titles of past successful hires.
- Detail: titles left out and why; the merged posting and profile title lists.

RULES
- Posting counts and profile counts are different measures: never add them, divide them or rank them together.
- Peer roles come from the same job family and can be loose: drop any that don't share the core responsibilities.
- Don't add peer-role pools into one total unless I ask; if I do, call it a rough upper bound.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Titles employers post and titles people use for [Role] in [City], the gap between them, and up to 4 peer roles sized locally; classify each as add, add with a screen, or leave out.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Build a Boolean search string" using the Same and Overlap titles.
```

```text
Size the top 3 peer roles in two other cities: [cities].
```

```text
Which skills in postings separate [Peer role] from [Role]?
```

```text
Rewrite our job title so it matches the wording candidates use. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- The biggest wins often come from the label gap: employers and candidates using different words for the same job.
- Keep Overlap titles and add a skill screen, rather than dropping them.
- Peer roles with small local pools are rarely worth a separate search; fold them into the main one.

## Related prompts

- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Adjacent roles with more women](../../prompts/11-diverse-talent/adjacent-roles.md): Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
