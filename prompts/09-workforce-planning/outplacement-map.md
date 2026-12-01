[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where can our affected staff find work?

> **An outplacement map for up to 4 roles being cut in up to 2 cities: how many openings exist for each role now and whether demand is rising or falling, the in-house employers hiring it, adjacent roles worth pointing people to, and the local base-pay range, with a Tight/Workable/Absorbable outlook per role and city.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Roles are being cut or a site is closing and HR needs an external job-market picture for the people affected: for outplacement providers, consultation packs or exit support. Use "Redeployment memo for roles at risk" to make the case for moving people internally first, and "Grow, hold or reshape our roles" to decide which roles shrink in the first place. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Hiring demand, Roles & skills, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Affected roles and people]` | Customer Service Representative: Dallas 120, Phoenix 40; Accounts Payable Administrator: Dallas 25 |
| `[Cities]` | Dallas, Phoenix |
| `[Our company]` | Optional: contosoretail.com |
| `[Context]` | Optional: exits end of March; many bilingual staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my outplacement analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Affected roles and people: [up to 4 roles with headcount per city, e.g. "Customer Service Representative: Dallas 120, Phoenix 40; Accounts Payable Administrator: Dallas 25"]
- Cities: [up to 2, e.g. Dallas, Phoenix]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "exits end of March; many bilingual staff"]

STEPS
1. Resolve each role, city and my company (nearest specific role if needed; doubtful company match: ask me). First pass: the 4 pairs with most affected people.
2. Per pair, monthly postings, last 24 full months: latest 6 months (current openings); latest 12 vs previous 12 (trend, %). Either 12-month window under 30 postings: trend "thin".
3. Per pair, the top 20 employers posting for the role in the city, latest 6 months. Drop job boards and my company, merge duplicates and same-group units, list staffing firms separately as temporary routes, flag out-of-place employers "check postings", and keep the top 8 in-house.
4. Adjacent roles, only for roles with a pair not Absorbable (step 6): up to 3 of Draup's peer roles at the same level (no Manager, Director, Head or Vice President titles unless the affected role is one).
5. Per city with adjacent roles, one lookup for affected and adjacent roles together: hiring difficulty with drivers (higher = good for job seekers); then one for base pay.
6. Outlook per pair, first match wins (editable defaults):
   a. No postings in the latest 6 months → Thin: lead with adjacent roles.
   b. Affected people 10%+ of current openings, or trend below −20% → Tight.
   c. 3–10%, or trend −5% to −20% → Workable with support.
   d. Otherwise → Absorbable. No trend or thin trend: judge on the share, marked "trend unknown".
7. Adjacent role, first match wins: pay missing, placeholder or indicative → "pay not checked"; no city difficulty score for either role → "difficulty not checked" (never compare country with city scores); difficulty at least the affected role's (within 0.3 = equal) and median pay 90–130% of its → "Promote"; same but over 130% → "Promote (step up)", a different job; else "Fallback".

OUTPUT
- Bottom line: 2 sentences: people facing Tight or Thin markets; the best route.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Outlook": Role | City | Affected | Openings (latest 6 months) | Trend (12 months) | Outlook.
- "Where to look": City | Role | Top 5 in-house employers (postings, latest 6 months) | Promote roles.
- Gaps: Draup shows openings, not who will hire your people; check licences, skills and commute.
- Detail: Adjacent role | Difficulty (0–10, band) | Median base pay vs affected role | Verdict; staffing routes.

RULES
- Openings include agency postings: the share is a pressure gauge, not a placement forecast.
- Work from role and city headcounts; never name individual employees.
- Employer lists are leads, never promises of hiring.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Postings: also leave out aggregators, and separate IT-services firms from in-house employers.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low confidence or a 10th percentile equal to the 90th means a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Affected roles and people] in [Cities]: openings in the last 6 months and the 12-month trend, in-house employers hiring now, adjacent roles worth pointing people to, local base pay, and a Tight/Workable/Absorbable outlook per role and city.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For [Adjacent role] in [City], list the top 10 in-house employers posting in the latest 6 months.
```

```text
Run the same check for [Third city], where some staff could relocate.
```

```text
Write a one-page job-search guide for affected staff with the employers, adjacent roles and pay ranges. Check your Draup licence before publishing Draup data externally.
```

```text
Build the learning plan from [Affected role] to the best Promote role, as in "Reskilling path between two roles".
```

## Tips for better results

- Share the employer list with your outplacement provider early: openings from the last 6 months turn over quickly, so refresh it before each exit wave.
- Adjacent roles that pay about the same and are harder to hire for are often the fastest landings; employers there are already competing for people.
- Run "Redeployment memo for roles at risk" alongside this: leaders usually want to see the internal options before the external ones.

## Related prompts

- [Grow, hold or reshape our roles](../../prompts/09-workforce-planning/grow-hold-reshape.md): A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's automation label and base pay, with what to do about each role's backfills next year.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
