[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Industry-experienced bench for a new centre

> **For up to 4 centre roles across up to 3 candidate cities: the all-industry pool, the pool already working in your industry, a call per role on whether to hire domain experience or train it, and the city with the deepest domain bench.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| While shortlisting cities for a centre whose work needs industry knowledge (insurance claims, banking operations, clinical data), or when the business insists every hire has domain experience. Use "Talent with our industry experience" for one role across up to 5 places with adjacent industries, "Can this city staff our new centre?" for the full staffing check and ramp plan, and "Shortlist cities for a new hub" to score cities on pay, difficulty and cost too. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent supply, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Roles and hires]` | Business Analyst 60, Data Analyst 40, Software Development Engineer 200, Claims Specialist 100 |
| `[Candidate cities]` | Hyderabad, Pune, Krakow |
| `[Context]` | Optional: claims leads must have insurance experience; engineers can learn the domain |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my centre talent-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [the domain experience you care about, e.g. Insurance — skip if you ran the start-here prompt]
- Roles and hires: [up to 4 roles with planned hires, e.g. Business Analyst 60, Data Analyst 40, Software Development Engineer 200, Claims Specialist 100]
- Candidate cities: [up to 3, e.g. Hyderabad, Pune, Krakow]
- Context (optional): [e.g. "claims leads must have insurance experience; engineers can learn the domain"]

STEPS
1. Resolve the industry, roles and cities and say which names were used; for a title that isn't a Draup role, use the nearest role and say so. For a specialist role (e.g. claims, underwriting, actuarial), check Draup's peer roles in its family and size up to 4 of those peer roles in the first city only (one lookup) and name any with a much larger pool: offshore centres often hire under those titles.
2. For each city, one pull for all roles: talent pool with 95% range and projected growth per year (all industries).
3. For each city, one pull for all roles filtered to talent at companies whose main industry is Industry: the domain-experienced pool with 95% range.
4. Per role and city: domain share = domain pool ÷ all-industry pool (same Draup model); domain cover = domain pool ÷ planned hires.
5. One call per role and city, first match wins (editable defaults): Not in Draup (no row, or all-industry pool under 50); Domain-scarce (domain pool under 5 × hires); Hire domain for leads only (5–20 × hires); Domain-hireable (over 20 × hires). Under 10 hires: Domain-hireable if the domain pool is 50+, else Domain-scarce.
6. Rank the cities by how many planned hires sit in roles called Domain-hireable, then by total domain pool.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest domain bench for this centre, and which roles should hire domain experience versus train it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Domain bench": City | Role | All-industry pool (95% range) | Domain pool (share) | Call. Largest role first, up to 12 rows.
- "Where to train instead": up to 3 Domain-scarce role-and-city pairs, with the all-industry pool to train from and any larger peer role from step 1.
- Gaps: Draup doesn't show years in the industry, product lines, licences or past employers' industries. People doing this work for your industry at IT-services, outsourcing or consulting firms sit outside the domain pool. Check what the business truly requires.
- Detail: growth per year (all industries only; "Not in Draup" where no figure is given), filters applied, peer-role pools checked.

RULES
- If the domain pool rests on fewer than 30 Draup profiles, or Draup shows no profile count for it, mark it "thin" and never let a thin figure decide a city's rank.
- A domain share above 100% or a domain pool larger than the all-industry pool means the estimates disagree: show both, mark "check", and don't use it.
- Within 10% of each other on total domain pool, call the cities tied and name what else differs (pool size, growth).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, industry and city to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup modelled estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill, industry or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Label every location figure city or country.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles and hires] (up to 4) in [Candidate cities] (up to 3): all-industry pool vs pool already in [Industry], a hire-domain-or-train call per role, and the city with the deepest domain bench.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Domain-scarce roles, which industries hold most of that talent in [City]? Use "Which industries hold the talent".
```

```text
Run "Can this city staff our new centre?" for the top city using the role names that gave the larger pools.
```

```text
Which local employers in [Industry] hold the most of this talent in [City]? Use "Industry peers with centres in a city".
```

```text
Draft a one-paragraph note for the business on which roles need domain experience and why.
```

## Tips for better results

- Specialist titles often have small modelled pools offshore; the same work is frequently hired as associate, specialist or examiner titles, so check the peer roles the answer names.
- Domain experience is often essential for team leads and reviewers but optional for most engineers; set the requirement by role, not for the whole centre.
- Treat a domain pool resting on few profiles as a direction, not a number to plan against.
- Pair this with your own data on how past hires without domain experience performed.

## Related prompts

- [Talent with our industry experience](../../prompts/01-talent-supply/industry-experience.md): For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
