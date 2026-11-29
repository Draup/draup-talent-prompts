[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Hire junior and train, or experienced?

> **An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When you set the seniority mix of a hiring plan or a new team, or decide whether to fund an academy or graduate programme. Use "Build, buy or borrow a capability" instead when reskilling people from other roles is part of the answer. | Workforce Planner & People Analytics, Talent Acquisition Leader, L&D & Skills | In-house HR & TA | 2–4 min | Talent supply, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | UI/UX Designer |
| `[Location]` | Toronto |
| `[Planned hires]` | 15 |
| `[Experience bands (optional)]` | Junior 0–2, Mid 3–7, Senior 8+ years |
| `[Context (optional)]` | we can mentor up to 4 juniors per senior |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. UI/UX Designer]
- Location: [one city or country, e.g. Toronto]
- Planned hires: [e.g. 15]
- Experience bands (optional): [e.g. Junior 0–2, Mid 3–7, Senior 8+ years; default: Junior 0–3, Mid 4–8, Senior 9+]
- Context (optional): [e.g. "we can mentor up to 4 juniors per senior"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used.
2. Use my experience bands, else the default (editable); show Draup's own band cut-offs for the role and location for reference. Pull the experience mix of profiles: share by years, median experience and median tenure at current employer.
3. Pull talent size for all experience levels (95% range, projected growth per year), then for each band (filtered sizes have no growth figure).
4. Pull base pay: the all-experience median with 10th–90th percentile and confidence, and the modelled median for each band.
5. Pull the minimum experience that job postings for the role in the location ask for, over about the last 12 months: the distribution and median. Calculate the share of postings in each band.
6. Compare per band: a bigger share of the pool than of postings means under-hired (easier to win); the reverse means crowded.
7. Recommend a mix for the planned hires with its annual base cost (hires × band median), next to the cost of an all-mid or all-senior team.

OUTPUT
- Bottom line: 2 sentences: the recommended mix and the cost or speed advantage it brings.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Experience bands": Band (years) | Talent size | Share of postings | Modelled median base (local, USD) | Crowded or under-hired.
- "Recommended mix": Band | Hires | Annual base cost | Why.
- Gaps: your training capacity, ramp-up time, mentoring load and graduate pipeline; offer to check campus supply for the role.
- Detail: experience mix of profiles by year; all-experience pay with 10th–90th percentile and confidence.

RULES
- Keep at least one mid or senior hire for every 4 juniors so someone can mentor them (editable default).
- Junior medians can be pinned to the bottom of the overall pay range; treat them as indicative, not as an offer floor.
- Ignore postings asking for more than 20 years' experience; they are often parsing errors.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Experience filters shrink the pool and remove the growth figure: say which were applied.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates; call them postings, not hires.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Junior or experienced for [Planned hires] [Role] in [Location]? Show the pool by experience band, modelled base pay per band, what postings ask for, and a recommended mix with its annual base cost.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which universities near [Location] produce the most graduates in fields that feed this role?
```

```text
Build a 6-month ramp-up plan for the junior hires: the skills postings ask for most, in learning order.
```

```text
Show the same experience bands for [Second location] and compare the junior pool and pay.
```

```text
What happens to the cost if we shift two senior hires to mid and add one more junior?
```

## Tips for better results

- Postings often cluster in the mid band, so junior hiring can mean less competition, if you can carry the training load.
- Set your own bands if your levelling framework differs from the default; Draup's own cut-offs are shown for reference.
- Median tenure hints at retention: a short tenure in the market means you should budget for replacing juniors once they're trained.

## Related prompts

- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.
- [Will lowering the experience bar help?](../../prompts/02-hiring-difficulty/experience-bar.md): How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.
- [Junior pay benchmark](../../prompts/12-campus-and-early-careers/junior-pay.md): Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_yoe_filter_options_v3`, `get_talent_size_breakup_seniority_roles_v3`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_min_experience`

Status: **tested live**. Prompt id: `planning-junior-or-experienced`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
