[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Turn a news item into actions

> **For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The day a headline lands that could help or hurt your hiring. Use "Is this layoff rumour real?" first when the item is a forum or social post, "Talent affected by recent layoffs" when you start from a role and want every recent cut, and "Talent news on one company" for the full picture before deciding what to act on. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 4–6 min | News signals, Talent pool profiles, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[News item]` | AstraZeneca cuts US commercial roles in respiratory and immunology |
| `[Our roles]` | pharmaceutical sales representative, sales specialist, key account manager |
| `[Place (optional)]` | United States of America |
| `[Our position (optional)]` | we recruit from them |
| `[Context (optional)]` | we are Northwind Health, hiring 40 field sales staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- News item: [paste the headline, e.g. "AstraZeneca cuts US commercial roles in respiratory and immunology"]
- Our roles: [up to 3 roles, written as the job titles people hold, with variants, e.g. pharmaceutical sales representative, sales specialist, key account manager]
- Place (optional): [default the place named in the news]
- Our position (optional): [we recruit from them / we compete with them / both; default both]
- Context (optional): [e.g. "we are Northwind Health, hiring 40 field sales staff"]

STEPS
1. Identify the company (by website or name; pick the parent and check the name returned is the company in the news), the event type and the place.
2. Confirm the item: search Draup news for the company and event type over the last 90 days (up to 365 if older). Report Confirmed, Confirmed with different numbers (show the range) or Not found (carry on, labelling the plan "unverified"). Note timing, functions, sites and any reassignments.
3. Classify: Talent release (layoff, closure, restructuring), Talent competition (new site, hiring plan, funding), Leadership change, or Deal.
4. Size the talent at stake, as counts only:
   - Release: people currently holding Our roles' titles at the company in Place (Draup's talent-pool profiles; total only, no gender split) and the top 5 metros where they sit.
   - Competition: the company's monthly postings in Place (last 12 complete months) and top 8 posting titles, marking overlaps with Our roles.
   - Leadership or Deal: the posting trend in the affected function.
5. Hiring context: the company's postings by function; compare the last 3 complete months with the 3 before for the affected function; say if a spike in the earlier 3 months (above average plus one standard deviation) inflates the fall.
6. Build a 30-day plan of 3–5 actions, each with an owner, a timing and the number behind it. Release: targeted outreach and a talent community timed to the phases. Competition: retention and pay checks for exposed teams, faster offers. Leadership: watch for a strategy reset. Deal: plan for a recruiting window after close.

OUTPUT
- Bottom line: 2 sentences: the event and whether it is an opportunity or a threat for our hiring.
- Recommended next step: one action with an owner and a date, and the number that justifies it.
- "Signal check": Status | Event | Numbers, as reported | Timing | Sources.
- "Talent at stake": Measure | Figure | Window and unit.
- "30-day plan": Action | Owner | When | Why (data point).
- Gaps: Draup can't show who is affected or when people leave; profile counts are current staff, not those affected.
- Detail: top metros, posting titles, function trend.

RULES
- A figure from one outlet that is far above the others is "single source, unconfirmed" and stays out of the bottom line.
- Use respectful wording ("affected employees"); lead outreach with the opportunity.
- Under 30 matching profiles at the company in Place, say the pool is thin (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, title, company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Turn this news into actions with Draup: [News item]. Confirm it, classify it, size the talent at stake for [Our roles] in [Place] (counts only), check the company's hiring in that function, and give a dated 30-day plan with owners.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a 90-word outreach message for affected employees that leads with our opportunity and never mentions the layoff. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Pay range for one role and city" for our main role in the top metro so the offer is ready.
```

```text
Add the company to my watch-list and include it in next Monday's "Weekly talent sweep of my competitors".
```

```text
What other companies employ people with these titles in the same metros?
```

## Tips for better results

- Paste the headline exactly; the confirmation step will tell you if Draup's sources carry different numbers.
- Give job titles people actually hold (several variants help); the talent count is only as good as the titles you give.
- Rival openings are threats as much as layoffs are opportunities: a new centre in your city often shows up in your attrition a few months later.

## Related prompts

- [Is this layoff rumour real?](../../prompts/15-talent-signals/rumour-check.md): For one layoff claim from a forum, a social post or the grapevine: a Confirmed, Partly confirmed, Disputed or Unverified verdict from Draup news and any company statement, the company's hiring trend in that team and place, and what would settle it.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.
- [A rival is opening near our site](../../prompts/05-talent-competitors/rival-opening-near-us.md): A High / Elevated / Low exposure call for one of your sites when a rival opens or grows nearby: the announcement checked, the rival's local hiring trend, your site's attrition, your job moves with that rival and a stay-plan trigger.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `get_signal_news_v3`, `recruitment_visualize_gender`, `visualize_locations`, `accounts_hiring_timeline_v3`, `talent_demand_visualize_job_title_v3`, `accounts_hiring_demand_category_v3`

Status: **tested live**. Prompt id: `signals-signal-to-action`.

</details>

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
