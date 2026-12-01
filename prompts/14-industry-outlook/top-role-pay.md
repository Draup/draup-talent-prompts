[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Industry top-role pay in two countries

> **Median base pay for your industry's most-posted roles in two countries, in local currency and USD with the 10th–90th percentile range, confidence and number of salaries, plus the percentage gap per role and which gaps are firm enough to use.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Early in a cross-border hiring or offshoring discussion, when you know the industry and the two countries but not yet the team. Use "Offshoring savings on base pay" once you have a team list and want a full savings case, "One role's pay across cities" for one role in many places, and "Compare an industry in two countries" for hiring volume and employers rather than pay. | Total Rewards & Compensation, Workforce Planner & People Analytics, Location Strategy & GCC | Everyone | 2–4 min | Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Home country]` | United Kingdom |
| `[Other country]` | Poland |
| `[Roles to add]` | Optional: Actuarial Analyst |
| `[Context]` | Optional: we are Northwind Health, weighing a Polish claims team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Insurance]
- Home country: [full country name, e.g. United Kingdom]
- Other country: [full country name, e.g. Poland]
- Roles to add (optional): [up to 2 roles to price as well, e.g. Actuarial Analyst]
- Context (optional): [e.g. "we are Northwind Health, weighing a Polish claims team"]

STEPS
1. Resolve [Industry] and both countries to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Pull the top 30 job titles in [Industry]'s postings in [Home country] for the latest 12 months (job portals excluded). Merge variants and drop titles with no role meaning (e.g. trainee schemes); flag other industries' service roles. Keep the 5 most-posted roles (editable default) plus any Roles to add.
3. Map each role to Draup's name. Common titles may not be Draup roles (e.g. insurance advisor to Insurance Agent): use the nearest and say so; if none is close, use the next title.
4. Pull Draup's base pay for all kept roles, one lookup per country, with the number of salaries behind each figure.
5. Convert each median to USD (local ÷ Draup's exchange rate) and work out the gap per role: (Other − Home) ÷ Home, in %.
6. Data quality per row and country, checked in this order, first match wins: "Placeholder" if confidence is Low, the 10th percentile equals the median or the 90th, or several roles share the identical median; "Indicative" if under 30 salaries; "Usable" otherwise. A role's gap is "firm" only if both sides are Usable.

OUTPUT
- Bottom line: 2 sentences: how far apart base pay is for our industry's main roles in the two countries (firm gaps only), and what it means for where we place the work.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Pay side by side": Role | [Home country] median (USD) | [Other country] median (USD) | Gap % | Data quality. Most-posted first, up to 7 rows; mark added roles.
- "Ranges": Role | [Home country] 10th–90th (local) | [Other country] 10th–90th (local) | Salaries (home / other).
- Gaps: Draup's pay covers each role across all industries, not only [Industry]; country medians hide city differences; roles come from [Home country]'s postings; employer costs and benefits are excluded; check your own pay data.
- Detail: merged titles with counts and exchange rates.

RULES
- Show gaps as percentages, never currency differences.
- Never average gaps into one "saving" figure unless every row is firm; then call it a simple average of role gaps, not weighted by headcount.
- Placeholder rows get no gap and never appear in the bottom line; Indicative rows show a gap marked "indicative only" and must not drive advice.
- Posting counts are for [Home country] only; never set them against pay or [Other country].

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, GBP and USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months unless I give dates.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Take [Industry]'s 5 most-posted roles in [Home country] (plus [Roles to add]) and compare median base pay with [Other country]: USD, 10th–90th range, confidence, salaries, gap %. Mark thin or placeholder figures.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Offshoring savings on base pay" for the three roles with firm gaps, using our team sizes.
```

```text
Show the same roles' pay in the two largest cities of [Other country].
```

```text
Add the next 3 most-posted roles to the comparison.
```

```text
Write a short note for our finance partner on the base-pay gap for these roles. Base pay only: not bonus, equity or total compensation. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Specialist roles often have far fewer salaries behind them in the lower-cost country; price them separately before you build a case on them.
- A country median can hide a wide city spread; the gap to a capital city is often smaller than the national figure suggests.
- Add one or two specialist roles yourself: the most-posted roles in an industry are often generic sales and service roles.

## Related prompts

- [Compare an industry in two countries](../../prompts/14-industry-outlook/two-countries.md): One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.
- [Offshoring savings on base pay](../../prompts/03-pay-benchmarks/offshoring-savings.md): A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.
- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
