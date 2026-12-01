[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where credential holders work and live

> **Where people who list a given certification (e.g. CCRN, CISSP, PMP) live by metro and work by employer, what jobs they hold, and which employers ask for it in postings.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A credential is the real filter for the req and you want to search on it. Use "Credential stack for a role" first to decide which credentials to require, and "Find a specialty inside a broad role" when a specialty title, not a credential, defines the talent. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Credential]` | CISSP / Certified Information Systems Security Professional |
| `[Region]` | Texas |
| `[City]` | Optional: Austin |
| `[Title words]` | Optional: security, cyber |
| `[Context]` | Optional: need people who can start within 60 days |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Credential: [short form and full name, e.g. CISSP / Certified Information Systems Security Professional]
- Region: [state, province or country, e.g. Texas]
- City (optional): [metro for the employer list; default: the largest metro in Region]
- Title words (optional): [to keep one job family, e.g. security, cyber]
- Context (optional): [anything else, e.g. "need people who can start within 60 days"]

STEPS
1. Resolve Region and City to Draup's exact names; say which were used. Search profiles for the credential's short form first; if fewer than 50 holders in Region (editable default), retry once with the full name and say which spelling worked.
2. Where they live: count profiles listing [Credential] in each metro of [Region]. Keep the top 10 with counts and note the Region total.
3. Where they work: current employers of holders in [City]. Work with the top 30: merge variants and brands into parents; tag each In-house, Consulting or IT services, Staffing, Government or military; drop junk rows and look-alikes (a name that only resembles a known employer, or an organisation clearly outside the region); keep the top 10.
4. What they do: the top 15 current titles of holders in [City]; merge spelling variants and group them into 3–5 job families (e.g. security engineering, security management, audit).
5. Who asks for it: the top 15 companies whose job postings in [City] name [Credential], last 12 months (job boards excluded). Merge names; flag staffing firms. Mark each step-3 employer Yes or No for appearing here.
6. If Title words are given, repeat steps 2–3 for holders whose titles contain them and show both views.

OUTPUT
- Bottom line: 2 sentences: where holders of [Credential] are concentrated in [Region] and the employers to search first in [City].
- Recommended next step: one action (e.g. "search the top 3 in-house holders this week with the credential plus the top two titles") and the data point behind it.
- "Where they live" (top 10): Metro | Profiles listing [Credential].
- "Where they work in [City]" (top 10): Employer | Holders | Type | Also asking in postings?
- Gaps: credentials are self-listed on profiles and may have lapsed; Draup can't verify them; postings that ask for it don't show how many hires; check the issuing body's verification before an offer.
- Detail: job families and titles held; companies asking (staffing flagged); spellings searched.

RULES
- Holder counts are profiles listing the credential, a floor: write "at least" and never compare them with talent-size estimates.
- Posting counts and holder counts are different measures: separate columns, never combined, divided or ranked together.
- Government and military holders: list them, labelled; transition timing and clearance rules differ, so never rank them first without saying so.
- Staffing firms post for unnamed clients: list them separately, never as the employer behind the demand.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing CISSP, current"; "postings naming it, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every credential, company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where people listing [Credential] live in [Region] (top 10 metros) and work in [City] (top 10 employers, typed), the jobs they hold, and which companies ask for it in postings (last 12 months).
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a Boolean string for [Credential] holders in [City] using the top titles above, with the credential's short form and full name.
```

```text
Repeat the employer list for the second-largest metro.
```

```text
Compare the in-house employers above on employer brand so I can pick the pitch.
```

```text
Write a short note to the hiring manager on where holders sit and what that means for the search. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Search both the short form and the full name: people list credentials in many formats.
- Large holder counts at consulting and IT-services firms often mean billable specialists who are open to an in-house move.
- Government and military holders can be strong fits, but transition dates and clearance rules shape when they can start.

## Related prompts

- [Credential stack for a role](../../prompts/07-recruiting-and-sourcing/credential-stack.md): The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.
- [Find a specialty inside a broad role](../../prompts/07-recruiting-and-sourcing/specialty-pool.md): The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- [Most requested certifications for a role](../../prompts/06-hiring-demand/certifications.md): The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- [Which certifications to fund](../../prompts/08-skills-and-roles/certifications-to-fund.md): A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
