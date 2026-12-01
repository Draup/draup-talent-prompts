[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# A rival is opening near our site

> **A High / Elevated / Low exposure call for one of your sites when a rival opens or grows nearby: the announcement checked, the rival's local hiring trend, your site's attrition, your job moves with that rival and a stay-plan trigger.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The week a rival announces a new or bigger site in a metro where you employ people, or when its local hiring jumps. Use "Turn a news item into actions" for any headline and a 30-day plan, "Is a rival targeting our team?" when people from one team are already leaving for it, and "Which rivals are growing in our city" to compare every rival growing in that metro. | HR Business Partner, Talent Acquisition Leader, Location Strategy & GCC | In-house HR & TA | 4–6 min | News signals, Talent flow, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival]` | northwindsoftware.com |
| `[Our site]` | Bengaluru |
| `[Our company]` | fabrikam.com |
| `[Headline]` | Optional: Rival opens a 2,000-seat engineering centre in Bengaluru |
| `[Job families]` | Optional: Software Developers |
| `[News window]` | Optional: last 180 days |
| `[Context]` | Optional: our site has 1,200 engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my site talent-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. northwindsoftware.com]
- Our site: [metro, e.g. Bengaluru]
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Headline (optional): [paste it, e.g. "Rival opens a 2,000-seat engineering centre in Bengaluru"]
- Job families (optional): [1–2 at our site, e.g. Software Developers; default: all]
- News window (optional): [default: last 180 days, up to 365, as centres are announced months before hiring]
- Context (optional): [e.g. "our site has 1,200 engineers"]

STEPS
1. Find both companies by website; if a match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve the site to Draup's metro name.
2. News for the rival in the news window: centre setups and expansions. Keep items where the rival itself opens or grows a staffed office or centre in our metro; read the text, as location tags can be wrong. Drop partner facilities, unstaffed data centres, university labs and "considering" stories. Note the date, stated seats or hires (as reported) and functions. Nothing kept: carry on, labelled "no confirmed announcement".
3. The rival's postings in the metro, month by month for the last 13 months, partial months dropped: last 3 complete months vs the 3 before, and vs the same 3 months a year earlier.
4. Our site, latest tracked 12 months, my family filter: exits and attrition rate, beside the company rate; the site's share of our total exits.
5. Our moves with the rival (its exact name in quotes; read its row only), at the site and company-wide: exits to it, hires from it, net.
6. Our site's top 8 destinations by exits (our own units and "Self Employed" out): the rival's rank and share of site exits.
7. Exposure: count three signals: (A) a kept announcement; (B) the rival is in our site's top 3 destinations or takes 10%+ of site exits; (C) its metro postings are up 25%+ on either comparison (editable defaults). First match wins: "Too thin to read the flow" if site exits are under 30 (report A and C only); "High" with 2–3 signals; "Elevated" with 1; else "Low".

OUTPUT
- Bottom line: 2 sentences: how exposed our site is, why, and act now or watch.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Exposure check": Signal | What Draup shows | Window. Rows: announcement, rival postings, our moves with the rival (site, company), its rank among site destinations, site vs company attrition.
- Stay-plan trigger: one line naming the number that should start stay conversations for exposed teams (e.g. 5+ exits to it in a quarter; editable default).
- Gaps: Draup can't see the rival's offers or whom it approaches; check recent resignations at the site.
- Detail: news kept and dropped (why), monthly postings, windows, names used.

RULES
- Announced seats are "as reported", never a hiring forecast.
- Postings show demand in the metro, not whom the rival approaches: never say it is targeting us from postings alone.
- Never divide site exits by whole-company headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every name came back: a missing row means no match or no data, not zero; retry once, else write "Not in Draup".
- Put the window and unit on every number; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Numbers are "as reported"; if sources conflict, say so.
- Compare posting periods from explicit windows. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Metro rows hold only located moves. No percentages on fewer than 30 moves.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Rival] is opening near our [Our site] site: check the announcement, the rival's local postings trend, our site attrition and job moves with it, then give a High / Elevated / Low exposure call and a stay-plan trigger.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Is a rival targeting our team?" for this rival and our biggest team at the site.
```

```text
Show the job titles this rival posted most in our metro in the last 90 days and mark the ones we also hire for.
```

```text
Compare market pay in this metro for our two most exposed roles with what we pay. Base pay only: not bonus, equity or total compensation.
```

```text
Draft a short note for site leadership with the exposure call and the stay-plan trigger. Check your Draup licence before publishing Draup data externally.
```

```text
Re-run this in 90 days and tell me which signals changed.
```

## Tips for better results

- Centres are often announced months before hiring starts; the postings trend tells you when the pull really begins.
- Start stay conversations with the teams whose skills match the rival's postings; they usually feel the pull first.
- A new site often brings in managers who know your people; recheck job moves a quarter after it opens.

## Related prompts

- [Is a rival targeting our team?](../../prompts/05-talent-competitors/targeting-our-team.md): An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.
- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- [Turn a news item into actions](../../prompts/15-talent-signals/signal-to-action.md): For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
