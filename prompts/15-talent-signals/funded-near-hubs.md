[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Newly funded companies near my hubs

> **Companies that raised money or opened or expanded offices in your hub cities in the last 90 days, whether they have started posting jobs in your function there, and which of your teams they are most likely to recruit from.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly, or when attrition to smaller local employers starts rising. Use "Trigger events that create staffing demand" instead if you are a staffing firm looking for clients, "Centre openings by industry or place" for large capability centres across a region, and "This week's talent moves in my city" for a weekly view of cuts and openings in one metro. | Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our hubs]` | Austin, Seattle |
| `[Function]` | ER&D |
| `[Window]` | Optional: last 90 days |
| `[Our company]` | Optional: Northwind Health |
| `[Context]` | Optional: we run a 600-person engineering hub in Austin |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my local talent-market watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our hubs: [up to 3 cities where we employ people, e.g. Austin, Seattle]
- Function: [the function our people work in, e.g. ER&D (engineering and research), Sales & Marketing, IT]
- Window (optional): [default the last 90 days; up to 365]
- Our company (optional): [e.g. Northwind Health; its own news is left out]
- Context (optional): [e.g. "we run a 600-person engineering hub in Austin"]

STEPS
1. Resolve each hub and Function to Draup's exact names and say which were used.
2. For each hub, search Draup news over the window for funding rounds plus centre setups and expansions located in that hub, phrased as a company raising money or opening or expanding an office and hiring there (up to 20 items per hub).
3. Clean hard; most items are not new employers. Read the headline to find who is raising or opening: the tagged company is often the investor, the landlord or a mis-tag. Keep funding rounds for companies based or hiring in the hub, and new or expanded headquarters, offices, R&D or engineering centres. Drop co-working and real-estate deals, lease renewals, public agencies, housing or community investments, small-business grants, debt or factoring facilities, plants and warehouses with no office hiring, and earlier-year stories. Merge outlets.
4. Find each kept company in Draup by name (pick the parent). Check the match: if the name, location or business differs from the story, use none of its figures and list it as a lead "not matched in Draup".
5. For the top 4 matched companies (largest round or site first), pull monthly job postings in that hub and Function for the last 12 months, complete months only. Read: Posting now (5 or more postings in the last 3 complete months), Early (1–4), Not yet visible (none) (editable defaults).
6. Rank, first match wins: Watch closely = Posting now; Early warning = Early, or Not yet visible with a hiring plan in the story; Background = the rest. Leads not matched in Draup are listed, never ranked.

OUTPUT
- Bottom line: 2 sentences: which new employers could start recruiting our people, and how soon.
- Recommended next step: one action with an owner and a date (e.g. "Austin site HR lead holds stay conversations with senior engineers this month") and the data point behind it.
- "New employers near our hubs": Date captured | Company | Hub | Trigger (round or site, as reported) | Postings in Function, last 3 months. Up to 8, Watch closely first.
- "Retention watch": up to 3 bullets: which of our teams overlap and what to check.
- Gaps: news captures announced rounds and sites only; small companies post few jobs; check exit interviews and referrals for these names.
- Detail: leads not matched in Draup; monthly counts; dropped items by reason; windows used.

RULES
- Postings from small companies are small: under 30 in total, show counts only, no percentages.
- Funding amounts are as reported, in the currency reported; a round is not a hiring plan unless the story says so.
- Show multi-year job targets with their year, never as immediate hiring.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every hub, function and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings in Austin, Aug–Oct 2026"; "round size, USD, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup scan of companies that raised funding or opened offices in [Our hubs], last [90] days: real employers only, whether they now post [Function] jobs there, ranked as Watch closely, Early warning or Background.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Talent news on one company" for the top Watch closely company.
```

```text
Which job titles is the top company posting in our hub over the last 90 days?
```

```text
Repeat this for Sales & Marketing in the same hubs.
```

```text
Write a short retention note for our Austin site leaders. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Expect most raw items to be dropped: office leases, grants and investor news fill these categories, so the cleaning step is where the value is.
- A newly funded company often posts its first senior roles quietly; the Early warning group is where stay conversations pay off.
- Run it each quarter for the same hubs and watch which companies move from Early warning to Watch closely.

## Related prompts

- [Trigger events that create staffing demand](../../prompts/15-talent-signals/agency-triggers.md): For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.
- [Centre openings by industry or place](../../prompts/15-talent-signals/industry-centres.md): New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- [A rival is opening near our site](../../prompts/05-talent-competitors/rival-opening-near-us.md): A High / Elevated / Low exposure call for one of your sites when a rival opens or grows nearby: the announcement checked, the rival's local hiring trend, your site's attrition, your job moves with that rival and a stay-plan trigger.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
