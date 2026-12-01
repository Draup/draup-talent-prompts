[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare our role with rivals' postings

> **A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you rewrite a role profile or job ad, when offers keep going to a rival, or when a hiring manager insists on a skill nobody else asks for. Use "Map a company's roles and skills" for one company's whole job architecture, "Audit our job description against the market" to redline a full job description without named rivals, and "Draft a job description from postings" to write the new ad. | Talent Acquisition Leader, HR Business Partner, L&D & Skills | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Brand Manager |
| `[Our spec]` | brand strategy, consumer insight, P&L ownership, media planning, agency management |
| `[Rivals]` | contosobeauty.com, vanarsdelhome.com, adatumgoods.com |
| `[Location]` | Optional: global |
| `[Context]` | Optional: "our offers keep losing to consumer-goods majors" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Brand Manager]
- Our spec: [paste your skills list or job ad, e.g. brand strategy, consumer insight, P&L ownership, media planning, agency management]
- Rivals: [2–3 company websites, e.g. contosobeauty.com, vanarsdelhome.com, adatumgoods.com — skip if you ran the start-here prompt and saved talent competitors]
- Location (optional): [country or city; default: global]
- Context (optional): [e.g. "our offers keep losing to consumer-goods majors"]

STEPS
1. Resolve the role, the location and each rival (by website; check the name returned is the company I meant, retry once by name if not, and merge its recruiting entities). Say which names were used.
2. Pull postings for the role at all rivals in one view: postings per rival, last 12 months. A rival with fewer than 20 postings is "thin": keep it, but don't describe its focus (editable default). If every rival is thin, widen to the country, then global, and say so; if still thin, say rivals may use another Draup role.
3. For each rival, pull the top 20 skills in its postings for the role, with counts. Then pull the market's top 20 (job boards left out) and the market's total postings for the role (the total across all industries).
4. Map each item in our spec to the closest Draup skill name; mark items with no close match "no Draup equivalent".
5. Work out shares: postings naming the skill ÷ that rival's (or the market's) postings for the role.
6. Sort skills, first match wins (editable defaults): Keep = in our spec and in 20%+ of postings at 2+ rivals or the market; Add = not in ours and in 20%+ at 2+ rivals or the market; Distinctive = 20%+ at one rival only; Rethink = in ours and under 5% or below every top 20; Check = other spec items. A market skill that replaces one of ours is an alternative, not an Add.

OUTPUT
- Bottom line: 2 sentences: how our spec differs from the market and the risk (screening out good candidates, or missing a skill rivals want).
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill comparison": Skill (our wording) | In our spec? | Rivals' share (lowest–highest) | Market share | Verdict. Up to 10 rows: Add first, then Rethink, then Keep.
- "Add": up to 5 skills, one line each on why.
- "Rethink": spec items rarely seen in postings, each with a suggested rewording or move to "nice to have".
- "Distinctive by rival": one line per rival on what only they emphasise.
- Gaps: postings show what employers ask for, not what top performers have; check against your interview and performance data.
- Detail: each rival's postings and top-20 skills, the market top 20, and how each spec item was mapped.

RULES
- Compare shares, never raw counts. If a share comes out above 100%, show the count only.
- A rival's own products in its postings are Distinctive, never Add.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare our [Role] spec ([Our spec]) with the skills in [Rivals]' postings and the whole market, last 12 months: each skill's share of postings, and what to add, rethink or keep.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite our spec with the Add items in and the Rethink items moved to nice-to-have.
```

```text
Run "Draft a job description from postings" using the updated spec. Check your Draup licence before publishing Draup data externally.
```

```text
Which other companies post most for this role with the Add skills? Show the top 10, in-house employers first.
```

```text
Repeat the comparison for [Location] only.
```

## Tips for better results

- Paste the actual job ad, not the idealised profile: the gaps are usually in the wording candidates see.
- Choose rivals you lose candidates to, not only business competitors; they are often different companies.
- A Rethink item isn't automatically wrong: it can be a real differentiator, but it then belongs in the pitch, not the must-haves.

## Related prompts

- [Map a company's roles and skills](../../prompts/08-skills-and-roles/company-architecture.md): A company's job architecture as its postings show it: hiring by function, the main roles in each function with their skills, tools and titles, and the skills it is ramping up or winding down.
- [Audit our job description against the market](../../prompts/08-skills-and-roles/jd-audit.md): A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
