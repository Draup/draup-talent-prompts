[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Demand by specialty within a role

> **For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning requisitions or sourcing by unit, setting or practice area, or explaining why one specialty is harder to fill. Use "Job titles employers use for a role" for title wording and levels, and "Compare demand across several roles" when the specialties are separate Draup roles. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Market]` | San Antonio |
| `[Specialties]` | Optional: ICU, emergency, operating room, home health |
| `[Context]` | Optional: we open 20 ICU beds next spring |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role with specialties, e.g. Registered Nurse]
- Market: [one metro or country, e.g. San Antonio]
- Specialties (optional): [up to 5, e.g. ICU, emergency, operating room, home health]
- Context (optional): [e.g. "we open 20 ICU beds next spring"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "San Antonio, Texas Area, United States", or a full country name); if the title isn't a Draup role, use the nearest role. Say which you used.
2. Pull the top 50 posted titles for the role in the market (latest 12 months, job portals excluded). With no specialties given, pick the 5 named most in titles (unit, setting or practice area) and say which. Leave out titles of another occupation (e.g. nurse practitioner within a nurse role) and say how many postings that is.
3. Give each specialty 2–4 title search terms (e.g. ICU: "icu", "intensive care", "critical care"): whole words or phrases, never short abbreviations that match inside other words (use "operating room", not "or").
4. Monthly postings for the 24 most recent complete months, re-sorted by date: once for the role, then once per specialty (titles matching any of its terms). Compute last 12, previous 12 and growth % for each.
5. Coverage: each specialty's share of the role's last-12-month postings, plus the share naming none (generic titles). If shares add up to over 100%, say titles match two specialties.
6. For the largest and the fastest-growing specialty with 100+ postings: top 10 employers, latest 12 months, job portals excluded, titles limited to its terms. Merge named sites and subsidiaries of one group, mark staffing and travel firms, flag employers based mainly in another metro and gig platforms far above their neighbours.
7. Label each specialty (editable defaults; first match wins): Thin = under 50 postings in the last 12 months; No base = no prior-year postings (growth "unknown"); Growing = +10% or more; Shrinking = −10% or worse; else Flat. Add "ahead" or "behind" when growth differs from the role's by 5+ points.

OUTPUT
- Bottom line: 2 sentences: which specialties drive demand and which are moving, and what that means for our requisitions.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Specialty demand": Specialty | Postings (last 12 months) | Share of role | Growth vs prior 12 | Label. By postings, then "No specialty in title", then the role total.
- "Who hires each": Specialty | Top 3 employers (postings) | Staffing share of the top 10.
- Gaps: counts specialties named in titles only, so shares are floors; totals include job-board reposts; no unit-level pay, shift or vacancy data. Compare with your requisitions by unit.
- Detail: search terms, off-role titles left out, employers 4–10.

RULES
- Never rank a Thin or No base specialty first on growth.
- Never show specialty shares without the "No specialty in title" row.
- Employers within 10% of each other are a tie: name both.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings with ICU in the title, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Group [Role] postings in [Market] into up to 5 specialties from job titles (e.g. ICU, emergency, home health), last 12 months vs prior 12: postings, share, growth, and top employers in the largest and fastest-growing.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same specialties in a second market and tell me where the fastest-growing one is easiest to staff.
```

```text
For the fastest-growing specialty, which certifications do its postings ask for most?
```

```text
Add the next 5 specialties from the title list and update the table.
```

```text
Build a sourcing plan by specialty: which employers to target for each, using only these figures.
```

## Tips for better results

- Many postings use a generic title; the specialty shares are floors, so compare specialties with each other rather than reading them as the whole market.
- Specialties that grow while the role overall falls are often where your hardest requisitions will be next year.
- Settings (home health, hospice, outpatient) can matter as much as units for candidates choosing between offers.

## Related prompts

- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [Find a specialty inside a broad role](../../prompts/07-recruiting-and-sourcing/specialty-pool.md): The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- [Stand-in roles for titles Draup doesn't name](../../prompts/00-start-here/stand-ins.md): For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower cut from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
