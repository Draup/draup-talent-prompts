[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Experience mix of a role at peers

> **For one role, how peers' people split by years of experience and by time at their current employer, set against the whole market in your country, with a shape verdict per company you can use to design your own pyramid.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You design or defend the target seniority mix for a critical role (for example whether your data engineering population is too junior or too senior) and want evidence from named peers, not just the market. Use "Junior, mid and senior availability" for the market's mix alone, "Career stages peers hire into a function" to see how peers hire rather than how they are shaped today, and "Hire junior and train, or experienced?" to cost a mix for one location. | Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent pool profiles, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Peers]` | contosobank.com, woodgrovebank.com |
| `[Our company]` | Optional: woodgrovebank.com — skip if you ran the start-here prompt |
| `[Market baseline]` | United States of America |
| `[Our own mix]` | Optional: 0–5 yrs 30%, 6–14 yrs 50%, 15+ yrs 20%; median tenure 4 yrs |
| `[Context]` | Optional: redesigning our data engineering pyramid |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job title as people write it on their profiles, e.g. Data Engineer]
- Peers: [2 websites, e.g. contosobank.com, woodgrovebank.com — skip if you saved talent competitors]
- Our company (optional): [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Market baseline: [a country, e.g. United States of America]
- Our own mix (optional): [from our HR system, e.g. "0–5 yrs 30%, 6–14 yrs 50%, 15+ yrs 20%; median tenure 4 yrs"]
- Context (optional): [e.g. "redesigning our data engineering pyramid"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 companies; offer the rest. Resolve the country.
2. Title check: pull the current job titles that match the role at the first company. Titles match on words, not the exact phrase: list any of the top 30 that are clearly a different job (e.g. "data protection engineer", "data center engineer"). If they add up to more than 5% of the count (editable default), exclude those phrases in every later lookup and say which.
3. For each company and for the market (the role in the country): the spread of total years of experience with its median, and the spread of years at the current employer with its median.
4. Group experience into 0–5, 6–14 and 15+ years (Draup's top value means 20 or more). Group tenure into under 3 years, 3–4 and 5+. Shares use each lookup's own total; the Profiles column shows the experience lookup's total.
5. Shape verdict per company against the market (editable defaults; first match wins): "Thin evidence" = under 200 profiles (still show the shape it would get, e.g. "Thin evidence (reads Senior-heavy)"); "Senior-heavy" = 15+ share at least 5 points and at least a fifth above the market's; "Early-heavy" = 0–5 share passing the same test; "Senior-light" = 15+ share at least 5 points and a fifth below; "In line" = the rest.
6. Tenure read (same tests on the under-3-years share; first match wins): "Thin evidence" under 200 profiles; "Newer team" if above the market; "Settled team" if below; else "In line".
7. If I gave our own mix, compare it with the peers' average and name the band that differs most.

OUTPUT
- Bottom line: 2 sentences: how peers shape this role against the market and what it means for our pyramid.
- Recommended next step: one action (who, what, by when) and the single share that justifies it.
- "Experience mix": Company | Profiles | 0–5 · 6–14 · 15+ yrs (%) | Median yrs | Shape verdict. Market row last.
- "Tenure at current employer": Company | Under 3 yrs % | 5+ yrs % | Median tenure | Read.
- Gaps: profiles, not headcount, so juniors are often under-represented; no grades, spans, layers or pay by band; take our pyramid from the HR system.
- Detail: 0–2, 3–5, 6–9, 10–14 and 15+ shares per company and market; titles excluded; names Draup used.

RULES
- Shares only: never compare profile counts across companies as team sizes, and never divide one lookup's count by another's.
- Experience is total years today; never treat it as age or retirement eligibility.
- Early-career shares often read low everywhere: compare each company with the market, never with an ideal pyramid.
- A company under 200 profiles stays in the table with its "Thin evidence" verdict and never justifies the next step on its own.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company, title and place came back in each answer: a missing row means an unrecognised name or no data there, not zero. Say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, title or experience. Never output individuals' names, profiles or contact details; never infer age or other protected traits.
- Experience and tenure figures are shares of Draup profiles, not of the estimated talent pool; never mix them with talent size.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] at [Peers] versus the [Market baseline] market: share of people with 0–5, 6–14 and 15+ years' experience, median experience and time at current employer, and a shape verdict per company.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the comparison for our three other critical roles and put the shape verdicts in one table.
```

```text
Add one more peer and re-rank the shape verdicts.
```

```text
Show the same experience mix for the role in our two hub cities instead of the whole country.
```

```text
Turn this into one slide for the workforce planning committee with the pyramid we propose.
```

## Tips for better results

- Compare with the market row first: early-career profiles are often sparse on public profiles, so a 'low' junior share may be normal.
- Run the title check on each peer's own titles if they use house titles (for example level suffixes or 'vice president' in tech titles).
- Keep the role title and country the same each year so next year's run shows whether peers moved.

## Related prompts

- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- [Career stages peers hire into a function](../../prompts/09-workforce-planning/peer-hiring-stage.md): For one function, the share of each peer's hires over the latest tracked year that were early career, mid career or senior, against the share of their current workforce in each stage, with net change by stage, graduate-intake months and a build-or-buy verdict per company.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- [Can each place staff our team pyramid?](../../prompts/01-talent-supply/team-pyramid.md): For a planned team shape (roles × junior, mid and senior targets) in 2–3 places, the share of each level's local pool your targets would take, a Can staff / Staff with changes / Can't staff call per place, and the band or place swap that fixes each stretched cell.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
