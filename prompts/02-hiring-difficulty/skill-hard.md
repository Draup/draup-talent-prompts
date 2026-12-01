[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How hard is this skill to hire?

> **For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hire is defined by a skill rather than a title (LLM fine-tuning, model evaluation, a new platform) and a role's difficulty score can't answer it, because Draup scores roles, not skills. Use "Size a niche skill combination" to test several must-have skills together, "Where a skill clusters in a country" to find the cities that hold it, and "Score a niche role Draup doesn't name" when the hire has a niche title. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Talent supply, Hiring demand, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Skill]` | Large Language Models |
| `[Place]` | Bengaluru |
| `[Holder roles]` | Optional: Machine Learning Engineer, Data Scientist |
| `[Context]` | Optional: first hire with this skill |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill: [one skill, e.g. Large Language Models]
- Place: [one city or country, e.g. Bengaluru]
- Holder roles (optional): [up to 4, e.g. Machine Learning Engineer, Data Scientist]
- Context (optional): [e.g. "first hire with this skill"]

STEPS
1. Resolve the skill and place; say which names were used. If Draup has a narrower and a broader name (e.g. a fine-tuning variant), use the one I meant and note the other.
2. Pull the top 15 titles in postings asking for the skill here. Map the biggest groups to up to 4 Draup roles (flag approximate matches), plus any I named: the holder roles.
3. Pull the holder roles' pools with the skill filter (people listing it), then without (whole pools), one lookup each; compute the skill's share of each.
4. Pull postings asking for the skill here, all roles, last 12 months and the 12 before; compute growth.
5. Pull the holder roles' hiring-difficulty scores in one lookup (band, top driver). Draup has no score for a skill, and skill filters don't change a role's score: say so.
6. Verdict, first match wins (editable defaults):
   - "Very scarce": every holder pool with the skill is masked or under 50.
   - "Scarce and heating up": the Scarce test below, with postings up 25%+.
   - "Scarce": holders under 500 in total, or under 5% of the combined role pools.
   - "Contested": postings up 25%+ and the main holder role scores High or Very High.
   - Otherwise "Findable".
   No prior-window postings: growth "new, unknown", never rising. Under 30 postings in the last 12 months: demand "thin, directional".
7. Best route: the holder role with the most people listing the skill, unless another scores 1.0+ lower with at least half as many. If Very scarce or Scarce, hire the role and build the skill, starting from the role with the highest share.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how hard the skill is to hire here; the best route.
- Recommended next step: who, what, by when, with the number behind it.
- Table "Who holds the skill": Holder role | People listing the skill (95% range) | Share of role pool | Role score and band.
- Table "Demand for the skill": Window | Postings (all roles) | Growth | Top 3 titles.
- "Route": 2–3 bullets: hire, build or both, and from which role.
- Gaps: no difficulty score for a skill in Draup; check your own interview pass rates on the skill.
- Detail: mapped titles; whole pools with growth/yr (projected).

RULES
- Never divide postings by holders: profiles and postings tag skills differently.
- Masked pools are "fewer than 50": no share; count 0 in totals, flagged.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check the skill, every role and the place came back in each answer: a missing row means no match or no data, not zero; say which, retry once with the nearest spelling or role, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How hard is [Skill] to hire in [Place]? Find the roles that hold it, how many people list it and their share of each role's pool, postings growth for the skill, and give a verdict with the best route.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for the narrower skill [Variant] and compare the two.
```

```text
Which employers post most for this skill here, and which are in-house rather than IT services?
```

```text
Compare this skill across [Two other cities] to see where it is easier to find.
```

```text
Build a short reskilling outline from [Holder role with highest share] to this skill.
```

## Tips for better results

- New skills are often listed in job postings under many titles; check the mapped titles before trusting the holder roles.
- A broad skill name and its narrow variant can give very different answers: run the narrow one if that is what the job needs.
- When a skill is scarce, hiring the closest role and building the skill is often faster than waiting for the exact profile.

## Related prompts

- [Score a niche role Draup doesn't name](../../prompts/02-hiring-difficulty/niche-title.md): For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.
- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
