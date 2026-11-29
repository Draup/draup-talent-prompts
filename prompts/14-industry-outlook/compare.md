[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Compare two industries for talent

> **Two industries side by side on hiring volume and momentum against the market, department mix and overlap, the scale of growth and decline among the industry's fastest movers, and revenue direction, ending with which one suits your purpose: recruiting from it, expanding into it or building a desk for it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Choosing which adjacent industry to recruit from, deciding where to expand, or (agencies) picking which sector desk to build. Use "Industry talent snapshot" to look at one industry in depth, "Compare an industry in two countries" when it is one industry in two places, and "Which industries are hiring more" to rank them all. | CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader | Everyone | 4–6 min | Industry ecosystem, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry A]` | Semiconductor |
| `[Industry B]` | Consumer Electronics |
| `[Purpose]` | recruit hardware engineers from (or: expand into; build an agency desk for) |
| `[Country for hiring figures (optional)]` | India |
| `[Context (optional)]` | we are Fabrikam Manufacturing, hiring hardware engineers next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my industry strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry A: [e.g. Semiconductor]
- Industry B: [e.g. Consumer Electronics]
- Purpose: [one of: recruit talent from; expand into or hire within; build an agency desk for; e.g. "recruit hardware engineers from"]
- Country for hiring figures (optional): [full country name, e.g. India; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, hiring hardware engineers next year"]

STEPS
1. Resolve both industries and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Hiring: pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded; country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). For each industry: postings, change, change against the market (points) and share of the baseline.
3. Departments: pull the top 6 departments behind each industry's postings (latest 12 months, same country) with shares; name the departments in both top 6.
4. Company momentum: pull Draup's fastest-growing and fastest-declining company lists for each industry. After flagging artefacts (previous headcount under 100, growth above 150%, companies mainly in another industry), count list members at +20% or more and -10% or worse (editable defaults; fixed-length lists, not industry shares) and total the people added by the top 10 growers and lost by the top 10 decliners.
5. Money: each industry's revenue and its change (USD; period not stated).

OUTPUT
- Bottom line: 2 sentences: which industry suits [Purpose] better and the main reason.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Scorecard": Measure | [Industry A] | [Industry B] | Better for [Purpose]. Rows: postings (last 12 months); change vs market (pts); growers vs decliners (counts and people); revenue change (period not stated). Then shared departments as one unscored line.
- "What would change the answer": 2 bullets: the figures that would flip the call.
- Gaps: company lists have no country filter or stated period; revenue totals are directional; Draup can't show how easily people move from these industries to yours.
- Detail: department tables for both industries; top 5 growers and decliners for each with flags.

RULES
- "Better" depends on Purpose: to recruit from, slower hiring and more decliners help; to expand into or build a desk for, faster hiring and more growers help. Each row says which way it is read.
- Treat differences under 3 points in change against the market as a tie (editable default). Over 30% of all postings unassigned: say industry figures cover only part of the market.
- Each row compares like with like; never set a workforce count against revenue or postings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "revenue, USD, change % (period not stated)"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Industry A] and [Industry B] for [Purpose]: postings and change vs market, department overlap, growers vs shrinkers, revenue direction. Scorecard with the better choice per row and overall.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a third industry, [Industry C], to the scorecard.
```

```text
For the industry that suits our purpose better, run "Fastest-growing companies in an industry".
```

```text
Which roles do the shared departments post most in each industry?
```

```text
Turn the scorecard into a three-bullet recommendation for our leadership team.
```

## Tips for better results

- State the purpose clearly: the same figures point opposite ways for recruiting from an industry and for expanding into it.
- Industries that share departments with yours are the easiest to recruit from; a big but unrelated industry rarely helps.
- Add a country when your hiring is local; national hiring trends can differ sharply from the global picture.

## Related prompts

- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Compare an industry in two countries](../../prompts/14-industry-outlook/two-countries.md): One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_business_function_v3`, `ecosystem_get_organization_increasing_workforce`, `ecosystem_get_organization_decreasing_workforce`, `ecosystem_get_vertical_revenue`

Status: **tested live**. Prompt id: `industry-compare`.

</details>

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
