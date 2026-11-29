[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Decode a company's job ads

> **How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before writing outreach to a company's people, calibrating your own job description against a rival, or briefing a hiring manager. Use "Recruit from one target company" (profile-only mode) for who already does the role there, and "Compare our role with rivals' postings" to compare several companies at once. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Hiring demand, Roles & skills, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | goldmansachs.com |
| `[Role]` | Data Engineer |
| `[Location (optional)]` | India |
| `[Context (optional)]` | we compete with them for lakehouse engineers in Bengaluru |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my recruiting researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. goldmansachs.com]
- Role: [e.g. Data Engineer]
- Location (optional): [country or metro, e.g. India; default: all]
- Context (optional): [e.g. "we compete with them for lakehouse engineers in Bengaluru"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name. Match the role to Draup's role list (exact name) and the location to Draup's place name; say which were used.
2. Count the company's postings for the role in the last 12 months (total, including postings with no industry tag), with my location if given.
3. Pull the top 10 job titles for those postings. Read them for levels (e.g. analyst, associate, vice president; I, II, III) and team or platform names.
4. Pull the top 15 skills in the company's postings for the role, with counts; share = postings with the skill ÷ the step-2 total.
5. Pull the same role across the company's primary industry: total postings and the top 40 skills, to compute industry shares the same way.
6. Read the 3 newest full job ads for the role at the company. For each, note: location, team, minimum years of experience, must-have skills, named tools and platforms, what the work is (2-3 short phrases) and any stated working pattern. Ads carry no pay.
7. Compare: skills where the company's share is at least 15 points above or below its industry; typical minimum years; levels used.

OUTPUT
- Bottom line: 2 sentences: how this company frames the role differently from its industry and what that means for recruiting against it or from it.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter rewrites outreach around the two platforms their ads stress, this week") and the evidence behind it.
- "How they write the role": Element | Their ads | Industry. Rows: levels and titles, minimum experience, core stack, distinctive skills, teams named, main locations.
- "Skills vs industry": Skill | Company share | Industry share | Gap (points). Top 8 gaps.
- "Pitch angles": 3 bullets: fact, then the angle (for outreach to their people, or for our own job description).
- Gaps: no pay; ads are templates and may overstate requirements; postings show intent, not hires.
- Detail: title list; one-paragraph summary per ad; the windows.

RULES
- Skill gaps need at least 20 company postings for the role (editable default); with fewer, describe the ads instead of computing shares.
- Quote at most 10 words from any ad; summarise the rest.
- Leave out equal-opportunity statements and other boilerplate when summarising ads.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, role and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of the company's postings for the role"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Company job postings carry no pay.
- Take a role's skills from job postings (counted); never from a role description's skill list.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Decode [Company]'s job ads for [Role] (optional [Location]): postings and titles (12 months), levels and teams named, minimum experience, top skills vs its industry (share gaps), summaries of the 3 newest ads, three pitch angles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same decode for [Rival company] and show where the two companies' ads differ most.
```

```text
Rewrite our job description for [Role] so it competes with theirs, keeping our real requirements. Check your Draup licence before publishing Draup data externally.
```

```text
Which locations do their ads for this role name most often, and how has that changed in the last 6 months?
```

```text
Run "Recruit from one target company" in profile-only mode for the same company and title.
```

## Tips for better results

- Team and platform names in titles (a "lakehouse" or "payments platform" team) make strong hooks for outreach to that company's people.
- Industry shares are computed the same way as the company's, so a 20-point gap is a real difference in emphasis, not a volume effect.
- Large firms reuse JD templates; reading three recent ads usually shows which parts are boilerplate and which are specific.

## Related prompts

- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [What top employers' job ads ask for](../../prompts/06-hiring-demand/read-jds.md): A side-by-side read of recent real job descriptions from 2–3 top employers for one role: years asked, must-haves, tools, scope and selling points, set against the skills the whole market asks for.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_core_skills_v3`, `get_job_descriptions`

Status: **tested live**. Prompt id: `company-job-ads`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
