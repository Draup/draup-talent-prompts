[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Score a niche role Draup doesn't name

> **For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A requisition carries an internal or niche title (e.g. "fraud data scientist") that isn't a Draup role, and you need a difficulty read before sourcing. Use "Are my must-have skills too narrow?" when the role is a standard Draup role and you want to test the manager's own skill list, "Rank open roles by hiring difficulty" for many requisitions at once, and "How hard is this skill to hire?" when the hire is defined by one skill rather than a title. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 4–6 min | Hiring difficulty, Talent supply, Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Niche title]` | Fraud Data Scientist |
| `[Place]` | London |
| `[Niche keyword]` | Optional: fraud |
| `[Context]` | Optional: the team builds real-time card-fraud models |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Niche title: [the title on the requisition, e.g. Fraud Data Scientist]
- Place: [one city or country, e.g. London]
- Niche keyword (optional): [e.g. fraud; if blank, use the title's distinctive word and say which]
- Context (optional): [e.g. "the team builds real-time card-fraud models"]

STEPS
1. Search Draup for the title as written. If it is a Draup role, use it and suggest "Why is this role hard to hire?" instead. Otherwise pick the closest parent role and up to 2 other candidates; say how close each is.
2. Pull the parent role's postings in the place (last 12 months; total across all industries, unclassified included), then the same with the niche keyword. Give the niche's share.
3. Pull the top 15 skills in niche postings and the top 30 in parent postings. Distinguishing skills (1–3; editable defaults): in 15%+ of niche postings, outside the parent's top 30, at least twice the 30th skill's share; never general tools or languages.
4. Pull Draup's hiring-difficulty score for the parent and candidates in one lookup (0–10), with band and top 2 drivers.
5. Pull the parent's talent pool (size, 95% range, growth/yr, projected), then the parent with any distinguishing skill (one lookup) as the niche pool, and its share.
6. Pressure = postings per 100 people in the pool (indicative), niche vs parent. Verdict (editable defaults): "Harder than the parent's score suggests" at 1.5 times the parent's pressure or a niche pool under 200; "Easier than it sounds" under half; else "In line with the parent".

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how hard the niche is against its parent role, and what that means for the search.
- Recommended next step: one action (who, what, by when), and the figure behind it.
- Table "How we mapped it": My title | Draup role used | Match (exact, close, approximate) | Distinguishing skills.
- Table "Niche vs parent": Measure | Parent role | Niche | Niche as % of parent. Rows: score and band (niche: "no score of its own"); talent pool (95% range); postings, last 12 months; postings per 100 people.
- "Other candidate roles": one line each: score, band, better match or not.
- Gaps: the niche pool rests on profile skills; check your own pipeline.
- Detail: both top-15 skill lists with counts; all driver scores.

RULES
- Never give the niche its own score or adjust the parent's.
- A keyword also catches passing mentions: if no skill clears the bar, call the keyword too loose and retry once with a narrower one; if still none, give no verdict.
- Under 30 niche postings (editable default): skip pressure; judge on the niche pool alone (under 200 = harder), directional.
- A pool shown only as a masked small number is "fewer than 50": no percentage from it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the roles and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which were applied.
- Job postings cover about the last 12 months unless I give dates.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Niche title] isn't a Draup role. Map it to the closest role in [Place], find the posting skills that set it apart, size the niche pool and postings against the parent, and say if it's harder.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies post most for this niche here, and which of them are in-house employers?
```

```text
Build a Boolean search string from the parent role's titles plus the distinguishing skills.
```

```text
Run the same check for [Second city] to see whether the niche is easier to find there.
```

```text
Rewrite the job ad so parent-role candidates with the distinguishing skills recognise themselves. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give the niche keyword yourself when the title has several unusual words; the clearest single word usually gives the cleanest postings.
- If a specialist Draup role exists alongside the parent (for example an analyst version of the niche), compare both: one is often the easier route.
- For clinical specialties (for example an intensive-care or operating-room nurse), run the specialty as the niche title with Registered Nurse as the parent role.
- If the niche's own domain skills (for example a credit-risk or fraud skill) return a pool of fewer than 50, the niche is often scarce whatever the postings say: plan to hire the parent role and teach the domain.

## Related prompts

- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Stand-in roles for titles Draup doesn't name](../../prompts/00-start-here/stand-ins.md): For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower cut from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
