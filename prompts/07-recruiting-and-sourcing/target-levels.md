[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How a target company levels a role

> **A level map for up to two target companies in your city: which titles they use for the work, how many years of experience sit behind each title against the market, and which titles to search for the level you are hiring.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager wants "a Senior from company X", you are unsure whether a rival's Lead equals your Staff, or a target shows few people under your role's usual title. Use "Recruit from one target company" instead for a Go, Maybe or Skip call on working a company, and "Turn our job levels into experience bands" to set your own ladder against the market first. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target companies]` | alpinebank.com, contosopay.com |
| `[Work family]` | software engineer, backend engineer |
| `[City]` | London |
| `[Our level]` | Optional: Senior Engineer, 8–12 years expected |
| `[Our ladder]` | Optional: Engineer 2–5, Senior 5–9, Staff 9+ |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing and levelling analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target companies: [up to 2 websites, e.g. alpinebank.com, contosopay.com]
- Work family: [main title words as written on profiles, e.g. software engineer]
- City: [metro area, e.g. London]
- Our level (optional): [e.g. "Senior Engineer, 8–12 years"]
- Our ladder (optional): [levels with years, e.g. Engineer 2–5, Senior 5–9, Staff 9+ — skip if you ran the start-here prompt]

STEPS
1. Resolve City and each company by website. Different organisation, subsidiary or loose name match? Retry once by name, show both and ask me. First pass: 2 companies (about 12 lookups).
2. Titles: each company's current profile titles in [City] containing my Work family words. Use the top 30; merge spelling variants; drop interns, contractors, one-offs and different jobs (e.g. test or quality engineers).
3. Ladder: sort titles into steps, lowest first: entry (junior, associate, graduate, I), core (no prefix, II, III), senior, staff, lead, principal. Managers are a separate track, left out. Give profiles per step and name steps the company doesn't use (e.g. "no Staff: Lead follows Senior").
4. Experience: for 2 steps per company (default: my level's step and the one above; a third on request), total years of experience at the company in [City]: median and count. Titles match on words, so exclude the higher steps' words and "manager" (count Senior without Staff, Lead, Principal, Manager); say which.
5. Market: the same steps for all employers in [City], same exclusions.
6. Read each company step against the market step of the same name, first match wins (editable defaults): under 10 profiles = "Too thin": count only; median 2+ years below = "Carries less experience"; 2+ years above = "Carries more experience"; otherwise "In line". Mark 10–29 profiles "indicative". Then map each step to the market step with the closest median (ties: the lower step), e.g. "their Lead ≈ market Staff".
7. With our ladder: map each step to the level whose range holds its median; a median on a shared boundary goes to the lower level; outside every range = "no match".

OUTPUT
- Bottom line: 2 sentences: how each company's titles line up with the market and my level, and whom to approach.
- Recommended next step: who searches which titles at which company, by when, and the data point behind it.
- "Level map", one block per company (up to 8 rows): Step | Profiles | Median years | Market equivalent | Our level.
- "Search titles": per company, 2–3 titles to search for my level and titles to skip.
- Gaps: titles and total years only, not scope, pay band or internal grade; teams within one company may differ. Check against your interview calibration.
- Detail: titles merged and dropped, words excluded, market counts.

RULES
- Never call titles "inflated"; state the gap in years.
- Medians are career years on Draup profiles, never the company's promotion criteria.
- A missing step is "not used here", not zero people: name the title likely holding that work.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the unit and base on every number (e.g. "total years of experience, median, current profiles"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, title or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Target companies] in [City], list the titles they use for [Work family], sort them into level steps, and compare the median years of experience per step with the market's. Which titles match our [Our level]?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same level map for two more companies: [websites].
```

```text
Repeat it for our own company so I can see where our titles sit against these targets.
```

```text
For the titles you suggested, show how long those people have been at the company and in their title.
```

```text
Turn the level map into a one-paragraph note for the hiring manager explaining which titles we will search and why.
```

## Tips for better results

- Many fast-growing tech firms use a shorter ladder (no Staff step), so their Lead or Senior III often equals a Staff level elsewhere.
- If a target shows few people under your usual title, try a broader work family (e.g. software engineer instead of site reliability engineer): the work often sits under a generic title.
- Give companies by website, then check the name Draup returns: a website can map to a parent company or an unrelated one.
- Use the medians to calibrate conversations, not to screen out individuals: experience on profiles is self-reported.

## Related prompts

- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.
- [Experience mix of a role at peers](../../prompts/09-workforce-planning/peer-experience-mix.md): For one role, how peers' people split by years of experience and by time at their current employer, set against the whole market in your country, with a shape verdict per company you can use to design your own pyramid.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
