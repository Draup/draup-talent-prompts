[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent news on one company

> **A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you pitch candidates from or to a company (or your own employer before a hiring push, to see what candidates are reading), brief a hiring manager about a rival, or prepare for an executive interview. Use "Weekly talent sweep of my competitors" to scan several companies at once, and "Recruit from one target company" for a full sourcing plan. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | wingtipservices.com |
| `[Window]` | Optional: last 90 days |
| `[Focus]` | Optional: engineering talent in Hyderabad |
| `[Context]` | Optional: we are recruiting senior delivery managers from IT services firms |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. wingtipservices.com]
- Window (optional): [default the last 90 days; up to 365]
- Focus (optional): [a function, skill or city, e.g. engineering talent in Hyderabad]
- Context (optional): [e.g. "we are recruiting senior delivery managers from IT services firms"]

STEPS
1. Find the company by website, pick the parent (not a subsidiary, brand or sister company) and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Say which name was used.
2. Pull the company's trending news (up to 10 items from the last 90 days) and run one talent-news search for the window: layoffs, centre setups and expansions, leadership changes, mergers and acquisitions (up to 20 items; if all 20 come back, say older items may be missing).
3. Clean: keep items where the company is the actor and appears in the headline or highlights. Drop roundups naming many firms, charity programmes, rankings and awards, stock commentary, former executives' opinions, stories about another company filed under this one, and earlier-year figures presented as new. Merge the same story from several outlets. Flag sister companies, joint ventures and separately listed units.
4. Sort kept items into: Hiring and growth (hiring targets, campus plans, new or expanded sites); Cuts and restructuring; Leadership (level + function + direction: hired, promoted or left; not board seats; never names); Deals; Workforce policy (skills shifts, visas, return to office, pay) if any. If I gave a Focus, put items that touch it first and mark the rest "outside Focus".
5. Pull the company's monthly job postings for the last 12 months, complete months only (in the Focus city if given), and compare the latest complete month with their average.

OUTPUT
- Bottom line: 2 sentences: what is changing at this company and what it means for recruiting from it or competing with it.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter leads outreach to its delivery managers this month") and the item that justifies it.
- "What changed": Date captured | Type | What happened (figures as reported) | Talent implication. Up to 8, Focus items first.
- "Hiring pace": one line: latest complete month's postings vs the monthly average, with the months; under 30 a month, counts only.
- "Talking points": 3 bullets for a candidate conversation or a leadership update, each fact → implication.
- Gaps: news covers announced moves only; ask candidates about morale, pay and unannounced team changes.
- Detail: dropped items by reason (counts); window; trending items kept.

RULES
- Company-reported headcount, attrition and hiring targets quoted in news are "as reported by the company", not Draup measurements.
- Show multi-year targets with their year.
- A hiring target paired with cuts in another area is a skills shift, not a contradiction: say which skills are rising and which falling.
- An item based only on anonymous forum or social-media posts is "unverified": label it, keep it out of the bottom line, and show any company denial beside it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "seats, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Leadership news is reported as counts by level, function and direction only. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Company job postings carry no pay and are not headcount.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup 90-day talent news digest for [Company] (focus: [Focus]): hiring plans, new sites, cuts, leadership changes (counts only) and deals, noise removed, against its current hiring pace, plus three talking points.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Turn a news item into actions" on the most important item for our hiring.
```

```text
Now do the same digest for its two closest rivals and compare the hiring signals side by side.
```

```text
Draft a 90-word outreach message to engineers at this company that uses the talking points without mentioning layoffs. Check your Draup licence before publishing Draup data externally.
```

```text
Which job titles is this company posting most in the Focus city over the last 90 days?
```

## Tips for better results

- Large companies generate a lot of noise (rankings, charity, stock notes); expect half the raw items to be dropped, and check the Detail section if something you expected is missing.
- Add a Focus city or function to bring the items that matter for your search to the top.
- In candidate conversations, lead with growth and scope rather than with a company's cuts; candidates often know more about their employer's news than you do.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Turn a news item into actions](../../prompts/15-talent-signals/signal-to-action.md): For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [News that could hurt our employer brand](../../prompts/10-employer-brand/news.md): A 90-day read of layoffs, restructuring, centre openings, hiring plans and HR leadership news about you and up to two talent rivals, with the stories candidates are most likely to raise and an honest recruiter answer for each.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
