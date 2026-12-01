[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Find all our company's Draup profiles

> **Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Run it once before the talent-competitor prompts if your company is a group with several brands, recently merged or renamed, or if a rival prompt warned that your coverage is under 30%. Use "Match your watch-list to Draup's names" to match roles, places and rival companies, and "Who we lose to and hire from" once you know which profile to use. | Talent Acquisition Leader, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | northwindhealth.com |
| `[Other websites]` | Optional: northwindpharmacy.com |
| `[Brands and former names]` | Optional: Northwind Care; Northwind Medical Group (former name) |
| `[Our headcount]` | Optional: about 20,000 employees, whole group, from our HR system |
| `[Context]` | Optional: we merged with another hospital group in 2024 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics data steward. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our main website, e.g. northwindhealth.com]
- Other websites (optional): [brand or business-unit sites, e.g. northwindpharmacy.com]
- Brands and former names (optional): [e.g. Northwind Care; Northwind Medical Group (former name)]
- Our headcount (optional): [whole group, from our HR system, e.g. about 20,000 employees; used only if Draup has none]
- Context (optional): [e.g. "we merged with another hospital group in 2024"]

STEPS
1. Find the company by each website. A website can land on a brand or one site, not the group: open each match's profile (reported headcount, industry, named parent) and the parent's.
2. Look up each brand and former name by name; loose or suggested near matches go under "to confirm".
3. For the top-level profile, pull its top 15 talent-flow companies by total movement (default window). Rows flagged as subsidiaries are ours; so are unflagged rows with our brand or a former name. Subsidiaries with few moves may fall outside it: say so; keep any found in steps 1–2.
4. For each profile that is ours (largest 6 first, editable default), pull exits and attrition rate for the window. People tracked (average) = exits ÷ attrition rate × 100. With 0 exits or a 0% or missing rate, write "can't calculate: no moves in the window"; never divide.
5. Headcount: Draup's reported group headcount; if none, Our headcount, labelled "your HR figure"; if neither, coverage is "unknown". Coverage per profile = people tracked ÷ that whole-group headcount. Summed coverage is an upper bound (moves between our profiles count twice).
6. Recommend one setup, first match wins (editable defaults): coverage unknown → "Use [profile tracking most people]; coverage unknown" (ask for headcount); parent covers 30%+ → "Use the parent"; another profile covers 30%+ → "Use [it]"; two largest together 30%+ → "Run on both, dropping moves between them"; else "Too thin for talent-flow prompts".

OUTPUT
- Bottom line: 2 sentences: which profile (or pair) to use for talent competitors, and its coverage (or "unknown" plus the figure needed).
- Recommended next step: one action, owner, date and the figure behind it.
- "Our profiles": Profile | How found | Headcount (Draup or your HR figure) | People tracked | Coverage. Largest first.
- "Treat as internal" (names rival prompts count as ours, flagged or not) and "Flag, not attrition" (one-way flows kept out of rival rankings), each with its moves.
- MY DRAUP PROFILES: paste-ready block: profile to use, our exact profile names, internal names, flagged flows, headcount source, date.
- Gaps: Draup can't see legal entities or reporting lines; confirm with HR or finance.
- Detail: rejected matches; exits and attrition rate per profile.

RULES
- A name match whose industry or headquarters differs from ours goes under "to confirm".
- Never add reported headcount across our profiles (the group figure includes them). Your HR figure must be whole-group.
- A one-way flow with any company (30+ moves one way, under a tenth back; editable default) usually means a transfer, joint venture, insourced function, acquisition or layoff wave: list it under "Flag, not attrition" and ask me. Between our own profiles: a reorganisation or re-filed name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, brand and website to Draup's exact name and say which name was used. After a website lookup, check it is the company I meant; if not, retry once by name, show both and ask me.
- Check every website, brand and name came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and unit on every number (e.g. "exits, 12 months to [month]"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ whole-group headcount ("about full" above 100%); warn under 30%. No percentages on fewer than 30 moves.
- Keep to about 420 words, at most 2 tables up front (5 columns, 10 rows). Top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Find every Draup profile that is ours for [Company] and [Brands and former names]: people tracked, coverage against [Our headcount] if Draup has none, one-way flows to flag, and which profile to use in talent-competitor prompts.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun "Hiring and attrition rates vs rivals" using the profile you recommended for our row.
```

```text
Find the profiles for our top rival the same way, so we compare like with like.
```

```text
For every profile under 10% coverage, say whether any talent-competitor prompt should still include it.
```

```text
Turn the "Treat as internal" list into one line I can paste into the Context of any talent-competitor prompt.
```

```text
Our whole-group headcount is [number] from our HR system: finish the coverage check and update the recommendation.
```

## Tips for better results

- Groups often sit on a parent profile that tracks mainly head-office staff, while the operating brand carries most of the workforce; check before trusting a low attrition figure.
- Run it for large rivals too: a rival on a thin parent profile can look smaller or more stable than it is.
- Rerun after a merger, rename or divestiture; an old employer name can stay in people's profiles for a while.
- Save the MY DRAUP PROFILES block with your other saved names so every prompt starts from the same profile.

## Related prompts

- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Check Draup's coverage of your markets](../../prompts/00-start-here/coverage-check.md): A Strong / Usable / Thin rating of Draup's pay, talent size, hiring difficulty and job-posting data for each of your roles in each place, with a fallback for every weak spot.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
