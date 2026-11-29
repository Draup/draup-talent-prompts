[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Industry talent snapshot

> **A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Starting an industry-level conversation with leadership, entering a new industry, or refreshing your view of a sector you hire from. Use "Compare two industries for talent" when you are choosing between two sectors, "Fastest-growing companies in an industry" to go deep on the growers, "Compare an industry in two countries" for one industry side by side in two countries, and "Industry talent outlook for the board" when the answer goes into a board pack. | CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC | Everyone | 4–6 min | Industry ecosystem, Hiring demand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Medical Devices |
| `[Country for hiring figures (optional)]` | Germany |
| `[Context (optional)]` | we are Northwind Health, a hospital group hiring service engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my industry talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Medical Devices]
- Country for hiring figures (optional): [full country name, e.g. Germany; default: global; company lists stay global]
- Context (optional): [e.g. "we are Northwind Health, hiring service engineers"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Hiring volume: pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded; in the country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Report the industry's postings, change and share of that baseline, plus the market's change.
3. Departments: up to 25 departments behind the industry's postings (latest 12 months); shares of all tagged postings.
4. Employers, two ways: (a) Draup's list of the industry's biggest employers by Draup-tracked workforce; (b) the top 20 posters in the industry (latest 12 months, country if given), keeping 10 after removing staffing firms. Note who is big but posting little, or the reverse.
5. Growers and shrinkers: pull Draup's fastest-growing and fastest-shrinking company lists for the industry. After the rules below, keep the top 8 of each by people added or lost.
6. Startups: keep Draup's top 8 startups for the industry by momentum score.

OUTPUT
- Bottom line: 2 sentences: is the industry heating or cooling against the market, and what it means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Market pulse": Measure | Value | Window. Rows: industry postings, change, market baseline change, share of baseline, top 3 departments with shares.
- "Who matters": Company | Why listed (biggest employer, top poster, grower, shrinker, startup) | Figure with unit. Up to 10 rows.
- Gaps: company lists have no country filter; postings are demand, not hires; a shrinker may reflect a sale or acquisition, not cuts.
- Detail: top 10 employers and posters; growers and shrinkers (Company | Previous -> Current | People | %); startups; flagged rows.

RULES
- Flag and exclude growers with previous headcount under 100 or growth above 150% (editable defaults): usually a spin-off, rename or re-tagging.
- Flag conglomerates, companies mainly in another industry and service providers to it (contract research, contract manufacturing, IT services).
- Call the industry "outperforming" only if its posting change beats the market's by 3 percentage points or more (editable default). Over 30% of all postings unassigned: say industry figures cover only part of the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Talent snapshot of [Industry]: postings this year vs last against the industry-tagged market, biggest employers and posters, top 8 growers and shrinkers by people added or lost, top startups, departments hiring most. Flag implausible entries.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Fastest-growing companies in an industry" for this industry and show which roles the top growers post most.
```

```text
Repeat the snapshot for [Second industry] and put the two market pulse tables side by side.
```

```text
Which of the biggest employers post the most for [Role] in [Country]?
```

```text
Turn this into a five-bullet industry briefing for our leadership offsite.
```

## Tips for better results

- Read an industry's posting change against the whole market: when overall hiring is cooling, a small fall can still mean the industry is gaining share.
- Growth lists lean towards small and mid-size firms, so a well-known giant can be hiring heavily without appearing there; look for it in the top posters list.
- Add a country to see local hiring volume; the company lists stay global.

## Related prompts

- [Compare two industries for talent](../../prompts/14-industry-outlook/compare.md): Two industries side by side on hiring volume and momentum against the market, department mix and overlap, the scale of growth and decline among the industry's fastest movers, and revenue direction, ending with which one suits your purpose: recruiting from it, expanding into it or building a desk for it.
- [Fastest-growing companies in an industry](../../prompts/14-industry-outlook/growers.md): The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach).
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.
- [Most in-demand roles in a market](../../prompts/06-hiring-demand/hot-roles.md): What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_business_function_v3`, `ecosystem_get_vertical_organization_top_employers`, `talent_demand_top_companies_v3`, `ecosystem_get_organization_increasing_workforce`, `ecosystem_get_organization_decreasing_workforce`, `ecosystem_get_vertical_organization_top_startups`

Status: **tested live**. Prompt id: `industry-snapshot`.

</details>

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
