[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Cities with more women in a role

> **A ranked list of cities in one country where people in a role work, with the number of women (inferred) and their share in each city against the national share, so you can see where to source beyond the main hub.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want to widen a diverse sourcing campaign, plan remote or hybrid hiring inside one country, or find a second hub with a better gender mix. Use "Compare gender mix across cities" instead when you already have a shortlist of places, possibly in several countries. | Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | cyber security analyst |
| `[Country]` | United Kingdom |
| `[Title variants]` | Optional: security analyst, soc analyst |
| `[Experience band]` | Optional: 3–8 years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. cyber security analyst]
- Country: [e.g. United Kingdom]
- Title variants (optional): [up to 3, e.g. security analyst, soc analyst]
- Experience band (optional): [total years, e.g. 3–8 years; default: all experience]

STEPS
1. Resolve Country to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which were searched.
2. Set the national baseline: count Draup profiles with those titles in the country by inferred gender (women, men, unknown). Work out women ÷ all (compared with city shares) and women among known.
3. Count profiles with those titles by city, women only, then for everyone. Keep cities with at least 30 profiles in the everyone list (editable default). An empty count means a name wasn't recognised, not zero.
4. For each kept city: women, all and women's share = women ÷ all from these two searches.
5. Rank cities by number of women. Among cities with 100+ profiles (editable default), flag "above-average share" if the share is at least 3 points above the national women ÷ all (editable default), and "below average" if 3+ points under.
6. If an experience band is given, apply it to every count in steps 2–4 and say so.

OUTPUT
- Bottom line: 2 sentences: where most women in this role are, which cities punch above their size on share, and what that means for my sourcing plan.
- Recommended next step: one concrete action (e.g. which recruiter opens which second city, by when) and the single number that justifies it.
- "Where women in this role are": Rank | City | Women (profiles) | All (profiles) | Women share %. Top 10 by number of women.
- "Above-average share": up to 5 flagged cities with their size; then one line on any large city below average.
- Gaps: what Draup doesn't show (willingness to relocate, remote workers who list a home town, self-reported gender) and what to check internally (where your past diverse hires came from, your remote-work policy).
- Detail: cities 11–20; the national baseline with the unknown share; titles and experience band used.

RULES
- Compare city and national shares on one basis: women ÷ all (unknown included).
- No share for cities under 30 profiles (editable default): list their counts only.
- Keep Draup's city, county and region names as given; don't merge or add them up.
- If the national baseline has fewer than 300 profiles, call the whole picture directional and suggest title variants.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of profiles in the city"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by location. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same city from the same search run with and without the women filter.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Job title] in [Country], rank cities by the number of women (inferred) in Draup profiles, with women's share in each city against the national share; flag cities with an above-average share and skip shares on thin bases.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top two above-average cities, which employers have the most women in this role?
```

```text
Repeat this for a second job title we hire into the same team: [Job title].
```

```text
Draft a short, inclusive outreach message for this role in [City] that leads with flexible or hybrid work and would appeal to women without targeting by gender. Check your Draup licence before publishing Draup data externally.
```

```text
Add median annual base pay for the role in the top 5 cities. Base pay only: not bonus, equity or total compensation.
```

## Tips for better results

- Big hubs usually hold the most women in absolute terms even when their share is average; second cities with an above-average share are often less contested.
- Add the title variants your market actually uses; a single title can hide whole cities.
- An experience band changes the picture: run it once for your hiring band, not only for everyone.

## Related prompts

- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.
- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Other cities to source from](../../prompts/07-recruiting-and-sourcing/other-cities.md): A ranked list of other cities in the country where people in your role live, with Draup profile counts and local base pay against your home city, so you can open remote or relocation searches where the pool is deep and pay expectations fit.
- [Build a target-school list across cities](../../prompts/12-campus-and-early-careers/target-school-list.md): One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
