[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Will lowering the experience bar help?

> **How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager insists on a high minimum years of experience and the role is slow to fill. Use "Are my must-have skills too narrow?" when skills rather than years narrow the pool, and "Easier roles to hire instead" when a different role could do the job. Use "Hire junior and train, or experienced?" to set a whole team's experience mix, and "Rescue a req that won't fill" to size experience alongside skills, pay, place and role. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Hiring demand, Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Engineer |
| `[Place]` | Washington DC |
| `[Current minimum experience]` | 8 |
| `[Proposed minimum experience]` | 5 |
| `[Context]` | Optional: the manager wants someone who can lead incident response on day one |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Cyber Security Engineer]
- Place: [one city or country, e.g. Washington DC]
- Current minimum experience: [years, e.g. 8]
- Proposed minimum experience: [years, e.g. 5]
- Context (optional): [e.g. "must lead incident response on day one"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score for the role in the place. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top 2 drivers; it covers all experience levels.
3. Pull Draup's experience bands for this pool (the years where a third and two thirds of profiles are reached); say whether each bar sits in the junior, mid or senior third.
4. Pull the talent pool for [Current]–20 years and [Proposed]–20 years (one lookup each): size and 95% range; compute the change.
5. Pull the minimum years asked in postings for the role in the place (last 12 months): median, share asking less than [Current], share asking [Proposed] or less. Ignore values above 20.
6. Pull Draup's modelled median base pay for [Proposed] to [Current] years and for [Current]–20 years.
7. Verdict (editable defaults): Lower the bar if the pool grows 25%+ AND half or more of postings ask less than [Current]; Consider if one holds; Keep if neither.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how much the pool grows at the lower bar, and whether the market already hires there.
- Recommended next step: one action (who, what, by when), and the pool change behind it.
- Table "Pool by experience bar": Minimum experience | Talent pool (95% range) | Change vs current bar | Modelled median base pay (band shown: [Proposed]–[Current] or [Current]–20).
- "What local postings ask": median minimum years; share below the current bar; share at or below the proposed bar.
- Verdict: Lower the bar, Consider or Keep, with one reason.
- Gaps: no performance, ramp-up or time-to-fill data by experience in Draup; the score won't move with the bar; ask the manager which tasks truly need the extra years.
- Detail: Draup's band cut-offs; the score's drivers.

RULES
- Write bands as "[N]–20 years"; never subtract a band from the all-experience pool.
- A banded pool shown only as a masked small number is "fewer than 50": skip its percentage change.
- Under 100 postings in 12 months (editable default): call the posting shares directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Pay is annual base pay in local currency: show the currency and the USD equivalent using Draup's own exchange rate. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], how much bigger is the talent pool at [Proposed minimum experience]+ years than at [Current minimum experience]+? What minimum do local postings ask for, and what's the modelled pay difference? Verdict: lower, consider or keep.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which skills should a [Proposed minimum]-year candidate already have so the manager is comfortable?
```

```text
Run the same check for a [Third option] years bar.
```

```text
Draft a two-paragraph note to the hiring manager making the case.
```

```text
Which employers post the most for this role here, and what experience do they ask for?
```

## Tips for better results

- Pair the pool change with what competitors ask: if most local postings already ask for less, a high bar mainly sends candidates elsewhere.
- Years are a proxy; agreeing two or three must-have tasks with the manager often unlocks more than any number.
- Experience-band pay is a modelled median, useful for budgeting the change but not a full range.

## Related prompts

- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Easier roles to hire instead](../../prompts/02-hiring-difficulty/easier-roles.md): Up to 8 adjacent roles ranked by how much easier they are to hire than your target role in the same place, with talent pool, score, shared skills and the bridge skills a hire would need to learn.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
