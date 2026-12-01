[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where a company's function team sits

> **How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Benchmarking how a peer organises one function across sites, or designing a shared-service or capability centre. Use "Map a company's sites and new locations" for all functions together, and "Compare HR teams across peers" to compare HR across several companies. | HR Business Partner, Workforce Planner & People Analytics, Location Strategy & GCC | In-house HR & TA | 2–4 min | Company workforce, Hiring demand, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | lamnapharma.com |
| `[Function]` | Finance & Accounting |
| `[Context]` | Optional: we're designing a finance shared-service centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR business-partnering analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. lamnapharma.com]
- Function: [one of IT, R&D, Sales & Marketing, Customer Support & Service, Finance & Accounting, Human Resources, Supply Chain, Procurement, Legal; e.g. Finance & Accounting]
- Context (optional): [e.g. "we're designing a finance shared-service centre"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use the function name exactly as listed above ("Human Resources", never "HR"); R&D may come back labelled ER&D.
2. The function's summary: Draup-tracked headcount, number of sites and globalization index (0-10; higher = more countries).
3. Pull the function's sites: top 10 metros by site workforce, with the workforce range, site tag (HQ, capability centre, new site), the function's postings in the last 12 months and the growth index (postings per tracked site employee), plus the high and low growth bands Draup returns.
4. Pull the work areas this function is hiring for (top 6, last 12 months) with monthly counts.
5. Pull outside vendors with active engagements in the function's main work areas from step 4: total count, and the top 5 by engagement count with delivery locations.
6. Work out (editable defaults):
   - Concentration: share of the function's headcount in the top 3 sites; if it tops 100%, the bases differ: say so and skip it.
   - Model (first match wins): "capability-centre led" if tagged capability-centre sites hold 30% or more of the top-10 workforce; "hub-based" if a non-HQ site is larger than the HQ; otherwise "HQ-centred". If the HQ has far more postings than tracked staff, call the label tentative.
   - Growing sites: growth index above Draup's high band, with at least 10 postings.
   - Quiet sites: more than 100 tracked people and no postings in 12 months.

OUTPUT
- Bottom line: 2 sentences: how this function is organised geographically and where it is adding roles, and what that means for my benchmark or plan.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Where the team sits": Metro | Site workforce (range) | Tag | Postings (12 months) | Status (growing, quiet, steady). Top 10.
- "Footprint": one line: headcount, sites, top-3 share, model, globalization index.
- "What they're hiring for": one line, top work areas with posting counts.
- "Outside help": one line: vendor count and top 3 names with delivery locations.
- Gaps: headcount is Draup's site-tracked estimate, not HR records; an untagged large site may still be a shared-service centre; Draup doesn't measure vendor headcount.
- Detail: full site, work-area and vendor tables.

RULES
- Sites with fewer than 25 tracked people drop out of the ranking (editable default).
- Never divide the function's headcount by the company's reported headcount; they are different bases.
- If the function returns no sites, try the closest function name once (e.g. R&D vs ER&D) and stop if it is still empty.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked site workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Label every location figure city or country; if a source names only a country, say so.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where does [Company]'s [Function] team sit? Tracked headcount, sites and globalization index; top 10 sites with range, tag, postings and growth; top-3 concentration and operating model; work areas hiring; outside vendors; one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same view for [Peer company] and compare the two footprints in one table.
```

```text
Repeat this for Human Resources at [Company] and tell me whether HR and finance share the same hubs.
```

```text
For the growing sites, which roles are they posting? Top 10 titles per site.
```

```text
Write a one-page benchmark note on this function's operating model for our design workshop. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Large untagged sites outside the HQ country are often shared-service hubs; check the site's postings and work areas before labelling it.
- Compare the function's postings with its site workforce: a small site with many postings is usually being built up.
- Function names must match Draup's list exactly; "Human Resources" works where "HR" does not.

## Related prompts

- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Compare HR teams across peers](../../prompts/13-company-workforce/hr-team-benchmark.md): A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Map a company's roles and skills](../../prompts/08-skills-and-roles/company-architecture.md): A company's job architecture as its postings show it: hiring by function, the main roles in each function with their skills, tools and titles, and the skills it is ramping up or winding down.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
