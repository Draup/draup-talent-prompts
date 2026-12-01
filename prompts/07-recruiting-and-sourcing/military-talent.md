[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Find talent with military experience

> **Where people in a role whose work history includes military service live, the metros where they are concentrated against the overall pool, which employers they work for now, and three outreach angles for a military or veteran hiring programme.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run or are launching a military and veteran hiring programme, a transition fellowship or a targeted campaign for technician, IT security, facilities or logistics roles. Use "Where credential holders work and live" when the target is a certification rather than a service background, and "Target companies to source from" for the employers to recruit from with no military angle. | Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Surgical Technologist |
| `[Area]` | Texas |
| `[Branches]` | Optional: Army, Navy, Air Force |
| `[Our sites]` | Optional: San Antonio, Houston |
| `[Context]` | Optional: we run a military-transition fellowship for techs |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist for military-experienced talent. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Surgical Technologist]
- Area: [one state, country or up to 3 metros, e.g. Texas]
- Branches (optional): [default: Army, Navy, Air Force, Marine Corps, Coast Guard, Space Force]
- Our sites (optional): [metros we hire in, e.g. San Antonio, Houston]
- Context (optional): [e.g. "we run a military-transition fellowship for techs"]

STEPS
1. Resolve Role to the job title people use in profiles and to Draup's nearest role name; resolve Area to Draup's place names (a state may resolve to the whole country: use "<State>, United States") and each branch to its own employer name only (e.g. "United States Army"; never look-alike charities or insurers); say which names were used.
2. Where they are: Draup profile counts by metro for people now working as Role in Area whose work history includes one of the Branches. Run the same search without the military filter. Military share per metro = military-experienced profiles ÷ all profiles, both from this one search type.
3. Where they work now: the top 20 current employers of the military-experienced group in Area. Merge spelling variants and group brands; tag each Government or military, Defence or IT contractor, Staffing firm, Education, Industry employer, or Other; keep the top 10.
4. Still serving: rows whose current employer is a branch or defence department are people still in uniform or civilian defence staff; show them as one line, not as rivals.
5. Rank metros by military-experienced profiles. Flag "concentrated" where a metro's military share is at least 1.5× the Area-wide share (editable default). Under 20 military-experienced profiles: "thin", list but don't rank or flag. None reaches 20? Rerun steps 2–3 once with a broader title and say so.
6. If Our sites are given, mark each site's metro as concentrated, average (0.67–1.49×), below average or thin.

OUTPUT
- Bottom line: 2 sentences: where military-experienced Role talent clusters in Area, and what that means for our outreach.
- Recommended next step: one action (who, what, by when), e.g. a transition-programme partnership or a targeted campaign in the top concentrated metro, with the number behind it.
- Table "Where military-experienced [Role] are": Metro | Military-experienced profiles | All profiles | Share % | Flag. Top 8.
- Table "Where they work now": Employer | Profiles | Type. Top 10.
- "Three outreach angles": each grounded in one figure (a concentrated metro, a dominant employer type to recruit from, our sites' position).
- Gaps: Draup cannot confirm veteran status, service dates, discharge, clearances or credentials earned in service, and people without public profiles are missing. Use your own veteran-hiring records for reporting.
- Detail: all metros; employers 11–20; branch filter used.

RULES
- "Military-experienced" means a military branch appears in a profile's work history. Never call it veteran status, never report it as a protected-group count, and never use it to screen or rank individuals; it is for outreach planning only.
- Shares only within one search type; never divide by a talent-size estimate or by another tool's count.
- Small counts are normal here: say so, and never compute a share on under 20 profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and employer to Draup's exact name before pulling data, and say which name was used.
- Put the unit on every number ("Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and branch I asked about came back. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with Draup's closest spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, location or title. Never output individuals' names, profiles or contact details; never infer ethnicity, nationality, age, disability or other protected traits. Keep the top 10–15 rows and merge spelling variants.
- Location and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Area], show where people whose work history includes military service are concentrated against the overall pool, which employers they work for now, and three outreach angles for our military hiring programme.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for our three other priority roles and rank which has the most military-experienced talent near our sites.
```

```text
Draft a recruiter outreach note for military-experienced people in this role, with no claims about anyone's service.
```

```text
Run "Pay range for one role and city" for this role in the top concentrated metro so we know the base to quote.
```

```text
Turn this into a half-page brief for our veterans' employee network and talent-acquisition leads.
```

## Tips for better results

- Search titles often differ between military and civilian work; if counts look thin, retry with the broader civilian title.
- Defence contractors and government agencies are often the first civilian stop after service, so they can be good places to recruit from.
- Counts here are profiles with public work histories, so treat them as a guide to where to focus, not as the size of the market.
- Keep veteran status reporting in your own HR systems; this view is for planning outreach only.

## Related prompts

- [Where credential holders work and live](../../prompts/07-recruiting-and-sourcing/credential-holders.md): Where people who list a given certification (e.g. CCRN, CISSP, PMP) live by metro and work by employer, what jobs they hold, and which employers ask for it in postings.
- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Bootcamp and community routes into a role](../../prompts/11-diverse-talent/nondegree-routes.md): The community and technical colleges, bootcamps, non-profit training programmes and certificate programmes that appear most on the profiles of women currently in a role in one place (inferred gender, aggregate counts), ranked as partner channels for routes in that don't need a four-year degree.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
