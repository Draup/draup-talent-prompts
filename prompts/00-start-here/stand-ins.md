[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Stand-in roles for titles Draup doesn't name

> **For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your roles carry specialty, contract or local titles that Draup doesn't list and you want every later answer to use a clear stand-in and say what it misses. Use "Match your watch-list to Draup's names" first for a long list of titles, and "Score a niche role Draup doesn't name" for a hiring-difficulty read on one niche title. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills | Everyone | 4–6 min | Hiring demand, Talent supply, Roles & skills |

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Titles Draup may not name]` | travel ICU nurse, unit secretary |
| `[Place]` | Houston |
| `[What the titles mean here (optional)]` | ICU = adult critical care; travel = 13-week contracts |
| `[Context (optional)]` | we pay travel staff a premium |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Titles Draup may not name (up to 2 on a first pass): [e.g. travel ICU nurse, unit secretary]
- Place (one city or country): [e.g. Houston — skip if you ran the start-here prompt]
- What the titles mean here (optional): [e.g. "ICU = adult critical care"]
- Context (optional): [e.g. "we pay travel staff a premium"]

STEPS
1. Split each title into the job and its qualifiers. Contract and shift words (travel, per diem, locum, nights) describe how I hire, not the job: set them aside as "contract type". Specialty and local licence words stay with the job.
2. Search the job with its specialty, then without. Judge hits by the job, not the words; ignore place names; confirm a suggested name by searching it alone. An exact role (e.g. a cath-lab nurse role) is a match, not a stand-in.
3. No exact role: search the plain occupation (e.g. "registered nurse", "home health aide") as the stand-in. If in doubt, read its peer roles once and offer a closer one.
4. Count postings in the place with my title words in the posting title and no role filter (last 12 months, all industry buckets summed). If steps 2–3 gave no plausible stand-in, list the Draup roles the top employer files those postings under and judge them by the job.
5. Narrow: the stand-in's postings in the place (same window, all buckets, unclassified included), then those with my title words in the posting title. Check the top 5 matching titles are the job; drop words catching other jobs (e.g. fellowship) and say so. Give two shares: of the stand-in's postings, and of my title's postings from step 4.
6. Only if step 2 returned a Draup skill named for the specialty: talent size with that skill against the full pool. It counts profiles listing the skill: a floor, not the specialty's size.
7. Pay stays the stand-in's: Draup has no specialty, shift or contract premium.

OUTPUT
- Bottom line: 2 sentences: which titles have a usable stand-in and how narrow each is.
- Recommended next step: the stand-in to accept or reject, who confirms it, and the share behind it.
- "Stand-in map": My title | Stand-in (Draup role) | Narrower | Shares (of stand-in / of my title's postings) | What it loses.
- "STAND-INS": one plain-text block, e.g. "ICU nurse = Registered Nurse + titles ICU / critical care (pay: all RNs; travel: contract type)", to paste under MY DRAUP NAMES.
- Gaps: what no stand-in covers (contract premiums, shift differentials, licences); track them from my placements.
- Detail: top matching titles with counts; pool with and without the skill (95% range).

RULES
- A stand-in is a proxy: label later figures "via [stand-in]".
- Under 2% of the stand-in's postings or under 20 postings (editable default) is too thin: keep the stand-in unnarrowed and say so.
- If the stand-in holds under half of my title's postings (editable default), the title is spread across roles: quote demand from the title-only count; keep the stand-in for pool and pay.
- One posting source for every count. If the professional-services bucket (where staffing agencies usually sit) holds over 20% of a count (editable default), also give the share without it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill and place to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range. Skill filters shrink the pool and drop the growth figure: name the filter.
- Postings: last 12 months unless I give dates; leave out job boards and aggregators; flag staffing firms.
- Keep to about 450 words including tables. First pass: 2 titles, one place (about 12 lookups; 3 more per title without a plausible stand-in); offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Titles Draup may not name] in [Place]: each title's nearest Draup role, how much of the title's postings it holds, a narrower from posting-title words or a Draup skill, what it misses, and a STAND-INS block.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the STAND-INS block to my ABOUT ME and label every later figure "via" its stand-in.
```

```text
Which employers posted [stand-in] jobs with [title words] in [Place] in the last 12 months? List other staffing firms separately.
```

```text
Run "Score a niche role Draup doesn't name" for [title] in [Place].
```

```text
Map the next 2 titles: [titles].
```

## Tips for better results

- Contract words like travel or per diem describe how you hire, not the job; the stand-in drops them, and your own placement data fills in the premium.
- Some specialties exist under a fuller Draup name (a cath-lab nurse role, for example); the prompt checks before falling back to a stand-in.
- Employers often post a specialty under the general title, so a posting share is usually a floor, not the specialty's true share.
- Local licence titles often share one Draup role; for many titles at once, start with "Match your watch-list to Draup's names".

## Related prompts

- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md): Your clients, the roles you place for each, your delivery locations and the companies you recruit from matched to Draup's names, conflicts between clients and recruit-from targets flagged, and a paste-ready MY DESK block with data rules framed for a staffing desk.
- [Score a niche role Draup doesn't name](../../prompts/02-hiring-difficulty/niche-title.md): For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_job_title_v3`, `get_talent_size_compare_roles_v3`, `get_account_id`, `talent_demand_top_companies_v3`, `accounts_get_skills_architecture_v3`

Status: **tested live**. Prompt id: `setup-stand-ins`.

</details>

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
