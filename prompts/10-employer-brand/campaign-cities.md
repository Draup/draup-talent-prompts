[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Where to focus brand campaigns

> **The two cities where a local employer-brand or retention campaign is most likely to pay back: where you lose the most people, which local employer takes the biggest share, and whether its employees rate it higher than yours on themes your people talk about.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have one brand or retention budget and several locations, and need to pick where to spend it. Use "Compare our brand across our sites" instead to rank your own sites by score with no rival angle, and "Employer brand in one city" once you have picked the city. | Talent Acquisition Leader, CHRO & HR Leadership, Location Strategy & GCC, HR Business Partner | In-house HR & TA | 4–6 min | Talent flow, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Cities (optional)]` | Charlotte, Chicago, Milwaukee (blank = the 3 metros where we lose the most people) |
| `[Country (optional)]` | United States of America |
| `[Job family (optional)]` | Software Developers |
| `[Context (optional)]` | one regional campaign budget for next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my employer-brand investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Cities (optional): [up to 3, e.g. Charlotte, Chicago, Milwaukee; blank = where we lose most people]
- Country (optional): [e.g. United States of America]
- Job family (optional): [e.g. Software Developers; blank = all]
- Context (optional): [e.g. "one regional campaign budget"]

STEPS
1. Resolve the company by website (wrong organisation, subsidiary or fuzzy match: retry by name, show both, ask me), cities to Draup metro names, Job family to our Draup job-family name; say which were used.
2. Pull our talent flow by metro (Country and Job family if given; 10 rows). No cities given: take the 3 with the most moves out, skipping country or "remote" rows.
3. Per city, pull our talent flow by company in that metro (8 rows, by moves out); drop our own units (parent, subsidiaries, same brand), job boards and bulk moves; merge duplicates. Top destination = the local rival; note its share of our moves out there.
4. Pull our and the rival's brand scores for the city, one company per request (index, reviews, pillars, 18 themes); count each view's Solid themes; list themes the rival leads by 0.3+, Solid in both.
5. Verdict per city, first match wins: "Directional" = either view under 300 reviews or under 6 Solid themes (index and pillars only); "Campaign pays back" = the rival takes 5%+ of our moves out and leads on 2+ themes; "Worth testing" = it leads on 1+; "Not a brand problem" = none.
6. Fund 2 cities: Campaign pays back, then Worth testing, more moves out first; if fewer qualify, say so and never pad.

OUTPUT
- Bottom line: 2 sentences: the cities to fund (or why fewer) and the theme each campaign should lead on.
- Recommended next step: who briefs which local leader by when, and the moves-out figure and theme gap behind it.
- "Where we lose people": City | Moves out / in | Local rival (share of our moves out) | Verdict. Up to 3 rows, window printed.
- "Theme gaps": City | Theme the rival leads (theirs vs ours) | Our weight. Up to 6 rows, funded cities first.
- Gaps: what Draup lacks (why people leave, campaign costs); check internal exits by site and offer declines.
- Detail: flow rows kept and removed; each city view's index, reviews, Solid-theme count.

RULES
- Solid = weight 30+ and 0.5%+ of the view's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back: set aside, say so. All editable defaults, as are the 5% share and 6-theme gate.
- City views compare only with city views; a thin city stays Directional.
- Under 30 moves out to the rival: counts only, no share; at best "Worth testing".
- Write "consistent with", never "because".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every city, job family and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once, and if still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where should [Our company] spend its brand budget? For our top 3 metros by people lost ([Country], [Job family]), find the local employer taking most of them and its Draup brand lead over us; pick the 2 cities to fund.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Employer brand in one city" for [City] so I can plan the campaign message.
```

```text
Build a "Recruiter pitch card against a rival" against the local rival in [City].
```

```text
Run the next 3 cities by moves out.
```

```text
Turn the two funded cities into a 200-word budget request for our CHRO.
```

## Tips for better results

- Losing many people in a city you are also growing fast is normal; the share going to one local rival is usually the better signal.
- Local rivals' city views often rest on a few hundred reviews; if a city comes back Directional, a short survey of recent leavers can stand in.
- Add a job family when one team drives most exits: the local rival for nurses or engineers is often not the company-wide one.
- In big metros people leave for many employers at once; a rival taking even a small share can still be the clearest campaign target.

## Related prompts

- [Compare our brand across our sites](../../prompts/10-employer-brand/sites.md): A ranking of your own locations by employer-brand score, showing which site lags the company, on which themes, and how much review evidence sits behind each one.
- [Employer brand in one city](../../prompts/10-employer-brand/city.md): How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.
- [Where we lose people, site by site](../../prompts/05-talent-competitors/site-by-site-losses.md): Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_insights_locations_v3`, `accounts_talent_flow_insights_companies_v3`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `brand-campaign-cities`.

</details>

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
