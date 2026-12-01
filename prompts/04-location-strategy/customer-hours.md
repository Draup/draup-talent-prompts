[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Customer-hours coverage across hub cities

> **For 3–4 candidate service hubs, how many of your home market's business hours each city can cover in local daytime or evening, the shift it would need for full cover, plus language-tagged job postings and hiring difficulty for your service role, with a Full / Partial / Night-shift fit per city.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are choosing a contact-centre, support or operations hub that must serve customers in another time zone, and time-zone fit is the first filter. Use "Language-skill demand across hub cities" when language coverage is the main question, "Shortlist cities for a new hub" when pay, pool and difficulty decide, and "Location decision memo" to put the final choice to leadership. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership | Everyone | 4–6 min | Location ecosystem, Hiring demand, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Home market and hours]` | US Eastern customers, 08:00–20:00 local, UTC−5 in winter |
| `[Candidate cities]` | Manila, Bogotá, Kraków, Guadalajara |
| `[Service role]` | Customer Service Representative |
| `[Language]` | Optional: English |
| `[Acceptable local shift window]` | Optional: 07:00–22:00 |
| `[Context]` | Optional: 120 agents for a US insurance claims helpline |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my service-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Home market and hours: [e.g. US Eastern customers, 08:00–20:00 local, UTC−5 in winter]
- Candidate cities: [3–4, e.g. Manila, Bogotá, Kraków, Guadalajara]
- Service role: [e.g. Customer Service Representative]
- Language (optional): [the language customers need; default English]
- Acceptable local shift window (optional): [default 07:00–22:00 local (editable default)]
- Context (optional): [e.g. "120 agents for a US claims helpline"]

STEPS
1. Resolve the cities (metro and country) and the role to Draup's exact names.
2. Time zones: one lookup per country (cities in one country share it); Draup lists each country's UTC offsets in standard time. Several offsets: show them and use the one I confirm for the city, else work out the best and worst case.
3. Overlap, per city: convert home hours to UTC, then to local time. Hours covered = home business hours inside the local window. Name the local shift for full cover (e.g. "16:00–04:00").
4. Language demand, per city: postings tagged with Language, last 6 full months, all employers, with the leading industry (one lookup each). Language is the city's main local language: show the count, don't rank on it.
5. Difficulty, per city: the role's hiring difficulty with drivers (one lookup each; the country's, labelled, if the city has none).

OUTPUT
- Bottom line: 2 sentences: which city covers our customer hours best without night work, and the trade-off against language demand and difficulty.
- Recommended next step: one action (who, by when) and the number behind it.
- "Hours coverage": City | UTC offset (standard time) | Home hours covered in the local window (of N) | Local shift for full cover | Fit.
- "Service market": City | [Language]-tagged postings (last 6 full months) | Leading industry | Role difficulty (0–10, band). Same order.
- Gaps: time zones are per country, standard time only: check daylight saving and the city's own zone. No data on shift premiums, night-work rules or night-shift attrition. Language counts show demand, not speakers.
- Detail: offsets, hour-by-hour conversion, industry splits, difficulty drivers.

RULES
- Fit, first match wins (editable defaults): "Unknown" if the offset is missing or unconfirmed with best and worst cases on different sides of a threshold; "Full" if every home hour falls in the local window; "Partial" if at least half do; "Night shift" otherwise. A daylight-saving change can move a city by one hour for part of the year: if that flips the fit, say "Full in winter, Partial in summer" (or similar).
- Language counts are a floor: only some postings are tagged, and tagging has grown. Under 10 tagged postings in the window is "thin": list it, don't rank on it.
- Difficulty scores within 0.3 points are a tie: say "no meaningful difference".
- If the city strongest on difficulty or language needs night work, say so in the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings tagged English, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. If a city has no city-level data, use the country and say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Candidate cities], how many of [Home market and hours] can each cover between 07:00 and 22:00 local? Add [Language]-tagged postings (last 6 months) and hiring difficulty for [Service role], and rate each city Full, Partial or Night shift.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the talent pool and median base pay for [Service role] in the Full-fit cities with "Shortlist cities for a new hub".
```

```text
Re-run for UK customers, 08:00–18:00, and show which fits change.
```

```text
Show who posts most for [Language]-tagged roles in [City] and how many are outsourcers or staffing firms.
```

```text
Draft a one-page time-zone and language summary for the operations steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Write the home hours you actually staff, not office hours; extended-hours helplines change the answer most.
- A city covering most hours in an evening shift is often easier to staff than a full night shift; ask your operations lead which they can run.
- Countries spanning several time zones (Mexico, Brazil, Indonesia) need the city's own zone confirmed before the overlap counts.
- Language tags under-count a city's main local language, so a Spanish-speaking city can look thin on Spanish.

## Related prompts

- [Language-skill demand across hub cities](../../prompts/04-location-strategy/language-hubs.md): A ranking of 3–5 hub cities by job postings tagged with a language such as German or French, the employers asking for it most, and whether a trend can be read yet.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
