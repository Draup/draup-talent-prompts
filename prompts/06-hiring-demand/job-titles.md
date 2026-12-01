[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Job titles employers use for a role

> **The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Choosing a job-ad title candidates will search for, building search terms, or checking how the market levels a role. Use "Demand by specialty within a role" to count postings by unit, setting or practice area, "How much experience postings ask for" for years required, and "Skills employers ask for in postings" for skills. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Market]` | London |
| `[Your title]` | Optional: Data Scientist II |
| `[Context]` | Optional: we are levelling our data science ladder |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture and sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Market: [one city, metro or country, e.g. London]
- Your title (optional): [the title you plan to post, e.g. Data Scientist II]
- Context (optional): [e.g. "we are levelling our data science ladder"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Greater London, United Kingdom", or a full country name). Say which names you used.
2. Pull the top 50 job titles in postings for [Role] in [Market] (latest 12 months, job portals excluded). Titles come back as Draup's normalised lowercase text with a long tail.
3. Pull the industry breakdown for the same filters and add up every row, including the unassigned one, for total postings. Coverage = the sum of the top 50 titles ÷ total.
4. Merge variants: "sr" with "senior", singular with plural, word-order swaps and repeated abbreviations (e.g. "registered nurse rn" with "registered nurse").
5. Group each title:
   a. Level, from title words only: entry (intern, graduate, new grad, junior, associate, trainee); mid (no level word); senior (senior, sr); lead (lead, principal, charge as in charge nurse but not full-charge bookkeeper, supervisor; "staff" only in titles like staff engineer, never staff nurse or staff accountant); management (manager, head, director). Titles with ladder numbers (I, II, III) go in a separate "levelled" group.
   b. Specialism: words that narrow the role (e.g. pricing, product, applied, marketing, AI).
   c. Off-role: titles that look like a different job mapped into this role (e.g. assistants or coordinators inside an analyst role). Keep them out of the shares and list them.
6. Seniority mix = each level's share of on-role postings in the top 50.
7. If I gave a title: its postings and rank (with close variants, or the closest title by words and level), its level, the most-posted on-role title, and the most-posted alternative at the same level.

OUTPUT
- Bottom line: 2 sentences: the title most employers use, how the market levels the role, and what that means for my ad or search.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Titles": Title (variants merged) | Postings (last 12 months) | Share of all postings | Level. Top 10.
- "Seniority mix": one line with the entry, mid, senior, lead, management and levelled shares.
- "Specialisms worth knowing": up to 5, with postings.
- "Off-role titles": the ones you excluded, on one line.
- "Your title": rank, postings and the suggested alternatives.
- Gaps: titles are what employers post, not internal grades; Draup doesn't show how many candidates search each title; check your own ad performance by title.
- Detail: the full cleaned top 50 with counts.

RULES
- Coverage under 50% (editable default): say the long tail is large and shares understate rare variants.
- A title needs at least 10 postings (editable default) to be suggested as an alternative.
- Never invent titles that aren't in the list.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 50 posted titles for [Role] in [Market], last 12 months: merge variants, group by level (entry, mid, senior, lead, management) and specialism, show share of postings, flag off-role titles, and rate [Your title].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a search string for this role from the top titles and specialisms, with the off-role titles excluded.
```

```text
Compare the seniority mix with the same role in a second market.
```

```text
Which employers use the levelled (I, II, III) titles most?
```

```text
Suggest a job-ad title and two alternates for our opening, with the reasoning in one line each. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Post under the title most employers use and put your internal grade in the body; candidates search the market title.
- Specialisms (pricing, product, applied) are useful sourcing keywords even when your own title is generic.
- Off-role titles in the list are a reminder that Draup's role grouping is broad; keep them out of your search terms.

## Related prompts

- [Demand by specialty within a role](../../prompts/06-hiring-demand/specialties.md): For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- [Adjacent titles to widen the search](../../prompts/07-recruiting-and-sourcing/adjacent-titles.md): The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- [Find Draup's role for our job title](../../prompts/00-start-here/title-to-role.md): The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
