[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Skills employers ask for in postings

> **The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Writing a job ad or intake brief, testing a hiring manager's wish-list against the market, or planning training. Use "Software and tools named in postings" for products and platforms, "Most requested certifications for a role" for credentials, and "Rising and fading skills for a role" for skills gaining or losing ground. | Talent Acquisition Leader, Recruiter & Sourcer, L&D & Skills | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | DevOps Engineer |
| `[Market]` | United States of America |
| `[Hiring manager's list]` | Optional: Kubernetes, Terraform, Datadog, Go |
| `[Compare levels]` | Optional: yes (0–2 years vs 5+ years) |
| `[Context]` | Optional: rewriting our platform-engineering job ad |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. DevOps Engineer]
- Market: [one city, metro or country, e.g. United States of America]
- Hiring manager's list (optional): [up to 5 skills, e.g. Kubernetes, Terraform, Datadog, Go]
- Compare levels (optional): [yes or no; default yes: postings asking 0–2 years vs 5+ years]
- Context (optional): [e.g. "rewriting our platform-engineering job ad"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro or a full country name). Resolve each wish-list skill to Draup's exact skill name, looking up only those not already in the step-2 list (e.g. a monitoring tool may be filed as "Datadog Software"). Say which names you used.
2. Pull the top 25 skills in postings for [Role] in [Market] (last 12 months, job portals excluded) and the industry breakdown for the same filters. Sum every industry row, unassigned included, for total postings; show each skill as a share of it.
3. Pull the top 10 soft skills. Drop items that look like extraction artefacts (e.g. language-proficiency or improvisation labels) and say which you dropped.
4. If Compare levels is yes: repeat step 2 for postings requiring 0–2 years and 5 or more years (top 15 skills and the industry total per band); give each skill's share within its band.
5. For each wish-list skill not in the top 25, count postings for [Role] in [Market] that ask for it and divide by the step-2 total. First pass: up to 3 such skills (about 12 lookups in all); offer to check the rest.
6. Tier every skill by share of postings (editable defaults): must-have 50%+; common 25–49%; differentiator 10–24%; rare under 10%.

OUTPUT
- Bottom line: 2 sentences: what the market treats as non-negotiable for this role and what that means for my job ad or intake.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it, e.g. dropping a rare ask that shrinks the pool.
- "Skills by tier": Skill | Share of postings | Tier | 0–2 yrs share | 5+ yrs share. Top 10, sorted by share.
- "Hiring manager's list vs the market": Skill | Share of postings | Tier | Verdict (keep as must-have, move to nice-to-have, or rare: expect a smaller pool).
- "Soft skills": the top 5 after cleaning, on one line.
- Gaps: what Draup doesn't show (how strictly employers screen on each skill, pay premiums for skills) and what to check internally (which skills your successful hires actually had).
- Detail: the full top 25 with Draup's exact skill names, posting counts and tiers.

RULES
- A posting counts once for each skill it names, so shares don't add up to 100%.
- Show short plain names in tables (e.g. "Bash") and Draup's exact names in Detail; mark broad labels (e.g. "Scripting", "DevOps Principles") as generic.
- Compare levels only when a band has at least 200 postings (editable default); level shares cover only postings that state an experience requirement.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 25 skills in [Role] postings in [Market], last 12 months, as a share of postings and tiered must-have, common or differentiator; compare 0–2 vs 5+ year postings; check [Hiring manager's list] against the market.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the must-have and common tiers into a requirements section for a job ad, with nice-to-haves separated. Check your Draup licence before publishing Draup data externally.
```

```text
Which skills are much more common in senior postings than junior ones? Suggest what a junior hire would need to learn in the first six months.
```

```text
Now run "Software and tools named in postings" for the same role and market.
```

```text
Compare these skill shares with the same role in a second market.
```

```text
Which of these skills are gaining or losing ground? Run "Rising and fading skills for a role" for the same role and market.
```

## Tips for better results

- Bring the hiring manager's actual wish-list: the most useful line is often a "rare" skill that quietly shrinks your pool.
- Generic labels ("Scripting", "Problem Solving") are real asks but poor screening criteria; focus the job ad on the named skills.
- Level comparisons work best in big markets; in a thin market the junior band may be too small to read.

## Related prompts

- [Software and tools named in postings](../../prompts/06-hiring-demand/tools.md): The top 15 software products, platforms and AI assistants named in postings for one role in one market, merged across Draup's product and skill lists, grouped by type, with each one's share of postings.
- [Most requested certifications for a role](../../prompts/06-hiring-demand/certifications.md): The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [AI skills to add to each role](../../prompts/08-skills-and-roles/ai-skills-by-role.md): For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
