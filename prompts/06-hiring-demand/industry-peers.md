[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Industry peers hiring my role, by hub

> **For one role in up to 3 hub cities: how much of the hiring comes from your own industry, which industry peers are posting now, how that compares with your industry's share of the talent pool, and which other industries to recruit from.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You recruit in one industry (for example fintech or banking) across several cities and need to know whether your peers or other sectors are the real competition for a role, and which peers to watch. Use "Who is hiring this role most" for every employer posting the role in one market, "Talent with our industry experience" when the question is how many people already know your industry, and "Which industries hold the talent" for the full industry mix in one place. | Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 4–6 min | Hiring demand, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Hubs]` | London, Berlin, Lisbon |
| `[My industry]` | fintech and banking |
| `[Adjacent industry (optional)]` | insurance |
| `[My company (optional)]` | northwindhealth.com |
| `[Context (optional)]` | we avoid recruiting from consultancies |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my recruiting market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Hubs: [up to 3 cities, e.g. London, Berlin, Lisbon — skip if you ran the start-here prompt]
- My industry: [e.g. fintech and banking]
- Adjacent industry (optional): [e.g. insurance]
- My company (optional): [website, e.g. northwindhealth.com, to keep us out of the lists — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we avoid recruiting from consultancies"]

STEPS
1. Resolve Role, Hubs and My company. Match My industry and Adjacent to Draup's industry names and say which were used; if My industry is fintech or payments, say Draup files these companies under banking & financial services.
2. Per hub, postings for Role (last 12 months, job boards excluded) by employer industry, unassigned included; show the unassigned share. Take my industry's and Adjacent's postings and their share of tagged postings (total minus unassigned), since Draup's pool shares exclude talent without an industry.
3. Per hub, the top 15 employers posting Role whose main industry is mine or Adjacent, job boards excluded. Drop my company and its group and staffing firms (unsure? mark "possible staffing"; mark generic or unclear names "unverified" and keep them out of the top 5), and merge one group's entities (e.g. a bank and its investment arm).
4. Per hub, the industry mix of the Role's talent pool: pool estimate, in-industry talent and share, and the three largest other industries (skip any Context rules out).
5. Read per hub, first match wins (editable defaults), comparing the in-industry share (My industry plus Adjacent, if given) of postings with its share of the pool:
   - "Unknown": fewer than 30 in-industry postings, or Draup marks every in-industry pool share as below its threshold; if only one is below, rate the combined share and name the thin one.
   - "Peers crowd the market": postings share at least 1.5× pool share.
   - "Peers hire below their share": postings share under two-thirds of pool share.
   - "Balanced": anything in between.

OUTPUT
- Bottom line: 2 sentences: the hub where my industry competes hardest for this role, and where cross-industry sourcing matters most.
- Recommended next step: one action (who targets which peers, by when) and the figure behind it.
- "Industry pressure by hub": Hub | In-industry postings (12 months, share of tagged postings) | In-industry talent (share of pool) | Read | Two biggest other industries in the pool.
- "Peers hiring now": one line per hub listing the top 5 in-industry employers and their postings (last 12 months).
- Gaps: postings carry the employer's main industry only; the industry mix blends profiles and postings; check your ATS for past hires' sources.
- Detail: employers 6–15 per hub; industry rows; possible staffing.

RULES
- If unassigned postings exceed a third of a hub's total (editable default), mark that hub's Read low confidence: unassigned postings can hide young firms in my industry.
- Posting counts and talent estimates are different measures: compare shares only, never divide one count by the other.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Talent size is Draup's modelled estimate: show the pool's 95% range where given.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Hubs]: my industry's share of postings versus its share of the talent pool, the top industry peers posting now, and the two biggest other industries to recruit from in each hub.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Recruit from one target company" for the peer with the most postings in [Hub].
```

```text
Repeat this for [Second role] in the same hubs and show both roles side by side.
```

```text
Build a target list from the top recruit-from industry in [Hub] using "Target companies to source from".
```

```text
Compare the last 6 months of in-industry postings with the 6 months before, per hub.
```

## Tips for better results

- Fintechs are often filed with banks; if a fintech you know is missing, look it up by website and check its industry tag.
- A hub where peers hire below their share is often a good place to pitch industry experience as a draw.
- Consultancies often lead posting counts; deciding up front whether to recruit from them keeps the recruit-from list useful.

## Related prompts

- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.
- [Talent with our industry experience](../../prompts/01-talent-supply/industry-experience.md): For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.
- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_talent_vertical_distribution_roles_v3`

Status: **tested live**. Prompt id: `demand-industry-peers`.

</details>

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
