[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Profile the talent pool

> **An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning a sourcing campaign, briefing an agency, or pitching a client on a hard-to-fill role and need to know who these people are in aggregate. Use "Which industries hold the talent" instead when you want the industry view against hiring demand. This prompt gives the whole profile in one pass; use "Target companies to source from", "Schools that produce this talent", "Credential stack for a role" or "How movable is this talent pool" for one slice in depth. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 4–6 min | Talent pool profiles, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | supply chain analyst |
| `[Place]` | Chicago |
| `[Title variants (optional)]` | supply chain planning analyst, supply planner |
| `[Exclude (optional)]` | our own company, e.g. Contoso Retail |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as written on profiles, e.g. supply chain analyst]
- Place: [city or metro area, e.g. Chicago]
- Title variants (optional): [up to 3, e.g. supply chain planning analyst, supply planner]
- Exclude (optional): [our own company, e.g. Contoso Retail — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name (e.g. Chicago → Greater Chicago Area, United States). Draup's people lists match job titles as written on profiles, not Draup role names: use my Job title plus any variants, and say which titles were searched.
2. Pull the current-employer breakdown of Draup profiles with those titles in the place. Lists can run to hundreds of rows: keep the top 15 after merging spelling variants of one company, flagging parent and subsidiary listed separately, look-alike companies (e.g. a small firm abroad with many local profiles) and implausible names. Work out the top 10's share of all profiles in the list. Drop my Exclude company from the ranking but report its count.
3. Pull the schools list: keep the top 10 degree-granting institutions after merging campus, department and business-school variants of one university; drop high schools, bootcamps, online course platforms and professional bodies.
4. Pull the certifications list (often hundreds of rows): top 10 after merging variants; drop degrees, courses and junk. Under 5 profiles (editable default) = anecdotal.
5. Pull tenure at current employer and total years of experience (both with medians). Work out the share with under 2 years' tenure and the share with 10+ years' experience.
6. For scale only, resolve the closest Draup role and pull its talent-size estimate in the place (estimate, 95% range, projected growth); show it apart from profile counts.

OUTPUT
- Bottom line: 2 sentences: who these people are in aggregate (where they work, how mobile they are) and how to approach them.
- Recommended next step: one concrete action (e.g. which recruiter builds a target list from which employers, by when) and the single number that justifies it.
- "Where they work now": Rank | Employer | Profiles | Share of the list. Top 10.
- "Background and mobility": top 5 schools; top 5 certifications; median tenure and median experience; share under 2 years' tenure.
- Gaps: Draup doesn't show who is open to move, pay by employer, or people with other titles doing the same work; check where your past hires came from.
- Detail: employers 11–15, schools and certifications 6–10, the talent estimate for scale.

RULES
- Call the pool concentrated if the top 10 employers hold over 40% of profiles, mixed at 20–40%, fragmented under 20% (editable defaults): concentrated favours a target-company approach, mixed favours named targets plus broad outreach, fragmented favours broad outreach and advertising.
- Each list has its own base: show shares within a list only, never divide one list's count by another's.
- Under about 50 profiles in a list: call the profile directional and suggest title variants.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "median years at current employer"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the place and every title came back in each list; a missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, school, certification or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits, including from schools. Keep the top 10–15 rows and merge spelling variants.
- Seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Keep to about 450 words including tables, at most 2 tables up front; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Profile people titled [Job title] in [Place] from Draup profiles, in aggregate: top 10 current employers and their share, top schools and certifications (variants merged), tenure and experience medians, and how concentrated the pool is.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of these employers are growing or shrinking their workforce, so we know where people may be open to a move?
```

```text
Where did these people work before their current employer? Show the top 10 previous employers.
```

```text
Turn the top 10 employers into a sourcing target list with one pitch angle for each.
```

```text
Write a client-ready market snapshot from this for [Client]. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Add the two or three title variants your market uses; people lists match titles as written, so variants can change the picture.
- A concentrated pool favours a targeted approach to a few employers; a fragmented one usually favours broad advertising and referrals.
- School and certification lists are raw; the answer merges variants, but sanity-check anything surprising with a local recruiter.
- If the answer stops early in your chat tool, ask for one list at a time, starting with current employers.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- [Women's share by industry for a role](../../prompts/11-diverse-talent/industry-mix.md): For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `visualize_account`, `visualize_schools`, `visualize_certifications`, `visualize_current_org_experience`, `visualize_work_experience`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`

Status: **tested live**. Prompt id: `sourcing-pool-profile`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
