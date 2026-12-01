[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where we lose people, site by site

> **Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| For a multi-site retention review, when you need to know which of your own sites loses people fastest and to whom. Use "Rank our teams by attrition pressure" to rank teams rather than sites, "Who we lose to and hire from" for the company-wide list, "Which cities a rival is growing in" for a rival's sites, and "Grow or shrink each of our sites" for a footprint decision. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership, Location Strategy & GCC | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Sites]` | Optional: Bengaluru, Hyderabad, Dallas |
| `[Job families]` | Optional: Software Developers |
| `[Context]` | Optional: site leaders say attrition is worst in Hyderabad |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Sites (optional): [up to 5 metros, e.g. Bengaluru, Hyderabad, Dallas; default: our 5 metros with the most exits]
- Job families (optional): [1–2, e.g. Software Developers; default: all]
- Context (optional): [e.g. "site leaders say attrition is worst in Hyderabad"]

STEPS
1. Find our company by website; if the match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve named sites to Draup's metro names.
2. Latest tracked 12 months, with my family filter: our total exits and attrition rate (the company baseline). Reported headcount; coverage = (unfiltered exits ÷ unfiltered rate × 100) ÷ reported headcount.
3. Our top 10 metros by exits, same window and filter, with hires and net. Keep the sites I named, or the top 5 by exits. Say what share of our total exits the top 10 metros hold.
4. For each kept site (first pass 5): its exits and attrition rate with the same filter; ratio = site rate ÷ company baseline.
5. Top 2 sites by ratio (ties: more exits first; offer the rest): the top 8 destinations by exits at that site. Move our parent, subsidiaries and own-brand rows to "internal"; drop "Self Employed", unnamed rows and universities. Flag a one-way flow of hundreds (almost none back) as a possible transfer or divestiture and ask me before ranking it. Note the top destination's share of site exits.
6. Call each site, first match wins (editable defaults): "Too thin" under 30 site exits (counts only, ranked last); "Hot spot" at a ratio of 1.25+, or 1.1+ with one destination taking 20%+ of site exits; "Watch" at 1.1+, or one destination taking 20%+; else "Normal". A site with no rate is "unknown": keep it, never rank it first.

OUTPUT
- Bottom line: 2 sentences: which site loses people fastest against our company rate, who takes them, and what it means for site retention.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Attrition by site": Site | Exits, hires (net) | Rate (ratio) | Top destination (share) | Call. Sorted by call, then ratio.
- "Who takes our people at [top site]": Company | Exits to them | Hires from them | Net. Top 5.
- Gaps: Draup can't see exit reasons, regretted leavers or transfers between our sites; check site exit interviews.
- Detail: window, filter, baseline, located share, coverage, rows removed, sites not checked.

RULES
- Compare a site's rate with the company rate only; never divide a site's exits by whole-company headcount.
- A site with high exits and strong net hiring may be scaling with first-year churn: say so beside its call rather than calling it a retention failure.
- If every kept site is "Too thin", drop the family filter once and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every site, job family and company came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people Draup tracks ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank our sites at [Our company] (optional [Sites], [Job families]) by attrition rate against our company rate from Draup talent flow, with the top destinations at the two hottest sites and a Hot spot / Watch / Normal call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Head-to-head with one rival" for the company taking the biggest share of exits at our top site.
```

```text
Repeat this for Software Developers only and tell me which site's call changes.
```

```text
For the site under most pressure, split its exits by experience bands of 0–4, 5–10 and 11+ years.
```

```text
Run "Which rivals are growing in our city" for our top site to see who is expanding there.
```

```text
Turn the site table into a one-page brief for site leaders, with one action per site. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Site figures count only moves with a recorded location, so they usually add up to less than the company total; compare rates between sites, not raw counts.
- A site that is hiring fast often shows high exits too, because new joiners churn in their first year; check net hiring before calling it a retention problem.
- The companies taking your people often differ from site to site; a local rival can matter more at one site than the big names do company-wide.
- Run it each quarter with the same sites so the calls can be compared over time.

## Related prompts

- [Rank our teams by attrition pressure](../../prompts/05-talent-competitors/team-attrition-pressure.md): Your 3–5 teams ranked by external pull: each team's exits and attrition rate against your local or company-wide baseline, the company taking the biggest share of its leavers, whether the market for its main role is heating up, and a High / Elevated / Normal pressure call.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Grow or shrink each of our sites](../../prompts/04-location-strategy/grow-or-shrink.md): A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.
- [Supply risk at our existing sites](../../prompts/01-talent-supply/site-risk.md): A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
