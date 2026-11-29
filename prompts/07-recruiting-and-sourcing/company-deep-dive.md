[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Recruit from one target company

> **A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager asks for someone from a named company, you're deciding whether to work a big target, or (profile-only mode) an HRBP wants the make-up of a rival's team in one role. Use "Candidate pitch versus target employers" instead when you already know the targets and need the message, "Feeder companies behind a role" for the market-wide view of where a role's people come from, and "How a target company levels a role" to match its titles to your level. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner | Everyone | 4–6 min | Talent pool profiles, Talent flow, Employer brand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target company]` | wellsfargo.com |
| `[Role]` | Software Engineer |
| `[City]` | Charlotte |
| `[Mode (optional)]` | profile only |
| `[My company (optional)]` | contosoretail.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target company: [website, e.g. wellsfargo.com]
- Role: [e.g. Software Engineer]
- City: [metro area or country, e.g. Charlotte]
- Mode (optional): [sourcing call (default) or profile only]
- My company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]

STEPS
1. Resolve the target by website, Role and City. Different organisation, subsidiary, fuzzy or AI-suggested match? Retry once by name, show both and ask me.
2. Pool: [Role] holders at [Target] in [City] today (Draup profiles); years at the company: median and shares under 3, 3–5 and over 10, from one distribution.
3. Profile only (no verdict): for the same people, top 8 metros (skip for one metro), inferred gender mix (male, female, unknown) and previous employers with 2+ profiles, top 8 (others grouped; no universities, student teams or own subsidiaries). Then go to OUTPUT.
4. Where its people go: [Target]'s talent flow in [City], filtered to [Role]'s job family from Draup's role definition. Top 8 destinations by exits with hires back, total exits and exit rate. Empty, or under 30 family exits? Also run all functions, labelled.
5. Employer brand: [Target]'s scores in [City] (company level under about 300 reviews): index, reviews, 3 weakest and 3 strongest sub-scores (weight over half the average).
6. Signals: [Target]'s layoff or restructuring news, last 90 days; none? its top hiring item.
7. Verdict, first match wins (editable defaults): Skip = under 15 role holders; Go = 50+ role holders and either 35%+ under 3 years or recent cuts touching the function; Maybe = the rest.

OUTPUT
- Bottom line: 2 sentences: Go, Maybe or Skip, and why (profile only: how many, where they cluster, how settled).
- Recommended next step: one action (who, which message, by when) and its data point.
- "Snapshot": Measure | Value | Window or base. Rows: role holders; median years at company; under 3 years; exits and exit rate; brand index (reviews); recent cuts. Profile only: swap flow, brand and cuts for 3–5 years, female share of known (unknown share) and top metro.
- "Where their people go" (top 6): Destination | Exits to | Hires from | Net (moves). Profile only: "Where they came from": Company | Profiles (top 8).
- "Pitch hooks" (sourcing call): 3 lines on [Target]'s weakest sub-scores, phrased as what we offer.
- Gaps: no intent-to-move data; brand scores cover all roles; profiles are a sample; check your ATS.
- Detail: all-function flow; strongest sub-scores; news; metros.

RULES
- If My company is a destination or previous employer, say so.
- Under 50 matching profiles = "small sample"; suggest title variants.
- Most under 1 year at the company? Say so; they are usually harder to move, so don't call the team restless (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words; top results first, then offer to continue.
- People data is aggregate only: no individuals' names, profiles or contact details. Gender is inferred with an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide one list's count by another's.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries, parent and same-name units before naming destinations; flag large one-way flows as likely transfers, divestitures or layoff waves. Lead with counts; an exit rate above 30% (editable default) is a small base; no percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0–10 index from employee reviews: show the review count; under about 300 reviews or missing sub-scores = directional. Never quote or paraphrase reviews.
- News: state the window. The company must be the actor; drop duplicates and mis-tagged items. Job-cut numbers are "as reported".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Should we recruit [Role] from [Target company] in [City]? Role holders, tenure, where its people go, brand weak spots, recent cuts and a Go/Maybe/Skip call. Profile-only mode: metros, tenure, inferred gender mix, previous employers.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same read for [Second company] and compare the two.
```

```text
Turn the pitch hooks into a 3-message outreach sequence. Check your Draup licence before publishing Draup data externally.
```

```text
Rerun in profile-only mode for [Subsidiary], the company's technology arm, and combine the two.
```

```text
Show years at company only for people with 5–10 years of total experience at [Target].
```

## Tips for better results

- When a hiring manager insists on one company, this read gives you the numbers for that conversation.
- Flow for one job family in one city can be thin; the all-functions view often shows the pattern more clearly.
- Use the website rather than the name so Draup lands on the parent company; big groups often keep specialists in a separate technology arm, so run it too if numbers look small.
- In profile-only mode, the 2–5 year tenure band is often a practical pool: past onboarding, not yet locked in.

## Related prompts

- [Candidate pitch versus target employers](../../prompts/07-recruiting-and-sourcing/pitch-angles.md): Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band.
- [Feeder companies behind a role](../../prompts/07-recruiting-and-sourcing/feeder-companies.md): The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `visualize_current_org_experience`, `role_description_v3`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_insights_companies_v3`, `accounts_talent_flow_top_metrics_v3`, `Account_Candidate_Attraction`, `build_news_filters_v3`, `get_signal_news_v3`, `visualize_locations`, `recruitment_visualize_gender`, `visualize_previous_employers`

Status: **tested live**. Prompt id: `sourcing-company-deep-dive`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
