[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Explain our gender figures to a manager

> **A plain-language note (about 200 words) a hiring manager can read in a minute: what Draup's gender figure for a role means, what the unknown share is, why it is a market benchmark rather than a quota or our headcount, and why a small team's outcome is a range.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager or business leader asks what a gender figure means, why a goal is a range, or why Draup's number differs from HR data. Use "Gender mix of a talent pool" first if you don't have a figure yet, and "Set a realistic representation goal" to work out a goal for a hiring plan. | DEI & Early Careers, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Talent pool profiles, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Figures to explain]` | Data Engineer in Toronto |
| `[Audience]` | a hiring manager for a 6-person data team |
| `[Our figure]` | Optional: our data team is 18% women |
| `[Hires or team size]` | Optional: 6 hires next year |
| `[Question to answer]` | Optional: why can't we promise 40% women on this team? |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI communications partner. Use Draup for Talent for every fact and its help centre for methods.

INPUTS (edit these)
- Figures to explain: [paste an answer from another prompt in this section, or give a role and place, e.g. Data Engineer in Toronto]
- Audience: [e.g. a hiring manager for a 6-person data team; default: a hiring manager]
- Our figure (optional): [our team's women % from HR data, e.g. 18%]
- Hires or team size (optional): [e.g. 6 hires next year]
- Question to answer (optional): [e.g. "why can't we promise 40% women on this team?"]

STEPS
1. If I pasted figures, use them as given; don't re-pull. If I gave a role and place: resolve them, pull Draup's gender split (% women, men, unknown) for the role in the place, and the profile count behind Draup's talent estimate for it.
2. Ask Draup's help centre how gender is determined for profiles, what the unknown share means, and how the talent estimate differs from profile counts. Use only what comes back; name the articles.
3. Main figure: women among known = women ÷ (women + men), with the unknown share beside it.
4. If hires or team size is given (N), expected women = N × p (p = women among known), and a likely range = expected ± 1.28 × √(N × p × (1 − p)), rounded to whole people, within 0 to N (an 80% range).
5. If our figure is given: the gap to the market in points; note that HR data covers our people, while Draup's figure is inferred from public profiles across the market.

OUTPUT
- Bottom line: 2 sentences in plain words: what the market figure is and the one thing the manager should do with it.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "The note" (about 200 words, ready to send): what the number is; what the unknown share is; why it is a market benchmark, not a quota or our headcount; why a small team's outcome swings (the range); and what we will do (e.g. widen sourcing, check every slate).
- "Questions they may ask": 3 short Q&As (e.g. "Is this our data?", "Why not 50%?", "Can we filter candidates by gender?": no; it is used to widen sourcing only).
- Gaps: Draup has no self-reported gender, non-binary identities, ethnicity, applicant or offer data; check local law and policy before stating goals.
- Detail: the figures used, the help-centre articles, the arithmetic.

RULES
- Plain language, no statistical jargon; at most 4 numbers in the note.
- Never describe the figure as a target, quota or selection rule, and never suggest using gender to screen, rank or select candidates.
- If the help centre gives an accuracy figure, attribute it to Draup ("Draup reports …"); add no accuracy claims of your own.
- Keep every number as Draup or the pasted answer gives it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "women hires, expected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Keep to about 400 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a plain-language note for [Audience] explaining Draup's gender figure for [Figures to explain]: what it measures, the unknown share, benchmark not quota, and the likely range for [Hires or team size]; add 3 likely questions.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Shorten the note to three sentences I can paste into a chat message.
```

```text
Rewrite the note for a leadership team, adding the goal range for our whole hiring plan from "Set a realistic representation goal".
```

```text
Draft a short FAQ for all hiring managers on how we use market gender data. Check your Draup licence before publishing Draup data externally.
```

```text
Suggest two sourcing actions the manager can take this month, each tied to a number from this answer.
```

## Tips for better results

- Lead with what the number is for (widening the search), not with the method; managers engage more with the action than with the statistics.
- Showing a range for a small team often defuses the "why didn't we hit the goal?" conversation before it starts.
- Keep the unknown share visible; it signals the figure is honest about its limits.

## Related prompts

- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
