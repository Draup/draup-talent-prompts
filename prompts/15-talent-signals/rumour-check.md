[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is this layoff rumour real?

> **For one layoff claim from a forum, a social post or the grapevine: a Confirmed, Partly confirmed, Disputed or Unverified verdict from Draup news and any company statement, the company's hiring trend in that team and place, and what would settle it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A forum post, social claim or candidate rumour about cuts at a rival lands and someone asks whether to act. Use "Turn a news item into actions" instead once the news is confirmed, and "Talent news on one company" for the full 90-day picture of the company. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Claim]` | Anonymous post claims cuts in a rival's platform engineering teams |
| `[Company]` | contosocloud.com |
| `[Function or team]` | Optional: ER&D |
| `[Place]` | Optional: Seattle |
| `[Window]` | Optional: last 30 days |
| `[Context]` | Optional: we hire platform engineers in Seattle |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence fact-checker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Claim: [paste it, e.g. "Anonymous post claims cuts in a rival's platform engineering teams"]
- Company: [website, e.g. contosocloud.com]
- Function or team (optional): [e.g. ER&D (engineering and research), Sales & Marketing; default all]
- Place (optional): [a metro or country, e.g. Seattle; default all locations]
- Window (optional): [default the last 30 days, as rumours are recent; up to 365]
- Context (optional): [e.g. "we hire platform engineers in Seattle"]

STEPS
1. Find the company by website and pick the parent; if the name returned is not the company I meant, retry once by name. Resolve Function and Place; if the team isn't a Draup function, use all functions and say so.
2. Search Draup news for the company's layoff news over the Window, with a search question restating the claim (company, team, place, timing). If nothing relevant returns, search once more over 90 days for the company's job cuts.
3. Drop multi-company roundups (keep named moves as leads). Sort every relevant item by source type: (a) the original claim (anonymous forum or social post); (b) outlets repeating the claim; (c) outlets citing their own sources or internal documents; (d) a company statement (confirmation, denial or clarification); (e) an official filing (layoff notice, redundancy consultation, regulator filing). Note each one's size, teams, places and timing.
4. List confirmed related moves at the company in the last 90 days (announced cuts, exit programmes, closures).
5. Pull the company's monthly job postings for the last 12 months in Function and Place, complete months only. Compare the last 3 complete months with the 3 before (falling = −15% or less, editable default). If the earlier 3 months include a month above average plus one standard deviation, call a fall "back to normal".
6. Verdict, first match wins:
   - Confirmed: a company statement or official filing matches the claim's scope.
   - Partly confirmed: the company confirms a smaller or different action (fewer roles, another team).
   - Disputed: the company denies it, or an outlet citing its own sources contradicts it, and nothing confirms it.
   - Unverified: only (a) and (b) sources, or no trace of the claim in Draup news (say so).
   Postings are context: they never upgrade a verdict.

OUTPUT
- Bottom line: 2 sentences: the verdict and whether to act on it now.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead prepares a talent community; recheck in two weeks") and the source behind it.
- "Evidence": Date captured | Source type | What it says (as reported) | Supports or contradicts. Up to 8, strongest first.
- "Context": confirmed related moves; postings in Function and Place, last 3 complete months vs the 3 before.
- "What would settle it": 2–3 signals to watch (e.g. an official layoff notice, a company statement, a posting drop) and when to recheck.
- Gaps: Draup can't see internal plans or private forums.
- Detail: dropped items by reason; windows; monthly counts.

RULES
- Never present an Unverified or Disputed claim as fact; quote its size as "claimed".
- On Unverified or Disputed, prepare (talent community, saved searches) but don't launch outreach that mentions cuts.
- Never name the poster, journalists or employees.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve the company, place and function to Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "roles, claimed"; "job postings, Aug–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (30 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check this layoff claim with Draup: [Claim] at [Company]. Sort the evidence by source, check for a company statement and the hiring trend in [Function or team] in [Place], give a verdict and what would settle it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Recheck this claim in two weeks and tell me whether the verdict changed.
```

```text
If it is confirmed, run "Turn a news item into actions" for our engineering roles in the same city.
```

```text
Check the other unverified items from this week's "Weekly talent sweep of my competitors" the same way.
```

```text
Draft a two-line note for hiring managers on what we know and don't know. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Anonymous posts often mix a real programme (an exit offer, a small cut) with an exaggerated size; the Partly confirmed verdict exists for exactly that.
- Official layoff notices often lag the first rumour by weeks; a recheck date is more useful than a guess.
- If the rival's postings in the rumoured team are holding steady, that is a good reason to wait before planning a campaign.

## Related prompts

- [Turn a news item into actions](../../prompts/15-talent-signals/signal-to-action.md): For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
