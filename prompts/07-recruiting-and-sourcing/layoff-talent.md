[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Talent affected by recent layoffs

> **Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After a wave of layoff news, or when a role is hard to fill and you want a time-sensitive pool. Use "Layoff tracker for an industry or region" for a monthly view of who is cutting and why, and "Who is hiring this role most" for the demand side of the same market. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | News signals, Industry ecosystem, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Mechanical Engineer |
| `[Place]` | Germany |
| `[Industry (optional)]` | Automotive |
| `[Window (optional)]` | 90 days |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Mechanical Engineer]
- Place: [country or city, e.g. Germany]
- Industry (optional): [e.g. Automotive]
- Window (optional): [default 90 days, maximum 365]

STEPS
1. Resolve Role, Place and Industry; say which names were used. Read every timing against today's date.
2. Layoff news in [Place] over the window (cuts, consultations, exit dates, phases, voluntary schemes); with an Industry, mark which items belong to it rather than filtering on it. Drop items whose tagged company isn't in the headline or highlights. One event = one company's programme: merge outlets and follow-ups, keeping the latest timing fact. Note jobs cut (as reported), functions or sites named, and every stated timing fact.
3. Likely free from, first match wins: Now = exits done, closure or administration, or a stated leave date passed; Within weeks = a stated leave date within 60 days (editable default) or cuts starting now; After consultation = consultation open (its stated end, or "end not stated"); Phased = a voluntary scheme or phases beyond 6 months (show the end year); else Not stated. Use only timing written in the items, never notice periods from memory. Recheck date = stated consultation end or first exit date, else 30 days out (editable default).
4. If Industry is given, pull Draup's list of companies whose workforce shrank in that industry (headcount change %). Keep up to 5 that also appear in the news; if fewer, check at most 2 more decliners for [Role] profiles in [Place] (the list has no location; inside step 5's cap). Flag spin-offs, divestments and defunct firms (no people released).
5. For up to 6 companies (editable default), re-resolve each by website (never reuse the news tag) and count people currently holding [Role] or its common title variants there in [Place] (Draup profiles). Different organisation or fuzzy match? Show both and ask me. No profiles under its exact name? Try its parent or local entity once; still none = "unknown".
6. Priority, first match wins (editable defaults): Low = a voluntary scheme only; High = cuts name [Role]'s function (or, for a city, sites there) and the company is in the top third of this table by role holders; Medium = one of the two (unknown count = not met); Low = neither.

OUTPUT
- Bottom line: 2 sentences: where affected [Role] talent is in [Place], and how much is free now versus later.
- Recommended next step: one action (who, which company's teams, by when) and the data point behind it.
- "Cuts that touch your role" (top 8, Now and Within weeks first): Company | Cut as reported (date), functions, sites | [Role] profiles in [Place] | Likely free from (recheck) | Priority.
- "Watch list": up to 5 shrinking companies with headcount change % and any flag.
- "Approach notes": 2 bullets on timing and tone.
- Gaps: no lists or dates of affected individuals; announced cuts are plans; role-holder counts are current staff, not the number affected.
- Detail: dropped stories; window.

RULES
- A cut is not available talent: phased or voluntary programmes release people slowly, if at all. A global cut mentioning [Place] in passing is "local share not stated".
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place, industry and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words; top results first, then offer to continue.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Shrinking-company lists have no period or location and favour smaller firms; flag defunct or implausible entries.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide one list's count by another's. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Layoff news in [Place] ([Industry]) last 90 days, deduped: jobs cut as reported, functions, likely free from (now, weeks, after consultation, phased) with recheck dates, and how many [Role] people work at each cutting company there. No individuals.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Extend the window to 180 days and add [Industry].
```

```text
Recheck the After consultation events on their recheck dates and update the table with any new exit dates or final numbers.
```

```text
Run "Recruit from one target company" for the High-priority company.
```

```text
Draft an 80-word outreach note for engineers at restructuring companies that never mentions the layoffs. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat the role-holder counts for [Peer role].
```

## Tips for better results

- Now and Within weeks groups usually respond fastest; phased schemes are often better for building a talent community than for filling a role this month.
- Rerun on the recheck dates: follow-up stories often add the exit date or final number the first headline lacked.
- Add an Industry to get the watch list of shrinking companies.
- In outreach, leave a candidate's employer's layoffs unmentioned and lead with the opportunity.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `build_news_filters_v3`, `get_signal_news_v3`, `ecosystem_get_organization_decreasing_workforce`, `get_account_id`, `recruitment_visualize_gender`

Status: **tested live**. Prompt id: `sourcing-layoff-talent`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
