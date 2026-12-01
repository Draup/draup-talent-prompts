[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Most requested certifications for a role

> **The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Setting requirements for a job ad, deciding which certifications to sponsor, or screening a shortlist. Use "Skills employers ask for in postings" for skills, and "Software and tools named in postings" for products. | Talent Acquisition Leader, Recruiter & Sourcer, L&D & Skills | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Project Manager |
| `[Market]` | Toronto |
| `[Compare with]` | Optional: London |
| `[Context]` | Optional: deciding whether to keep PMP as a must-have |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my credentials analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Project Manager]
- Market: [one city, metro or country, e.g. Toronto]
- Compare with (optional): [a second market, e.g. London]
- Context (optional): [e.g. "deciding whether to keep PMP as a must-have"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Toronto Area, Canada", or a full country name). Say which names you used.
2. Pull the certifications named in postings for [Role] in [Market] (latest 12 months). The list is raw text and long, often several hundred rows: read all of it, not just the first rows.
3. Clean it:
   a. Merge spelling variants into one certification (e.g. "PMP", "PMP certification", "Project Management Professional (PMP)" and "PMP designation" → PMP; "CSM", "Certified ScrumMaster" and "Scrum Master certification" → Certified Scrum Master).
   b. Drop junk: single characters, numbers, cut-off fragments (e.g. "PMP or") and generic words ("Agile", "Management", "Professional", "certification"). Also drop employer accreditations (e.g. trauma-centre or stroke-centre designations), health checks (e.g. vaccinations) and form fields (e.g. date of birth).
   c. Move degrees (e.g. MBA), the role's own licence (e.g. a nursing licence for a nurse role; a role-specific certification, such as a surgical technologist credential, stays in the ranking), "any specialty certification" asks and other roles' credentials (e.g. nurse-practitioner licences in a nurse list) to an "other credentials" note, with mentions. Keep licences that fit the role's industry (e.g. a professional engineering licence for construction project managers) but flag them as sector-specific.
4. Pull the industry breakdown for the same role and market and add up every row, including the unassigned one, for total postings.
5. For each merged certification: Mentions = the sum of its variants; Floor = its largest single spelling ÷ total postings; Ceiling = mentions ÷ total postings, capped at 100% (a posting naming two spellings counts twice).
6. If I gave a second market, repeat steps 2–5 there.

OUTPUT
- Bottom line: 2 sentences: which certifications the market really expects and what that means for my requirements or sponsorship budget.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Top certifications": Rank | Certification | Mentions (last 12 months) | Share of postings (floor–ceiling) | Verdict. Top 10, ranked by mentions after merging.
- "Other credentials": degrees and other professions' licences seen, on one line.
- If compared: one line for each certification that ranks very differently in the second market.
- Gaps: Draup doesn't show whether a certification is required or preferred, or how many candidates hold it; check your shortlists. Very long lists stop at about 500 spellings, so ceilings run slightly low.
- Detail: the variants merged into each of the top 5.

RULES
- Verdict on the midpoint of floor and ceiling (editable defaults): must-ask 25%+; common 10–24%; niche under 10%. With 10+ spellings, say the floor badly understates it.
- Never present the ceiling alone as "X% of postings"; always show the range.
- Under 300 postings in total (editable default): call the ranking directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "mentions in postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Certification, tool and benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 10 certifications in [Role] postings in [Market], last 12 months: merge spelling variants, drop junk, and show mentions, share of postings (floor to ceiling) and a must-ask, common or niche verdict for each.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite our requirements so only must-ask certifications are required and the rest are listed as preferred. Check your Draup licence before publishing Draup data externally.
```

```text
Which certifications appear more in senior postings (5+ years) than in junior ones?
```

```text
Compare the top 5 certifications for this role across three countries.
```

```text
Suggest a certification-sponsorship shortlist for our team based on these results.
```

## Tips for better results

- Read the floor-to-ceiling range rather than a single number: postings often spell the same certification two ways.
- Certifications that are "common" but not "must-ask" are good candidates for "preferred" rather than "required"; it widens your pool.
- Sector licences (engineering, accounting) can top the list for some roles; decide whether your role really needs them before copying the market.
- Certifications with many spellings (life-support cards, project-management credentials) have a low floor; the midpoint is the fairer read.

## Related prompts

- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Software and tools named in postings](../../prompts/06-hiring-demand/tools.md): The top 15 software products, platforms and AI assistants named in postings for one role in one market, merged across Draup's product and skill lists, grouped by type, with each one's share of postings.
- [Which certifications to fund](../../prompts/08-skills-and-roles/certifications-to-fund.md): A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.
- [Credential stack for a role](../../prompts/07-recruiting-and-sourcing/credential-stack.md): The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
