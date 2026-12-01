[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Credential stack for a role

> **The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Writing a search or a job ad where certifications matter (project management, cloud, security, healthcare, safety). Use "Build a Boolean search string" instead for titles and skills. Use "Where credential holders work and live" when you want to search on one credential. | Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills | Everyone | 2–4 min | Hiring demand, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Project Manager |
| `[Place]` | Singapore |
| `[Required certifications]` | Optional: PMP, PRINCE2 |
| `[Context]` | Optional: IT projects, not construction |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Project Manager]
- Place: [city or country, e.g. Singapore]
- Required certifications (optional): [the hiring manager's list, e.g. PMP, PRINCE2]
- Context (optional): [anything else, e.g. "IT projects, not construction"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which names were used.
2. Asked: pull the certifications named in job postings for [Role] in [Place] in the last 12 months. Merge spellings and formats into one credential ("PMP certification", "Project Management Professional (PMP)" → PMP), and drop junk tokens, methods (Agile, Waterfall), company standards (ISO 9001, unless it is a personal auditor certificate), degrees, licences, issuing bodies and vendor names on their own, and credentials for a different job (e.g. nurse-practitioner boards for a staff-nurse search). Rank the top 10 merged credentials by postings mentioning them.
3. Held: certifications on profiles of people holding [Role] in [Place] today. Merge and drop the same way, plus online course completions, short learning badges and hobby certificates. Rank the top 10 merged credentials by profiles listing them.
4. Compare by rank only; first match wins:
   - Core: in the top 5 of both lists.
   - Ask-heavy: in the asked top 10 but outside the held top 10 (filtering on it shrinks the pool sharply).
   - Held-heavy: in the held top 10 but outside the asked top 10 (a good search signal, rarely required).
   - Other: the rest. Also tag Niche or local: country-specific schemes or credentials that mark a sub-segment (e.g. a site-safety course that points to construction projects); say which segment.
5. If Context narrows the job (e.g. IT, not construction), say which credentials belong to the other segment and leave them out of the advice.
6. For each Required certification: its rank in both lists and a verdict: filter on it, nice to have, or don't filter.

OUTPUT
- Bottom line: 2 sentences: the credential stack that defines this role here, and the one requirement most likely to shrink the pool.
- Recommended next step: one action (e.g. "move X from required to preferred before the search goes live") and the data point behind it.
- "Asked vs held" (top 10): Credential | Postings mentioning (last 12 months) | Profiles listing it | Pattern.
- "Search advice": Filter on / Nice to have / Don't filter, one line each.
- Gaps: Draup can't verify that a listed certification is current; postings and profiles phrase credentials loosely; check what your successful hires held.
- Detail: the variants merged into each credential; items dropped as junk or non-certifications.

RULES
- Posting and profile counts are different bases: compare ranks only, never the raw numbers.
- Merged counts can double-count a posting or profile that names two variants: write "about".
- Keep vendor product certifications (cloud, security, ERP): they are real credentials.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings mentioning, last 12 months"; "profiles listing, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Certification lists are raw text: merge spelling variants and drop junk before ranking the top 10. Don't report education requirements from postings.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Certifications in postings vs on profiles for [Role] in [Place]: merged top 10 each, labelled Core, Ask-heavy, Held-heavy or Niche, and a verdict on [Required certifications].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same comparison for people with 3–7 years of experience.
```

```text
Rewrite the requirements section of our job ad using this advice. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same check for [Peer role] in [Place].
```

```text
Run "Build a Boolean search string" and include the Core credentials as a block.
```

## Tips for better results

- Ask-heavy credentials are often the quickest way to unblock a stuck search: moving one to preferred can widen the pool a lot.
- Give the Context for broad roles such as Project Manager: credentials often split by segment.
- Held-heavy credentials make good search keywords even when they aren't required.

## Related prompts

- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Where credential holders work and live](../../prompts/07-recruiting-and-sourcing/credential-holders.md): Where people who list a given certification (e.g. CCRN, CISSP, PMP) live by metro and work by employer, what jobs they hold, and which employers ask for it in postings.
- [Most requested certifications for a role](../../prompts/06-hiring-demand/certifications.md): The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- [Which certifications to fund](../../prompts/08-skills-and-roles/certifications-to-fund.md): A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
