[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Easier roles to hire instead

> **Up to 8 adjacent roles ranked by how much easier they are to hire than your target role in the same place, with talent pool, score, shared skills and the bridge skills a hire would need to learn.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A role scores High or Very High and you can redesign it, or hire adjacent and train. Use "Will lowering the experience bar help?" when you'd rather keep the role and relax experience, and "Are my must-have skills too narrow?" when the skills list is the blocker. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 4–6 min | Hiring difficulty, Talent supply, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target role]` | Site Reliability Engineer |
| `[Place]` | Bengaluru |
| `[Roles to test]` | Optional: DevOps Engineer, Cloud Engineer |
| `[Context]` | Optional: we can fund 8 weeks of training per hire |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-design analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the hard role, e.g. Site Reliability Engineer]
- Place: [one city or country, e.g. Bengaluru]
- Roles to test (optional): [up to 3, e.g. DevOps Engineer, Cloud Engineer]
- Context (optional): [e.g. "we can fund 8 weeks of training per hire"]

STEPS
1. Resolve the target role, place and any roles to test to Draup's exact names.
2. Pull Draup's role record for the target: description and peer roles. Shortlist up to 8 peers (including mine) doing the same core work at a similar level. Drop manager, director and one-level-up architect roles, and specialists in unrelated products; say in one line what you dropped.
3. Pull Draup's hiring-difficulty score for the target and shortlist in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band.
4. Pull talent pools for the same roles in one lookup: size, 95% range, projected supply growth per year.
5. Take the 3 lowest-scoring alternatives below the target's score, with a pool at least half the target's (editable default). For them and the target, pull Draup's ordered skill list for the role (top 20). Count the target skills each shares; list the missing ones as bridge skills.
6. Verdict: Easier (0.5+ below the target, editable default), Similar (within 0.5) or Harder. Rank Easier roles by skill overlap, then pool. If no Easier role clears step 5's pool test, say there's no like-for-like swap; suggest location, pay or training.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the best alternative, how much easier it is, and what that means for the requisition.
- Recommended next step: one action (who, what, by when), and the score gap behind it.
- Table "Alternatives": Role | Score and band | Talent pool (95% range) | Skill overlap (of 20) | Verdict. Target first, then up to 8.
- "Bridge skills": for each top-3 alternative, the 3–6 target skills a hire would need.
- Gaps: overlap compares Draup's skill lists for whole roles, not candidates; pay isn't covered; confirm training time and budget internally.
- Detail: driver scores per role; peer roles dropped.

RULES
- A big pool with overlap under 10 of 20 (editable default) is a reskilling route, not a like-for-like swap; so is one whose bridge skills include a licence or the target's core technique.
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. A low-confidence role never ranks first.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Target role] is hard to hire in [Place]. Find up to 8 adjacent roles from Draup's peer roles, rank them by 0–10 difficulty score and talent pool, and show skill overlap and the bridge skills each would need.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Compare base pay for the target role and the top 3 alternatives in [Place].
```

```text
Draft a 6-week training outline for [alternative] to cover the bridge skills.
```

```text
Run the same check for [Target role] in [Second city].
```

```text
Rewrite the job ad so [alternative] candidates recognise themselves in it. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name one or two roles you already suspect would work; the prompt tests them alongside Draup's peers.
- The best swap usually combines a lower score with high skill overlap; a huge pool with little overlap is a training programme, not a quick fix.
- Share the bridge-skills list with the hiring manager early: it turns a debate about titles into a training plan.
- For in-demand tech roles the target and its peers often score within half a point of each other; when that happens, lead with skill overlap and pool size rather than the score.

## Related prompts

- [Will lowering the experience bar help?](../../prompts/02-hiring-difficulty/experience-bar.md): How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Adjacent titles to widen the search](../../prompts/07-recruiting-and-sourcing/adjacent-titles.md): The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- [Adjacent roles with more women](../../prompts/11-diverse-talent/adjacent-roles.md): Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
