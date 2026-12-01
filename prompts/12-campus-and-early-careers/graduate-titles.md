[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Graduate job titles by country

> **The titles early-career people actually hold and the titles entry-level postings use for one graduate role in up to 3 places, merged into a paste-ready title set per place for sourcing, adverts and every gender, school or employer check.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you run campus, diversity or sourcing prompts for graduates in several countries, or when a gender or school figure looks off because juniors are titled differently there (associate, trainee, graduate, level-coded). Use "Job titles employers use for a role" (Hiring demand) instead for posting titles at every level, and "Find Draup's role for our job title" to map one internal title to a Draup role. | DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Talent pool profiles, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Graduate role]` | Software Development Engineer |
| `[Core title word]` | software |
| `[Places]` | Hyderabad, London, Austin |
| `[Out of scope]` | Optional: test, QA, embedded |
| `[Context]` | Optional: Northwind Health runs graduate programmes in all three cities |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [e.g. Software Development Engineer]
- Core title word: [the word every relevant title contains, e.g. software; for analysts, analyst]
- Places: [up to 3 cities or countries, e.g. Hyderabad, London, Austin]
- Out of scope (optional): [title words to leave out, e.g. test, QA, embedded]
- Context (optional): [skip if you ran the start-here prompt]

STEPS
1. Resolve the role and every place to Draup's exact names and say which were used. First pass: 3 places (editable default); list any left out.
2. Each place, one pull: titles held by Draup profiles with 0–2 years' experience (editable default) that contain the core word. The list is long: merge spelling and level-number variants ("engineer 1", "engineer i", "engineer-1" become "engineer I"; typos fold in), drop out-of-scope, senior, lead, manager, freelance, student and student-club titles, and keep the top 15 with profile counts.
3. Each place, one pull: posting titles for the role asking for 0–2 years, last 12 months, job portals left out; top 12 with counts.
4. Group each place's titles: "Core graduate" (plain, junior, graduate, associate, trainee); "Level-coded" (I, 1, L1, SDE-1); "Intern"; "Specialist entry" (e.g. full stack, Java).
5. Build the paste-ready title set per place: every merged title with at least 2% (editable default) of that place's merged early-career profiles, plus any top-10 posting title not already in it; mark posting titles without the core word (e.g. "design engineer") "broad". Intern and co-op titles go in a separate line.
6. Title check, first place only: women's share of known gender (inferred) for the plain role title versus the set without "broad" titles, 0–2 years. Flag a difference of 3+ points (editable default).

OUTPUT
- Bottom line: 2 sentences: how differently juniors are titled across my places and how the title set changes the pool's size or gender mix.
- Recommended next step: one action (who updates which searches with which title set, by when) and the number behind it.
- "Entry titles by place": Place | Core graduate titles | Level-coded titles | Profiles covered by the set (0–2 years) | Top posting title (postings, 12 months). One row per place.
- "Paste-ready title sets": one line per place, comma-separated, then one line of intern titles per place.
- Title check: one line with both shares, the profile counts behind them and what the difference means.
- Gaps: profile titles show what juniors call themselves, not internal grades; grade titles and juniors titled without the core word need a manual check.
- Detail: merged lists, variants merged, titles dropped.

RULES
- Profiles and postings are different counts: never add them together or divide one by the other.
- Treat an employer's own grade title as specialist unless it is top 5 in the place.
- A place where the merged list holds under 300 early-career profiles (editable default) is thin: show the titles but call the set provisional. Under 30 entry postings (12 months), call the posting side too thin.
- Never output individuals' names or profiles; titles and counts only, leaving out any title held by fewer than 3 profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, 0–2 years, current"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: counts by title, location or experience. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Graduate role] in [Places], list the titles early-career profiles (0–2 years) hold and entry-level postings use containing [Core title word], merged into a paste-ready title set per place, and check how the set changes women's share.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run "Women's share by career stage" for the first place using the paste-ready title set instead of the plain title.
```

```text
Use the title sets to run "Build a target-school list across cities" with the feeder check on the full set.
```

```text
Draft a graduate advert title and three alternative titles per country from the core graduate titles. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat for our analyst graduate role with the core word analyst and the same places.
```

## Tips for better results

- Entry titles often differ by country: associate and trainee forms are common in India, graduate and junior forms in the UK, and level-coded titles at large US employers.
- Save the title sets in your start-here context so every later prompt uses the same pool.
- Intern titles are usually best kept separate; mixing them in can make a pool look younger and more balanced than your hiring band.

## Related prompts

- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.
- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
