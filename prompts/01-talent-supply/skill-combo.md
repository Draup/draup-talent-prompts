[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Size a niche skill combination

> **How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager's must-have list looks too long, or you need to know whether a niche profile exists before you open the role. Use "How big is the talent pool?" instead when you need the role's overall pool without skill filters, and "Where a skill clusters in a country" to find which cities hold one scarce skill. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Machine Learning Engineer |
| `[Place]` | London |
| `[Must-have skills]` | PyTorch, Kubernetes, LangChain |
| `[Second place]` | Optional: Manchester |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Machine Learning Engineer]
- Place: [city, metro area or country, e.g. London]
- Must-have skills: [2–5 skills, e.g. PyTorch, Kubernetes, LangChain]
- Second place (optional): [e.g. Manchester]

STEPS
1. Resolve the role, place(s) and every skill to Draup's exact names and list them (e.g. LangChain → LangChain Framework). Pull Draup's skill list for the role first and match each skill to it; look up only the skills not on that list. A skill name Draup doesn't recognise distorts the count (in an all-skills search it can shrink the pool to almost nothing), so confirm every one before sizing. More than 5 skills: ask me which 5 are true must-haves.
2. Pull the base estimate for the role in the place with no skills: estimate, 95% range, projected supply growth.
3. For each skill on its own, pull the estimate with that one skill required (one lookup per skill).
4. Order the skills from most to least common. Pull the estimate requiring all skills so far, adding one skill at a time in that order: this is the waterfall.
5. Pull the estimate requiring any one of the skills.
6. If I named a Second place, pull its base and all-skills estimates only. Aim for 12 lookups or fewer; with 4 or more skills, offer the second place as a follow-up.

OUTPUT
- Bottom line: 2 sentences: how many people have the full combination, which skill is the bottleneck, and what relaxing it would add.
- Recommended next step: one concrete action for the hiring manager or recruiter (e.g. move one skill to nice-to-have before the intake meeting) and the single number that justifies it.
- "How the pool shrinks": Step | Skills required | Talent (95% range) | % of base. Rows: base, then each added skill (all required), then "any of the skills".
- "Skill by skill": Skill | Talent with this skill alone | % of base | Common or scarce.
- Gaps: what Draup doesn't have here (skill depth or recency, people who use a skill but don't list it, growth for skill-filtered pools) and what to check internally (which skills your top performers actually use).
- Detail: second-place figures and the exact Draup skill names used.

RULES
- Call a skill scarce if under 20% of the base pool holds it, otherwise common (editable default). The bottleneck is the skill with the smallest stand-alone pool. If dropping it at least doubles the all-skills pool, recommend making it nice-to-have or train-after-hire (editable default).
- Call the combination niche if the all-skills pool is under 5% of the base or under 200 people (editable defaults). If Draup shows the profile count as masked or under 30, say the pool is too small to size reliably.
- Skill-filtered estimates have no growth figure; never apply the base growth to them.
- Skills filter Draup profiles and postings, not proven proficiency: call the result "people listing these skills".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% of base pool"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [Place], how many [Role] have all of [Must-have skills]? Show Draup's pool shrinking skill by skill, each skill on its own, any-of versus all-of, the bottleneck skill, and what dropping it would add.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which of these skills should we test for at interview, and which can we train in the first 90 days?
```

```text
Run the same combination in [City 2] and [City 3] and rank them.
```

```text
Show the pool if we swap [Skill] for [Adjacent skill].
```

```text
Write a must-have versus nice-to-have list for the hiring manager based on this.
```

## Tips for better results

- List the skill you are least willing to drop first; the waterfall then shows the cost of every extra must-have.
- If the full combination leaves only a few hundred people, moving one skill to nice-to-have often multiplies the pool.
- Reuse the exact skill names from the answer when you rerun it; a misspelt skill can make a combination look far rarer than it really is.

## Related prompts

- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.
- [How hard is this skill to hire?](../../prompts/02-hiring-difficulty/skill-hard.md): For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.
- [Build or buy each skill](../../prompts/08-skills-and-roles/build-or-buy.md): A build, buy or borrow call for each of up to 4 skills in one role and place, based on how much of the role's talent pool already lists the skill, how often job postings ask for it and whether that demand is rising.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
