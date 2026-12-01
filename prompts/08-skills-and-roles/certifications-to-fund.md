[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which certifications to fund

> **A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting an annual learning or certification budget, designing a certification incentive, or deciding whether to sponsor a certification or hire for it. Use "Most requested certifications for a role" when you only need the demand ranking, "Rising and fading skills for a role" for skills rather than credentials, "Reskilling path between two roles" when people are changing roles, and "Learning priorities for a job family" for a whole learning plan. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Talent pool profiles, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Team roles]` | Project Manager, Scrum Master |
| `[Location]` | United Arab Emirates |
| `[Budget or headcount]` | Optional: 40 people, about USD 60,000 |
| `[Context]` | Optional: "we're moving our project office to agile delivery" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my learning-investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Team roles: [up to 2 roles per pass (the lists are long), e.g. Project Manager, Scrum Master]
- Location: [country or city, e.g. United Arab Emirates]
- Budget or headcount (optional): [e.g. 40 people, about USD 60,000]
- Context (optional): [e.g. "we're moving our project office to agile delivery"]

STEPS
1. Resolve each role and the location to Draup's exact names; say which were used.
2. For each role (one at a time), pull the certifications named in job postings (last 12 months). Merge spelling variants into one certification (e.g. "PMP", "PMP certification" and the long form), drop junk and non-certifications (generic words, methods, degrees, tools, company programmes, other professions' designations, and credentials tied to another country's rules, such as US defence baseline certifications in a non-US market; list these as dropped), treat several certifications with near-identical counts as one employer's postings (flag, don't rank), show vague vendor mentions and bare tool names (e.g. "AWS certification", "Terraform") as one unranked row, and rank the top 10 by merged mentions (one posting can name several variants).
3. For each role, pull the certifications in the profiles of people currently holding the title in the location. Merge variants the same way, keep only exam-based credentials from vendors and professional bodies (drop course or specialisation certificates, bootcamps, badges, memberships and degrees), and rank the top 15.
4. For each certification in a role's postings top 10, find its profile rank (or "not in top 15"). Merge both lists the same way; mentions within 10% share a rank.
5. Classify each role's postings top 10, first match wins (editable defaults): Too rare to judge = under 20 merged mentions; Hire for = profile rank no more than 2 places below its postings rank (widely held); Fund first = not in the profile top 15, or ranked at least 8 places lower there (in demand, rarely held: worth building); Fund selectively = the rest. Give the verdict per role and say where roles differ.
6. If I gave a budget, show the amount per person and ask for certification prices (Draup has none).

OUTPUT
- Bottom line: 2 sentences: the 2–3 certifications to fund first and why.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Certification shortlist": Certification | Role(s) | Postings rank (merged mentions, last 12 months) | Profile rank | Verdict. Up to 10 rows, Fund first at the top.
- "Market standard": certifications high in both lists, one line per role.
- Gaps: profile certifications are self-declared and undated; Draup has no pass rates or course prices; check your own completion data.
- Detail: each role's merged postings top 10 and profile top 15, with what was merged or dropped.

RULES
- Never divide a posting count by a profile count: compare ranks only.
- Call profile lists "current profiles" (no time window).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Certification lists are raw text: merge spelling variants and drop junk before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Team roles] in [Location], rank certifications by demand in job postings (last 12 months) against how common they are in current professionals' profiles; flag in-demand, rarely held ones as the best to fund.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Fund-first certifications, which companies in [Location] ask for them most? In-house employers first.
```

```text
Run the same check for [Second location] and show where the shortlist differs.
```

```text
Draft a one-paragraph business case for the certification budget using these ranks. Check your Draup licence before publishing Draup data externally.
```

```text
Which skills usually appear alongside the top Fund-first certification in postings?
```

## Tips for better results

- Fund first is where a certification is hard to buy in the market; Hire for is usually cheaper to recruit than to build.
- Run one location at a time: certification norms often differ by country (chartered and regional bodies especially).
- Check the merged list before you act: a near-duplicate left unmerged can push the real leader down the ranking.

## Related prompts

- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Most requested certifications for a role](../../prompts/06-hiring-demand/certifications.md): The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- [Credential stack for a role](../../prompts/07-recruiting-and-sourcing/credential-stack.md): The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
