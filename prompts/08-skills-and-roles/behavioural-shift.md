[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Behavioural skills for a role move

> **The behaviours a destination role asks for that the current role doesn't, from shares of real job postings, with the one to build first and a learning format for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are designing the non-technical modules of a reskilling pathway or a manager's coaching plan for people changing roles (e.g. network operations into site reliability). Use "Reskilling path between two roles" for the technical skill bridge between the same two roles, and "Skills employers ask for in postings" for one role's skills without a comparison. | L&D & Skills, HR Business Partner | In-house HR & TA | 2–4 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[From role]` | Network Operations Engineer |
| `[To role]` | Site Reliability Engineer (SRE) |
| `[Location]` | United Kingdom |
| `[Our industry]` | Optional: Telecommunications |
| `[Context]` | Optional: "40 NOC engineers start the cloud pathway in March" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my behavioural-skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- From role: [the role people hold today, e.g. Network Operations Engineer]
- To role: [the role they are moving into, e.g. Site Reliability Engineer (SRE)]
- Location: [country or city, e.g. United Kingdom; default: global]
- Our industry (optional): [e.g. Telecommunications, to check the To role inside our industry]
- Context (optional): [e.g. "40 NOC engineers start the cloud pathway in March"]

STEPS
1. Resolve both roles, the location and the industry to Draup's exact names; say which were used.
2. Window: the last 12 full months; print it.
3. For each role, pull the top 25 behavioural (soft) skills named in job postings in the location (job boards left out) and the role's total postings (the total across all industries). Share = postings naming the skill ÷ the role's total postings. If either role has under 100 postings, rerun that role at country level (or global) and label it.
4. Clean both lists before comparing: drop language wording (e.g. "Conversational Proficiency"), "Improvisation", items that are really technical in these roles (e.g. "Networking" in network roles) and anything that is not a behaviour; merge true synonyms only. List every drop and merge under Detail.
5. Classify each To-role skill, first match wins (editable defaults):
   a. Thin: under 5% of To-role postings or under 30 postings: context only, never a call.
   b. New for the move: not in the From role's cleaned top 25 and in 10%+ of To-role postings.
   c. Step up: To share at least 10 points above the From share (outside the From top 25: From = "under X%", X = that list's lowest share; gap from X).
   d. Carry over: the rest.
6. Less emphasised: From-role skills in 15%+ of its postings that are absent from the To list or at least 10 points lower.
7. Industry check (only if I gave one): repeat step 3 for the To role inside that industry (main industry only; total from step 3). Under 100 postings: skip and say so; otherwise flag New or Step-up skills whose share differs by 10+ points.
8. For the top 3 New or Step-up skills, suggest one learning format each (e.g. on-call simulations, pairing, peer review, coaching circles), labelled as your judgement.

OUTPUT
- Bottom line: 2 sentences: how big the behavioural shift is and the one behaviour to build first.
- Recommended next step: one action (who does what, by when) and the share gap behind it.
- "Behavioural shift": Skill | From share | To share | Gap (points) | Call. Up to 10 rows, New and Step up first, by To share.
- "Less emphasised in the new role": up to 3 lines with both shares.
- "Learning formats": one line per top-3 skill (your judgement).
- Gaps: postings name behaviours loosely and say nothing about proficiency; Draup has no assessment or 360 data; check with To-role hiring managers.
- Detail: both cleaned lists with shares, drops, merges and totals.

RULES
- Compare shares, never raw counts, and call gaps under 10 points "no meaningful difference".
- Take behavioural skills from job postings (counted), never from a role description's behaviour list.
- These are what employers ask for, not traits of the people in either role: never describe a group's personality.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare the behavioural skills in job postings for [From role] and [To role] in [Location] over the last 12 months: shares of postings, behaviours new or stepping up in the new role, and a learning format for the top three.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same comparison for the stepping-stone role from "Reskilling path between two roles" (or name one: [Stepping-stone role]).
```

```text
Turn the top three behaviours into a one-page coaching guide for managers of people in the pathway.
```

```text
Repeat the comparison at global level and tell me which gaps hold in both views.
```

```text
Write three behavioural interview questions for the To role that test the New-for-the-move skills.
```

## Tips for better results

- Run "Reskilling path between two roles" first, then this one, so the pathway covers both the technical and the behavioural side.
- Small gaps are noise: posting wording varies by employer, so act on the New and Step-up rows, not on every difference.
- Behaviours often grow best on the job: pair the top one with a live-work format such as shadowing an on-call rotation.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Define a role from market data](../../prompts/08-skills-and-roles/role-profile.md): A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Phone-screen kit for one req](../../prompts/07-recruiting-and-sourcing/screen-kit.md): A one-page phone-screen kit for one role and city: the skills most job postings demand (knock-outs) and the ones that only set people apart, interchangeable skill groups, the experience employers ask for, titles that count as a match, eight screening questions, and a check of your pay range against Draup's band.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
