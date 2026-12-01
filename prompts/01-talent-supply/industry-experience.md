[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent with our industry experience

> **For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager, client or regulator wants people who already know your industry, and you need to know how much that narrows the pool in each place. Use "Which industries hold the talent" instead when you want every industry in one place set against hiring demand to find recruit-from pools. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[Places]` | Kuala Lumpur, Bucharest, Toronto |
| `[My industry]` | banking and financial services |
| `[Adjacent industries]` | Optional: insurance |
| `[Context]` | Optional: our regulator expects banking experience |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Cyber Security Analyst]
- Places: [1–5 cities, metro areas or countries, e.g. Kuala Lumpur, Bucharest, Toronto]
- My industry: [e.g. banking and financial services — skip if you ran the start-here prompt]
- Adjacent industries (optional): [up to 2 industries whose experience transfers, e.g. insurance]
- Context (optional): [e.g. "our regulator expects banking experience"]

STEPS
1. Resolve the role and each place to Draup's exact names and say which were used. Match My industry and Adjacent industries to the industry names in Draup's mix (e.g. banking → banking & financial services). First pass: up to 5 places.
2. For each place separately, pull Draup's industry mix for the role: the role's total talent, each industry's talent and share, Draup's confidence rating for the mix and any below-threshold flags. Pull places one at a time: a combined pull blends them.
3. For each place, pull the role's talent-size estimate and 95% range.
4. For each place, take My industry's talent and share, the same with Adjacent industries added, and my industry's rank among all industries. Rank places by My industry's talent.
5. Name each place's two biggest industries other than mine and the adjacent ones.

OUTPUT
- Bottom line: 2 sentences: where the most people with my industry experience are, what share of each pool that is, and what it means for making industry experience a must-have.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Industry-experienced talent": Place | Role talent (95% range) | My industry: talent (share) | Plus adjacent: talent (share) | My industry's rank. Largest my-industry pool first.
- "If it's a nice-to-have": one line per place: the two biggest other industries with talent and share, and how many times wider the pool gets without the industry requirement (100 ÷ my industry's share).
- Gaps: what Draup doesn't show here (years in the industry, domain credentials, past employers' industries) and what to check internally (how past hires without it performed; what regulators or clients actually require).
- Detail: top 5 industries per place, each mix's confidence rating and below-threshold flags.

RULES
- Use each industry's talent figure and share as Draup gives them: shares are of classified talent (say so), so never multiply a share by the role total.
- If a mix's confidence rating is Low or Moderate, call that place's shares indicative. Label industries Draup flags below its threshold "small sample" and don't rank places on them.
- If my industry holds under 10% of a place's talent (editable default), suggest making industry experience a nice-to-have there.
- Mark IT services, professional services and staffing rows: their people may have worked on my industry's projects, but don't count them as my industry.
- Draup's mix blends where people work now with where postings are: call it an estimate of where the talent sits, not a count of past industry experience.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% of the role's talent"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range; industry splits carry no range or growth, so say so.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Places], how many people work in [My industry], plus [Adjacent industries]? Show talent and share per place, my industry's rank, and how much wider the pool gets without the industry requirement.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a target-company list of [My industry] employers in [Place], with one pitch angle for each.
```

```text
For the place with the most industry-experienced talent, split the pool into junior, mid and senior bands.
```

```text
Which skills would people from [Other industry] need to learn to do this role in [My industry]?
```

```text
Repeat this for [Second role] and show which place has the most industry-experienced people for both.
```

## Tips for better results

- Industry experience often matters most for senior hires; check whether junior roles really need it before narrowing every requisition.
- IT services and consulting staff often work on client projects in your industry; ask about those projects at screening.
- Reuse Draup's industry names from the answer in follow-ups so the results stay comparable.

## Related prompts

- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Women's share by industry for a role](../../prompts/11-diverse-talent/industry-mix.md): For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
