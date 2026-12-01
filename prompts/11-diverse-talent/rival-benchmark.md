[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Benchmark gender mix against rivals

> **Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are preparing a DEI review, a board question ("how do we compare?") or an employer-brand story with specific peers in mind. It works best for roles with common titles and sizeable local teams; where companies title the role in many ways (banks, for example), start with "Women's share by industry for a role". Use "Where women in a role work" instead to discover employers you hadn't considered. | DEI & Early Careers, HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | data scientist |
| `[Title variants]` | Optional: applied scientist |
| `[Place]` | Bengaluru |
| `[Companies]` | contososervices.com, treybank.com |
| `[Our company]` | Optional: northwindhealth.com |
| `[Experience band]` | Optional: 5+ years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my DEI benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data scientist]
- Title variants (optional): [up to 2, e.g. applied scientist]
- Place: [city, metro area or country, e.g. Bengaluru]
- Companies: [up to 2 peers by website, e.g. contososervices.com, treybank.com]
- Our company (optional): [our website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Experience band (optional): [total years, e.g. 5+ years; default: all]

STEPS
1. Resolve Place to Draup's exact name. Find each company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If a company's local unit is listed separately, ask which to use or include both. Use Draup's exact names from then on. First pass: 3 companies including mine; offer to continue.
2. Market baseline: count profiles with the titles in the place by inferred gender (women, men, unknown).
3. For each company separately, count profiles with the titles in the place currently working there, by inferred gender, with any band. If every company is under 50 profiles, rerun all rows once with titles containing the role's core words (e.g. "cyber security"); if still under 50, say Draup can't benchmark them here and suggest "Women's share by industry for a role".
4. For each company and the market: women among known = women ÷ (women + men), unknown share and gap to the market in points; rank by women among known.

OUTPUT
- Bottom line: 2 sentences: who runs the most and least balanced teams for this role here, where my company sits, and what it means.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Benchmark": Company | Profiles | Women among known % | vs market (pts) | Unknown %. Highest first, plus a Market row; mark mine.
- "Reading it": 3 bullets: the leader and what might explain it (to investigate, not assume), my position against the median peer, and any count too small to trust.
- Gaps: Draup profiles aren't HR headcount; calibrate against our HR data. No pay equity, promotion rates or policies.
- Detail: raw counts and women % of all per row; parent or subsidiary choices.

RULES
- No share for a company under 50 profiles (editable default): count only.
- If a count looks implausibly small for the company's presence here, say so (uneven title matching or a subsidiary).
- Same titles, place and band for every row.
- Treat gaps under 3 points as "in line with the market", or under 6 points below 150 profiles (editable defaults). This is internal benchmarking: don't word it as a public claim about named companies.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of known gender"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of official headcount or the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Benchmark women's share (inferred, among known gender) of [Job title] and [Title variants] in [Place] at [Companies] and [Our company] against the market, from Draup profiles; flag thin counts and say plainly if they can't be compared.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the benchmark for the senior band only (10+ years) to see whether the leaders stay ahead at senior level, if every company still has 50+ profiles.
```

```text
Run "Inclusion scores against peers" for the top two balanced companies and ours.
```

```text
Run the same benchmark for [Second job title] in the same place.
```

```text
Draft three questions for our DEI council based on this benchmark.
```

## Tips for better results

- Use company websites, but check the name Draup returns: a group website can land on a subsidiary or local unit.
- Large employers often have a separate local technology or capability-centre unit; check which one holds the people you care about.
- Calibrate first: if Draup's figure for your own company is close to your HR data, you can trust the peer figures more.
- Shares here are of known gender; "Where women in a role work" shows women as a share of all profiles, so the same company can read a point or two lower there.

## Related prompts

- [Women's share by industry for a role](../../prompts/11-diverse-talent/industry-mix.md): For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.
- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- [Where early-career talent works now](../../prompts/12-campus-and-early-careers/early-career-employers.md): The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
