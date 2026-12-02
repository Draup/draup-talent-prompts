[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# A company's capability centres

> **A profile of one company's capability centres: which metros host them, which functions sit where with Draup-tracked workforce, hiring and exits by site, and the kind of work each centre appears to do.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are benchmarking a peer's global capability centres, briefing a client on a rival's offshore footprint, or checking who you would compete with before opening your own centre. Use "Where a company's function team sits" for one function in depth, "Map a company's sites and new locations" for all sites and announced openings across up to three companies, "What peers run from their centres" to compare several peers, and "Is a company moving work offshore?" for the shift over time. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader, Staffing & RPO Firms | Everyone | 4–6 min | Company workforce, Talent flow, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | woodgrovebank.com |
| `[Country]` | Optional: India |
| `[Functions]` | Optional: IT, Finance & Accounting, Customer Support & Service |
| `[Context]` | Optional: we are sizing our own centre in Hyderabad |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. woodgrovebank.com]
- Country (optional): [one country to focus on, e.g. India; default: all countries]
- Functions (optional): [up to 3 of R&D, IT, Finance & Accounting, Human Resources, Procurement, Customer Support & Service, Supply Chain, Sales & Marketing, Legal; default: IT, Finance & Accounting, Customer Support & Service]
- Context (optional): [e.g. "we are sizing our own centre in Hyderabad"]

STEPS (about 10 lookups)
1. Find the company by website. Check the name returned is the company I meant; if it is a subsidiary, another organisation or a loose match, retry once by name, show both and ask me.
2. Profile: reported headcount, headquarters and industry.
3. Sites, one lookup per function: the top 25 sites for that function with Draup-tracked workforce, job postings in the last 12 months and site tag (headquarters, capability centre, new site). A function that returns nothing has no tracked sites: say so, don't show zero.
4. Build the centre list: sites tagged capability centre (in my Country, if given). If none is tagged, use sites outside the headquarters country with tracked workforce in at least one function and label them "untagged offshore site". One row per metro.
5. Hiring and exits by site: the company's talent flow by metro (in my Country, if given), top 10 by hires, with exits and net.
6. What work is done: for the 2 largest centres, pull the company's job postings there by type of work, top 8, last 12 months.
7. Read each centre, first match wins (editable defaults): "Winding down" = exits at least 3 times hires and 50+ exits; "Growing" = net gain of 20+ moves and hires at least 1.3 times exits; "New" = tagged new site, or postings but no tracked workforce; "Steady" = the rest.

OUTPUT
- Bottom line: 2 sentences: where this company's centres are, what they do, and whether they are growing.
- Recommended next step: who does what, by when, and the number behind it.
- "Centres" table: Metro (country) | Tag | Tracked workforce by function | Hires / exits (flow window) | Read. Largest first, up to 10.
- "Functions by site" table: Function | Top 3 centres with tracked workforce | Postings there (12 months) | Largest non-centre site.
- "Work done there": one line per centre: top 5 types of work with posting counts.
- Gaps: site figures are Draup-tracked, not official headcount, and often undercount; functions I did not ask for are not shown; no cost, lease or legal-entity data; postings show hiring intent, not current work.
- Detail: all sites per function; centres left out; flow for metros 6–10.

RULES
- Say in the first table's caption that site figures are Draup-tracked people, not official headcount.
- Never add function figures into a site total, and never divide a site figure by reported headcount.
- Work type comes from postings: write "appears to", and call under 50 postings at a centre "light evidence" (editable default).
- A subsidiary such as a technology or services arm may hold a country's people: if the profile or flow hints at one, name it and offer to run it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks. Site figures are Draup-tracked site workforce, not official headcount; never compare the two. Company job postings carry no pay; they cover about the last 12 months.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group don't count; flag large one-way flows as likely transfers, divestitures or layoff waves. No percentages on fewer than 30 moves.
- Label every location figure city or country.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
From Draup, profile [Company]'s capability centres (optionally in [Country]): the metros tagged as centres, Draup-tracked workforce there for [Functions], job postings in the last 12 months, hires and exits by site over the latest talent-flow window, and the types of work its postings at the two largest centres point to. Say clearly that site figures are Draup-tracked, not official headcount.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same profile for [Second company] and line the two companies' centres up by metro.
```

```text
For the largest centre, show the 10 job titles posted most in the last 12 months.
```

```text
Where do people leaving the [Metro] centre go? List the top 10 destination companies with counts.
```

```text
Rerun with Functions set to R&D, Human Resources and Procurement to see the rest of the footprint.
```

## Tips for better results

- Pick the functions that match the company: add R&D for product and engineering companies, and Customer Support & Service for banks, insurers and telecoms.
- Treat tracked workforce as a floor and a way to rank sites, not as headcount; pair it with hires and postings before quoting it.
- If a centre runs as a separately named subsidiary, run that subsidiary's website too; its people may sit there.

## Related prompts

- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [What peers run from their centres](../../prompts/04-location-strategy/peer-centre-scope.md): For up to 3 peers with a centre in one city: the people Draup tracks there, what functions and work types they hire for there, a scope label per peer and which of your planned functions are already proven locally.
- [Is a company moving work offshore?](../../prompts/13-company-workforce/offshore-shift.md): Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
