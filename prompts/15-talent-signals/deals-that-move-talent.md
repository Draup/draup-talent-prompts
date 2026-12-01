[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Deals that move talent in my market

> **Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly, or when a big deal hits your sector. Use "Talent risk after a rival's acquisition" instead for a deep, before-and-after look at one deal that closed at least 6 months ago. | CHRO & HR Leadership, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | News signals, Business context, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry or watch-list]` | Life Sciences, or southridgebio.com, tailspinbio.com, relebio.com |
| `[Window]` | Optional: last 90 days |
| `[Talent we want]` | Optional: clinical development and medical affairs |
| `[Context]` | Optional: we are Northwind Health, a mid-size specialty pharma |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry or watch-list: [an industry, e.g. Life Sciences, or up to 5 company websites, e.g. southridgebio.com, tailspinbio.com, relebio.com]
- Window (optional): [default the last 90 days; up to 365]
- Talent we want (optional): [e.g. clinical development and medical affairs]
- Context (optional): [e.g. "we are Northwind Health, a mid-size specialty pharma"]

STEPS
1. Resolve the industry, or find each watch-list company by website (parent; if the name returned differs, retry by name).
2. Find deals: search Draup news for mergers and acquisitions in the window, filtered to the industry or to the watch-list companies (up to 20 items). For a watch-list, also pull the first 3 companies' acquisitions from the last year in Draup's deals table (date, target, intent, size; may include unclosed deals).
3. Clean to one row per deal: merge outlets; drop roundups, adviser and law-firm stories, investor commentary, licensing or research partnerships filed as deals, property, financing and asset-only deals (e.g. sale-leasebacks, land, spectrum), mergers of a company's own subsidiaries (list as "internal reorganisation"), and old deals re-reported. Note the status: announced, pending approval or completed.
4. Find each target's Draup company profile and check it is the company in the story (business, headquarters); if not, write "target not in Draup" and use none of its figures. Rank deals by target size (reported headcount), then by deal value as reported. Keep the top 6.
5. For the top 3 targets with a matching profile: reported headcount, headquarters, and its top 3 functions in postings with the last 3 complete months vs the 3 before.
6. Type each deal and read the talent effect:
   - Capability buy (smaller specialist target): key people are retention-sensitive; recruiting window opens as integration starts. An acqui-hire (whole team hired) opens a window when retention terms end.
   - Scale or consolidation (overlapping businesses): duplicated roles are at risk, often 6–18 months after close.
   - Private-equity take-private: cost focus; watch support functions.
   - Divestiture or spin-off: a new employer brand and uncertainty.
   Then give our likely recruiting window and the retention risk if the buyer is a talent competitor.

OUTPUT
- Bottom line: 2 sentences: which deal matters most for our talent and why.
- Recommended next step: one action with an owner and a date (e.g. "TA lead builds a pipeline of the target's medical affairs staff before integration") and the figure that justifies it.
- "Deals with talent impact": Date | Buyer → Target | Size, as reported | Target headcount (reported) | Type and status. Up to 6.
- "Talent read": Target | Postings, last 3 months vs previous 3 | Main functions hiring | Window for us | Risk. Top 3.
- Gaps: Draup can't show retention bonuses, integration plans or which teams will be cut; announced deals can fail.
- Detail: all deals found, internal reorganisations, dropped items by reason; window.

RULES
- Windows are directional, editable defaults; never present them as dates.
- Deal values are as reported, in the currency reported; leave missing sizes blank.
- Mark announced-only deals in every row.
- Never name advisers, executives or other people from articles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and industry to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Aug–Oct vs May–Jul 2026"; "deal value, USD, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup scan of deals in [Industry or watch-list], last [90] days: ranked by talent impact, with acquired company size and hiring trend, deal type, recruiting window and retention risk for [Talent we want].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
In 6 months, run "Talent risk after a rival's acquisition" on the biggest deal here to see whether people are leaving.
```

```text
Which job titles does the top target post most, and where?
```

```text
Add the buyers to next Monday's "Weekly talent sweep of my competitors".
```

```text
Write a short briefing for our CHRO on the top deal and our recruiting window. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Industry-wide scans surface many small deals; a watch-list of your talent competitors and target companies gives a tighter, more useful list.
- The acquired company's hiring often keeps going until integration starts; a sudden drop in its postings can be the first visible sign.
- Watch for deals among your own talent competitors as well as targets: consolidation can unsettle their staff and open a recruiting window.
- Draup sometimes links a deal story to a different company with a similar name; the profile check in the steps catches it, so trust "target not in Draup" over a mismatched figure.

## Related prompts

- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Talent risk after a rival's acquisition](../../prompts/05-talent-competitors/acquisition-talent.md): For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- [A company's acquisitions and talent impact](../../prompts/13-company-workforce/acquisitions.md): Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
