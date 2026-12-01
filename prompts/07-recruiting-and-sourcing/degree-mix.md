[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Degree mix of the talent pool

> **The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager wants a master's or PhD, or you are sourcing for research-heavy, quant or ML roles where advanced degrees matter. Use "Schools that produce this talent" instead when you want alumni networks and pipeline partners rather than the degree levels, and "Which degrees feed a role" for graduate completions by major. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | machine learning engineer |
| `[Place]` | Toronto |
| `[Degree asked for]` | Optional: master's or above |
| `[Experience band]` | Optional: 0–5 years |
| `[Compare with]` | Optional: Montreal, or the title data scientist |
| `[Title variants]` | Optional: ml engineer |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as written on profiles, e.g. machine learning engineer]
- Place: [city, metro or country, e.g. Toronto]
- Title variants (optional): [up to 3, e.g. ml engineer]
- Degree asked for (optional): [e.g. master's or above; PhD]
- Experience band (optional): [total years, e.g. 0–5]
- Compare with (optional): [one other place OR one other title, e.g. Montreal]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Draup's people lists match job titles as written on profiles: search my Job title plus variants and say which titles were searched.
2. Highest degree for the whole pool: profile counts for doctorate, master's, bachelor's and below bachelor's (associate, diploma, certificate, high-school equivalent grouped). Work out each as a share of profiles with a known degree.
3. Base and coverage: the total number of matching profiles (one total, no gender split). Degree known = step 2's sum ÷ this total; under 70% (editable default)? Say the mix may not represent the pool.
4. If Experience band is given, repeat step 2 with that band applied. This shows what is realistic for the level you are hiring, not the whole market.
5. If Compare with is given, repeat step 2 for that place or title (whole pool, plus the band if given).
6. Schools: the top 10 degree-granting institutions for the whole pool after merging campus and department variants; drop high schools, bootcamps, course platforms and student clubs. These cover all degree levels; Draup can't filter schools by degree.
7. Requirement check, first match wins (editable defaults), using the band if given, else the whole pool; "share" = profiles at or above the degree asked for ÷ profiles with a known degree: Sharp cut = share under 15%; Narrows = 15–39%; Common = 40%+. No degree asked for? Skip the check and describe the mix.

OUTPUT
- Bottom line: 2 sentences: the typical highest degree for this pool, and what a [Degree asked for] requirement does to it.
- Recommended next step: one action (e.g. "Recruiter agrees with the hiring manager by Friday that a master's is preferred, not required") and the single share behind it.
- "Highest degree": Degree | Whole pool (profiles, share) | [Experience band] (profiles, share) | [Compare with] (share). Doctorate, master's, bachelor's, below bachelor's.
- "Requirement check": the degree asked for, the share at or above it, the label and the profile count it leaves.
- "Where they studied": top 5 schools with profile counts.
- Gaps: degrees are self-reported and may be missing; Draup has no field of study for the pool or school-by-degree split; check your own hires' degrees and whether the degree truly predicts performance.
- Detail: schools 6–10; the coverage figure; titles searched.

RULES
- Shares are of profiles with a known degree, within one list; never divide one list's count by another's, and never mix profile counts with Draup's talent-size estimate.
- Under 50 profiles with a known degree in any column = "directional"; under 5 profiles in a cell = anecdotal (editable defaults).
- A degree requirement is a design choice: present the share and the trade-off, never advise screening people out by school.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "Draup profiles, current"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- People data is aggregate only: counts by degree level or school. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits, including from schools. Merge spelling variants.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For people titled [Job title] in [Place], show the highest-degree mix (bachelor's, master's, doctorate) for the whole pool and the [Experience band], the top schools, and whether a [Degree asked for] requirement narrows the pool sharply.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the degree mix for the 6–10 and 10+ year bands so I can see how it shifts with seniority.
```

```text
Compare the degree mix for [Job title] across [City 1], [City 2] and [City 3].
```

```text
Draft a 100-word note to the hiring manager on whether to make the degree preferred rather than required, using these shares.
```

```text
Run "Build a Boolean search string" for this role without any degree terms and show its reach.
```

## Tips for better results

- Junior bands often show a very different mix from the whole pool; compare the band you are actually hiring.
- If a PhD share is small, ask the hiring manager which skills the PhD stands for and search for those instead.
- Degree data on profiles is self-reported; a missing degree is not the same as no degree.

## Related prompts

- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Which degrees feed a role](../../prompts/12-campus-and-early-careers/degrees-for-role.md): The degree majors that produce graduates for a role's job family in a country or metro, ranked by completions and sorted into core and adjacent majors, so you know which departments and degrees to target.
- [Schools early-career hires come from](../../prompts/12-campus-and-early-careers/feeder-schools.md): The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
