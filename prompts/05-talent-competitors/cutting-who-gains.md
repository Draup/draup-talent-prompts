[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which rivals are cutting, and who gains

> **One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| As a monthly sweep of your watch-list when you want one answer to "where should we recruit this month?". Use "Where a rival's leavers go" to go deep on one rival, "Is a rival growing or shrinking?" for one rival's month-by-month trend, "Layoff tracker for an industry or region" when you only need the headlines, and "Talent affected by recent layoffs" to size the people affected by one cut. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 4–6 min | Talent flow, Company workforce, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rivals]` | adatumhealth.org, alpineskihealth.org, southridgehealth.org |
| `[Our company]` | northwindhealth.com |
| `[Job family]` | Optional: Business Intelligence & Analytics |
| `[News window]` | Optional: last 90 days |
| `[Context]` | Optional: we have 25 open claims and analytics roles |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites, e.g. adatumhealth.org, alpineskihealth.org, southridgehealth.org — skip if you saved talent competitors]
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Business Intelligence & Analytics; default: all]
- News window (optional): [default: last 90 days; up to 365]
- Context (optional): [e.g. "we have 25 open claims and analytics roles"]

STEPS
1. Find each company by website and use Draup's exact names.
2. Pull news for all rivals in one search: layoffs, restructuring, closures and market exits in the news window. Keep items where a rival is the actor and jobs are affected; set aside plan, product or customer cuts that mention no jobs. Note dates and as-reported job numbers.
3. For each rival, with my family filter: its total exits for the default window, then its top 12 destinations by exits.
4. Clean each list: drop the rival's parent and subsidiaries, "Self Employed" and unnamed rows; flag a recently spun-off former unit. Keep one-way flows in: a rival cutting jobs loses people one way; label a flow of hundreds "possible acquisition or transfer, unconfirmed".
5. Find our row in each list; if missing, pull the rival's flow narrowed to our exact Draup name in quotes and read only our row. Record their exits to us, our moves to them, our share and rank.
6. Name each rival's top taker (largest external destination) and say whether it "out-recruits us": at least twice our number and 30 or more (editable default).
7. Rank the rivals, first match wins (editable defaults): "Too thin" if the rival has under 100 exits; "Recruit now" if step 2 kept a job-cut item; "Win back share" if a company out-recruits us; else "Watch". Within a group, order by total exits.

OUTPUT
- Bottom line: 2 sentences: where to recruit this month and who is beating us to that talent.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Where to recruit now": Rival | Verdict | Job-cut news (date, as-reported number) | Our share and rank of its exits | Top taker (exits).
- "Who gains from each rival": Rival | Top 3 destinations (exits) | Us: their exits to us / our moves to them.
- Gaps: recent cuts won't show in talent flow yet; Draup can't see who is open to a move. Check your applicant data.
- Detail: windows; filter; total exits per rival; flows labelled or flagged, news set aside, and why.

RULES
- Flag every news item dated after the flow window: its effect is not in the flow yet.
- Give our share as a percentage only when the rival's total exits are 30 or more.
- Never present a plan, product or member cut as a job cut.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. No location filter: it keeps only moves with a recorded location. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which of [Rivals] are cutting jobs (news, last 90 days), where have their leavers gone in Draup talent flow, what is our share and rank, and who out-recruits us? One ranked list of where to recruit now.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top-ranked rival, run "Where a rival's leavers go" with the job-family filter.
```

```text
Add two more rivals from my watch-list and rerank.
```

```text
For each company that out-recruits us, show who else it hires from besides these rivals.
```

```text
Draft a three-bullet brief for hiring managers on which rival to recruit from this month and why. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same day each month so the ranking changes reflect the market, not the window.
- Counts come from each rival's side of the flow; your own view of the same pair can differ slightly, so quote one side consistently.
- Companies that out-recruit you for a rival's people are your real competition for that talent; compare your offer and pitch with theirs.
- Staffing and search firms can use this to pick which rival's talent to pitch to clients this month.

## Related prompts

- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
