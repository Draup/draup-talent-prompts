[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Specialisms with more women in a role

> **Women's share (inferred) across up to 5 specialisms inside one role in one place (for example compliance-focused vs testing-focused security analysts), against the role as a whole, so you know which specialism to lead sourcing and job ads with, or that the mix is much the same throughout.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing a brief or job ad for one role and want to know whether some areas of work inside it hold a more balanced pool than others. Use "Adjacent roles with more women" instead to look at neighbouring roles, and "Gender mix of a talent pool" for the role as a whole. Use "Requirements that narrow the women's pool" to test a hiring manager's must-have list. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[Job title]` | cyber security analyst |
| `[Place]` | London |
| `[Specialisms]` | Optional: governance and compliance: ISO 27001, Auditing; penetration testing |
| `[Context]` | Optional: we hire 12 a year; the team is 18% women |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Cyber Security Analyst]
- Job title: [as people write it on profiles, e.g. cyber security analyst]
- Place: [city, metro area or country, e.g. London]
- Specialisms (optional): [up to 5, each 1–3 skills, e.g. "compliance: ISO 27001, Auditing"; default: you pick]
- Context (optional): [e.g. "we hire 12 a year" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. Get Draup's skill list for the role (ordered).
2. Use my specialisms, or build up to 5 (editable default) distinct areas of work from the top 40 skills on that list, 1–3 skills each, skipping generic ones. Say which skills sit in each.
3. Baseline: count Draup profiles currently holding the job title in the place by inferred gender (women, men, unknown).
4. For each specialism, rerun the count with its skills added (any of them); retry an empty count once with Draup's closest skill name.
5. Per row: profiles, women among known = women ÷ (women + men), unknown share, gap to the baseline in points, and reach = profiles ÷ baseline profiles.
6. Verdict per specialism, first match wins:
   - "Thin" if under 100 profiles (editable default);
   - "More balanced" if 5+ points above the baseline (100–299 profiles) or 3+ points (300+) (editable defaults);
   - "Less balanced" if the same gaps below;
   - "In line" otherwise.
   Mark any row above 15% unknown as directional.

OUTPUT
- Bottom line: 2 sentences: whether any specialism holds a more balanced pool, and what that means for sourcing and the brief.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Specialisms": Specialism | Profiles | Women among known % | vs role (pts) | Verdict. The whole role first, then highest share first.
- "How to use it": up to 3 bullets: the specialism to lead sourcing and the ad with; any requirement that may narrow the pool needlessly (to check with the hiring manager); whether the mix is the same throughout.
- Gaps: skills are self-listed and unverified, and the role count includes profiles listing none of them; Draup doesn't show why shares differ. Check your team's mix and applicant data.
- Detail: skills in each group, men and unknown shares, reach.

RULES
- Rows overlap: never add them up or present them as a split of the role. If every row sits below the role, compare specialisms with each other.
- If every specialism is "In line" or "Thin", or the non-thin rows span under 5 points (editable default), say there is no meaningful difference and point to "Adjacent roles with more women" for bigger levers.
- Use this to widen sourcing and test requirements, never to steer anyone by gender.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by skill and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare women's share (inferred, among known gender) across up to 5 specialisms of [Role] titled [Job title] in [Place], using skill-filtered Draup profile counts against the whole role; say if there is no meaningful difference.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the job ad's requirements so the must-haves match the specialism we actually need and the rest move to nice-to-have. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same specialisms for [Second place] and say whether the pattern holds there.
```

```text
For the most balanced specialism, which employers in this place have the most women with those skills?
```

```text
Run "Adjacent roles with more women" for this role and place to compare the specialism route with neighbouring roles.
```

## Tips for better results

- Specialisms often differ less than people expect; a "no meaningful difference" answer is still useful because it moves attention to cities, adjacent roles or the job ad.
- Group two or three closely related skills per specialism; single niche skills often return too few profiles to compare.
- Long must-have lists can narrow any pool; test which requirements really need to be on day one.

## Related prompts

- [Adjacent roles with more women](../../prompts/11-diverse-talent/adjacent-roles.md): Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.
- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Find a specialty inside a broad role](../../prompts/07-recruiting-and-sourcing/specialty-pool.md): The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- [Where people with a skill stack work](../../prompts/07-recruiting-and-sourcing/skill-stack-employers.md): Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
