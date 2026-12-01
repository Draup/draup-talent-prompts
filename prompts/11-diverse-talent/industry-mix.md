[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Women's share by industry for a role

> **For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You recruit a role that many industries employ (engineers, analysts, finance) and want to know where to point sourcing beyond your own industry. Use "Where women in a role work" instead to name the individual employers. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Software Development Engineer |
| `[Job titles]` | software engineer, software developer |
| `[Place]` | Toronto |
| `[Context]` | Optional: we are a bank and mostly recruit from other banks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Software Development Engineer]
- Job titles: [up to 3, as written on profiles, e.g. software engineer, software developer]
- Place: [city, metro area or country, e.g. Toronto]
- Context (optional): [e.g. "we are a bank and mostly recruit from other banks"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Pull Draup's industry mix for the role in the place: each industry's share of the role's talent (%) and its talent size. Keep the top 6 by share (editable default), skipping any below Draup's threshold, plus my own industry from Context if outside them.
3. Market baseline: count Draup profiles holding the job titles in the place by inferred gender (women, men, unknown).
4. For each kept industry, one pull each, run the same count filtered to that industry, using the industry name exactly as the mix returned it. An empty count means the name wasn't recognised, not zero: retry with the mix's exact spelling.
5. Per industry and the market: women among known = women ÷ (women + men), the profile count, and the gap to the market in points.
6. Label each industry, first match wins:
   - "Thin" if under 200 profiles (editable default);
   - "More balanced" if 3+ points above the market (editable default);
   - "Less balanced" if 3+ points below;
   - "In line" otherwise.

OUTPUT
- Bottom line: 2 sentences: which industries hold a more balanced pool for this role here, and what that means for where I point sourcing.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Women's share by industry": Industry | Share of role's talent % | Profiles | Women among known % | vs market (pts). Market row first, then by share of talent.
- "Where to point sourcing": 3 bullets: the most balanced sizeable industry, the largest industry below the market, and my own industry (if given), each with its number and an implication.
- Gaps: industry follows each employer's main industry (a bank's engineers count as banking); Draup doesn't show openness to move by industry. Use "Where women in a role work" to name employers in the best industry.
- Detail: men and unknown shares per industry, titles used, industries skipped and why.

RULES
- Two bases: the industry's share of talent comes from Draup's talent estimate; women's share comes from profile counts. Show them side by side; never multiply one by the other or divide across them.
- Use the same titles and place for every row, including the market.
- Gaps under 3 points are "in line": don't rank industries within that band against each other.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of the role's talent, Draup estimate"; "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title, industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and industry breakdowns are shares of Draup profiles or of Draup's estimate as labelled; never mix profile counts with talent size.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] ([Job titles]) in [Place], show the top industries employing this talent and women's share (inferred) of the role in each against the market, and which industries to point diverse sourcing at.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the most balanced industry, which employers in this place have the most women in this role?
```

```text
Repeat this for [Second place] and show which industries are more balanced in both.
```

```text
Draft a pitch for candidates in the most balanced industry explaining why our team is worth the move. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Adjacent roles with more women" for this role to add career-changer routes to the industry targets.
```

## Tips for better results

- IT services and consulting employers often show a different gender mix from product companies hiring the same role; check both before narrowing the search.
- An industry with a slightly lower share but a much bigger pool can still hold more women in absolute terms.
- Use industries to pick target employers, then use your pitch to explain the move; industry alone doesn't tell you who is open to moving.

## Related prompts

- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Adjacent roles with more women](../../prompts/11-diverse-talent/adjacent-roles.md): Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- [Talent with our industry experience](../../prompts/01-talent-supply/industry-experience.md): For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
