[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Adjacent roles with more women

> **Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your role's pool is heavily skewed and you want to widen the slate through people in neighbouring roles, internal moves or a bridge programme. Use "Adjacent titles to widen the search" (Recruiting and sourcing) instead when you only need more search titles for the same role, whatever the gender mix. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills | Everyone | 2–4 min | Roles & skills, Talent supply, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Toronto |
| `[Extra roles to test]` | Optional: Data Analyst |
| `[Context]` | Optional: we can fund a 12-week bridge programme for internal movers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing and internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role you hire into, e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Toronto]
- Extra roles to test (optional): [up to 2 roles from other families, e.g. Data Analyst]
- Context (optional): [e.g. "we can fund a bridge programme"]

STEPS
1. Resolve Role, Place and any extra roles to Draup's exact names and say which were used.
2. From Draup's role definition take the responsibilities and peer roles (same family); ignore its skill list. Pick up to 5 peers (editable default) whose names suggest the closest work, skipping administration and management titles unless I ask, and add my extra roles (first pass: 7 roles including mine).
3. For my role and each candidate, one role per pull, get Draup's gender split in the place (% women, men, unknown). Pull my role worldwide once; a place split identical to it means the place wasn't applied: retry once.
4. In one pull, get Draup's talent-size estimate for all of them in the place, with the profile count.
5. Per role: women among known = women ÷ (women + men), and its gap in points to my role. Pull role definitions for the top 2 non-thin candidates to compare responsibilities.
6. Verdict for each candidate, first match wins:
   - "Thin" if under 200 profiles (editable default) or the size is only a band;
   - "Wider route" if 5+ points above my role and its pool is at least 10% of mine (editable defaults);
   - "Niche route" if 5+ points above but smaller than that;
   - "No diversity gain" otherwise.

OUTPUT
- Bottom line: 2 sentences: which adjacent roles hold a more balanced pool than mine here, and what that means for sourcing or reskilling.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Adjacent roles": Role | Women among known % | vs my role (pts) | Talent size (95% range) | Verdict. My role first, then by gap.
- "How to use the routes": up to 3 bullets: overlapping and missing responsibilities, and whether each suits external hiring, internal moves or a bridge programme.
- Gaps: Draup doesn't show how many people move between these roles or how long reskilling takes; check internal-mobility data; for the skills gap use "Reskilling path between two roles".
- Detail: men and unknown shares, growth, profile counts; why each peer was picked.

RULES
- A higher women's share doesn't make a role a fit: name overlapping and missing responsibilities; never suggest a route on share alone.
- A split with no unknown share or round figures often rests on few profiles: check the count first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "people, Draup estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], compare women's share (inferred) in the closest Draup peer roles and [Extra roles to test], with pool size, and flag which adjacent roles offer a wider, more balanced route into the role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the best "Wider route", run "Reskilling path between two roles" from that role to mine.
```

```text
Which employers in this place have the most women in the best adjacent role? Use "Where women in a role work".
```

```text
Repeat this for [Second place] and show which routes hold in both places.
```

```text
Draft a one-paragraph proposal for a bridge programme from the top adjacent role, tied to the numbers above.
```

## Tips for better results

- Roles one step away in the same family often reskill fastest; roles outside the family can still work when the core responsibilities overlap.
- Internal movers from an adjacent role usually ramp faster than external hires and support retention as well as representation.
- Very small roles can show striking shares; treat anything thin as a lead to check, not a finding.

## Related prompts

- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.
- [Set a realistic representation goal](../../prompts/11-diverse-talent/goal-setting.md): For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- [Adjacent titles to widen the search](../../prompts/07-recruiting-and-sourcing/adjacent-titles.md): The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
