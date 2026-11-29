[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Skills employers want from juniors

> **The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are designing a graduate academy, a campus curriculum partnership or junior interview criteria. Use "Who is hiring entry-level talent" instead when you need the size and trend of entry-level demand rather than its content. Use "Write a graduate job advert" when you want the advert itself. | L&D & Skills, DEI & Early Careers, Talent Acquisition Leader | Everyone | 2–4 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[Place]` | United States |
| `[Junior band (optional)]` | 0–2 years required |
| `[Experienced band (optional)]` | 5 or more years required |
| `[Context (optional)]` | our graduate academy runs 12 weeks and covers networking and Python |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire juniors into, e.g. Cyber Security Analyst]
- Place: [a metro area or country, e.g. United States]
- Junior band (optional): [years required in the posting; default 0–2 years (editable default)]
- Experienced band (optional): [default 5 or more years (editable default)]
- Context (optional): [e.g. "our graduate academy runs 12 weeks and covers networking and Python"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Cybersecurity Analyst → Cyber Security Analyst; United States → United States of America).
2. Count postings in each band for the role and place, last 12 months: add up the industry breakdown, including postings with no industry.
3. Pull the top 15 skills asked for in junior postings and the top 15 in experienced postings, with posting counts.
4. Turn every count into a share of its band's postings (step 2). For skills that appear in only one top-15 list, mark the other share "below top 15".
5. Classify each skill (editable defaults; first match wins):
   - "Junior entry ticket": junior share is 3 or more points higher than experienced share, or the skill is in the junior top 15 only.
   - "Grows with experience": experienced share is 5 or more points higher.
   - "Baseline": everything else (asked at every level).
6. Pull the top 8 soft skills for junior postings and drop obvious extraction noise (e.g. "Improvisation" for an analyst role).

OUTPUT
- Bottom line: 2 sentences: what juniors must bring on day one versus what they can learn on the job, and what that means for our graduate programme.
- Recommended next step: one concrete action (e.g. "L&D lead to add triage practice to week 2 of the academy") and the single number that justifies it.
- "What juniors are asked for": Skill | Junior share of postings | Experienced share | Gap, points | Type. Top 12, Junior entry tickets first.
- "Build into the programme": 3 bullets, each naming a skill, its junior share and how to cover it (classroom, project, certification); compare with Context if given.
- Gaps: no proficiency levels in postings and no reliable education requirements; check your own junior performance reviews for the skills that predict success.
- Detail: both full top-15 lists with counts, the soft-skill list, and the posting totals per band.

RULES
- A posting counts once for every skill it lists, so shares don't add to 100%.
- Compute shares only when a band has at least 200 postings (editable default); otherwise show counts and say the sample is thin.
- Don't report education or degree requirements from postings; they are not reliable here.
- Skill names keep Draup's wording; merge only obvious duplicates and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "share of junior postings, last 12 months, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare skills in junior (0–2 years) vs experienced (5+ years) postings for [Role] in [Place], as % of postings: which skills juniors must already have, which come later, and what our graduate programme should teach.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which certifications appear most in junior postings for this role? Merge spelling variants first.
```

```text
Run the same comparison for a second role our graduates move into after two years.
```

```text
Turn the programme bullets into a 12-week graduate academy outline.
```

```text
Which degrees feed this role in the same place?
```

## Tips for better results

- Skills that juniors are asked for more often than seniors are often the hands-on tasks teams hand to new starters; they make good first projects.
- Run the experienced band as well even if you only hire graduates: it shows what your promotion criteria will need in two to three years.
- Use the same bands every time you rerun this so the shares stay comparable.

## Related prompts

- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Write a graduate job advert](../../prompts/12-campus-and-early-careers/graduate-advert.md): A ready-to-edit graduate or intern advert grounded in entry-level postings for the role: the title students search for, must-have and nice-to-have skills with their market shares, and an eligibility line that names adjacent degrees.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_soft_skills_v3`

Status: **tested live**. Prompt id: `campus-entry-skills`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
