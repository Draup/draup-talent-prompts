[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where to open our next recruiting office

> **A ranked shortlist of up to 5 cities for a new office or desk, scored on postings for the role you place, growth, how much of that demand already runs through agencies, hiring difficulty and pay (your fee size), with an Open, Watch or Skip call for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your staffing, RPO or search firm is planning a new office or a remote desk and has candidate cities. Use "How much hiring runs through agencies" for one market's agency share in depth, and "Find clients for my staffing desk" once the city is chosen. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 6–10 min | Hiring demand, Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role we place]` | Data Engineer |
| `[Candidate cities]` | Dallas, Atlanta, Charlotte, Phoenix, Denver |
| `[Our fee]` | Optional: 20% of first-year base |
| `[Context]` | Optional: budget for one office next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role we place: [one role, e.g. Data Engineer]
- Candidate cities: [3–5, e.g. Dallas, Atlanta, Charlotte, Phoenix, Denver]
- Our fee (optional): [default 20% of first-year base]
- Context (optional): [e.g. "budget for one office next year"]

STEPS
1. Resolve the role and cities to Draup's exact names.
2. Screen all cities in three lookups: average monthly postings for the role (× 12 ≈ last 12 months); median base pay per city plus national, with 10th–90th percentiles and confidence; and Recruiter median base pay per city (Draup's Recruiter role).
3. Fee per placement = median base × Our fee, in USD at Draup's rate; fee pool = 12-month postings × fee per placement (a ranking index, not revenue); placements to fund one recruiter = Recruiter median ÷ fee per placement. Keep the 3 largest fee pools; name the others with figures.
4. For each kept city, one city per lookup: hiring difficulty with its drivers; the 20 employers posting most for the role (job boards excluded); monthly postings over the last 24 full months (last 12 vs previous 12).
5. Type each employer: staffing firm, IT services or consulting, or in-house. Agency share = staffing-firm postings ÷ the city's 12-month postings for the role (a floor: agencies outside the top 20 are missed); also give their share of the top 20.

OUTPUT
- Bottom line: 2 sentences: the city to open in, and why it beats the runner-up.
- Recommended next step: one action (who, by when) and the number behind it.
- "City scorecard": City | Postings, 12 mo (growth) | Agency share (floor) | Difficulty (band) | Median base (fee; placements per recruiter). Ranked by call, then fee pool.
- "Calls": City | Open / Watch / Skip | Why, in one line | Top 3 in-house hirers to call.
- Gaps: no bill rates, fees, fill rates, office costs or client relationships in Draup; postings aren't agency reqs. Check client lists and non-competes.
- Detail: screen, pay ranges, typed employers, monthly postings.

RULES
- Call, first match wins (editable defaults): Skip if postings fell 20%+ (12 vs 12) or the fee pool is under a third of the best city's; Open if postings grew (0% or more), difficulty is 5+ and agency share is 5–30% (or IT-services firms hold 40%+ of the top 20); else Watch. Within 1 point of a threshold: "borderline". A city missing growth, difficulty or comparable pay can't be Open: "Watch (incomplete)".
- Pay at LOW confidence, identical across cities, with a 10th percentile equal to the 90th, or over 40% from the national median is "indicative": show it, compute no fee pool, never rank on it.
- Draup's filters don't remove staffing firms: identify them by name; list unsure ones as "possible agency". IT-services firms are not agencies.
- Difficulty within 0.3 is a tie. Never call a city Open on volume alone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling or wider area holding the city. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "postings, last 12 months"; "median annual base pay, USD"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers; one location at a time.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Candidate cities] for a new [Role we place] desk: postings and growth, agency share of postings, hiring difficulty and median base pay (fee per placement at [Our fee]); Open, Watch or Skip each city.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top city, run "Find clients for my staffing desk" to list the in-house employers to call first.
```

```text
Repeat with [Second role] and show which city wins for both roles.
```

```text
Run "How much hiring runs through agencies" for [Role we place] in [City] to see which rival agencies lead and whether they are growing.
```

```text
Draft a one-page office business case for our partners from this. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A market with almost no agency postings is not always open ground; employers there may simply hire direct by habit.
- IT-services firms often subcontract to agencies, so a services-heavy city can still suit a staffing desk.
- Run it for the two or three roles that earn most of your fees; a city that wins on only one role is a riskier bet.
- A remote desk can often serve a nearby metro before you commit to an office lease.

## Related prompts

- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
