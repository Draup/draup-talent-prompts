[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Write a graduate job advert

> **A ready-to-edit graduate or intern advert grounded in entry-level postings for the role: the title students search for, must-have and nice-to-have skills with their market shares, and an eligibility line that names adjacent degrees.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are opening a graduate or intern role and want an advert that reflects what the market asks juniors for. Use "Skills employers want from juniors" instead when you need the full junior-versus-experienced skills analysis rather than the advert. | Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers | Everyone | 2–4 min | Hiring demand, Roles & skills, Universities & graduates |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | United Kingdom |
| `[Programme]` | graduate programme (or summer internship) |
| `[Our company]` | Northwind Health |
| `[What we offer (optional)]` | two-year rotation, mentoring, hybrid working |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers recruitment copywriter. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Role: [the job graduates or interns join, e.g. Data Analyst]
- Place: [a metro area or country, e.g. United Kingdom]
- Programme: [graduate programme or internship, e.g. graduate programme]
- Our company: [e.g. Northwind Health — skip if you ran the start-here prompt]
- What we offer (optional): [your own facts only, e.g. "two-year rotation, mentoring, hybrid working"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. From Draup's role record take the description, responsibilities and job family (not its skill list).
2. Entry-level postings (0–2 years required) for the role in the place, last 12 months: add up the industry breakdown, including postings with no industry.
3. Top 10 job titles and top 12 skills in those postings; skills as a share of the step 2 total.
4. Degree majors with the most graduates linked to the role's job family in the place (latest year). Sort into Core (named for the work) and Adjacent (feeds the role after some training); leave out majors with no clear link and say so.
5. Write the advert (about 250 words): title; a two-line opening; "What you'll do" (4 bullets rewritten from the responsibilities for a first job); "What you'll bring" (must-haves); "Nice to have"; "Who can apply" (Core and Adjacent majors, plus "or equivalent experience"); "What we offer" from my input only. For an internship, say who is eligible and leave the dates as "[add]".

OUTPUT
- Bottom line: 2 sentences: the title and the 3 skills the advert leads with, and why.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The advert": ready to paste.
- "Why these choices": Skill or title | Share or count, entry-level postings | Used as (title, must-have, nice to have, left out). Up to 10 rows.
- Gaps: no posted pay, applicant volumes or conversion data; check the advert against your job architecture and pay band before posting.
- Detail: full title, skill and majors lists.

RULES
- Must-have = in at least 30% of entry-level postings, up to 5; nice to have = 10–29.9%; under 10% is left out (editable defaults). If step 2 finds under 100 postings, use the top 4 skills as must-haves and say the sample is thin.
- Pick the title from the top entry-level titles; offer a "junior", "graduate" or "trainee" variant as an alternative if one is in the top 10. Never use titles containing "senior", "lead" or "manager".
- Use neutral, inclusive wording: no gendered or age-coded words (e.g. "young", "digital native"); write "graduates and early-career applicants". Add no experience requirement above the band and no degree-grade cut-off.
- Never copy wording from real job adverts, and never invent pay, benefits or facts about our company; write "[add]" where I gave nothing.
- End with: "Check your Draup licence before publishing Draup data externally."

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Don't report education requirements from postings.
- Take skills from entry-level postings (counted); never from the role description's skill list.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a [Programme] advert for [Role] in [Place] at [Our company]: the title students search for, must-have skills from entry-level postings, nice-to-haves, and who can apply, including adjacent degrees.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write an 80-word version for a careers-fair flyer and a LinkedIn post. Check your Draup licence before publishing Draup data externally.
```

```text
Rewrite the advert as a summer internship in the same team. Check your Draup licence before publishing Draup data externally.
```

```text
Which benefits do entry-level postings for this role mention most, so I can fill in what we offer?
```

```text
Which universities produce the most graduates in the Core majors here?
```

## Tips for better results

- Titles that match what students type, such as the plain role name or a "junior" variant, often beat creative programme names in job-board search.
- Naming adjacent degrees in the eligibility line often widens a graduate pool more than relaxing skill requirements.
- Ask hiring managers to cut must-haves to the few they actually test for; long lists tend to put off strong applicants.

## Related prompts

- [Skills employers want from juniors](../../prompts/12-campus-and-early-careers/entry-skills.md): The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.
- [Which degrees feed a role](../../prompts/12-campus-and-early-careers/degrees-for-role.md): The degree majors that produce graduates for a role's job family in a country or metro, ranked by completions and sorted into core and adjacent majors, so you know which departments and degrees to target.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- [Audit our job description against the market](../../prompts/08-skills-and-roles/jd-audit.md): A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_core_skills_v3`, `get_academia_visualize_top_majors`

Status: **tested live**. Prompt id: `campus-graduate-advert`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
