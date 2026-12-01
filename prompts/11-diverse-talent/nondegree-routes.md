[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Bootcamp and community routes into a role

> **The community and technical colleges, bootcamps, non-profit training programmes and certificate programmes that appear most on the profiles of women currently in a role in one place (inferred gender, aggregate counts), ranked as partner channels for routes in that don't need a four-year degree.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want entry routes beyond universities: community-college partnerships, bootcamp or non-profit hiring pipelines, apprenticeship or returner programmes. Use "Where women in a role studied" instead for degree-granting institutions, and "Big STEM campuses with gender balance" to rank campuses by graduate output and gender mix. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job title]` | data analyst |
| `[Place]` | Chicago |
| `[Title variants]` | Optional: reporting analyst |
| `[Experience band]` | Optional: 0–5 years for recent entrants |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers and diversity partnerships lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data analyst]
- Place: [city or metro area, e.g. Chicago]
- Title variants (optional): [up to 2, e.g. reporting analyst]
- Experience band (optional): [total years, e.g. 0–5 years for recent entrants; default: all]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender; work out women among known = women ÷ (women + men).
3. Pull the schools listed by women with those titles in the place (with any band). Drop high schools, study-abroad providers and junk; set four-year institutions aside as one total. Sort the rest:
   - "Community and technical colleges": two-year public colleges, technical colleges, polytechnics and diploma institutes;
   - "Bootcamps": paid intensive coding, data or design programmes;
   - "Non-profit and workforce programmes": free or sponsored training, apprenticeship and returner programmes;
   - "Online platforms": course providers with no local campus.
   Merge campus and spelling variants (a college system's campuses become one row).
4. Pull the certifications listed by the same women. Merge variants and a certificate programme's course modules into the programme; drop unrelated licences and courses (first aid, general workplace courses). Keep the top 5.
5. Per type: total mentions, and non-degree share = non-degree mentions ÷ all cleaned school mentions in the same list. Rank channels by mentions.

OUTPUT
- Bottom line: 2 sentences: how much of the women's school list is non-degree routes, the strongest channel type, and what it means for partnerships.
- Recommended next step: one concrete action (e.g. which team approaches which 3 channels, by when) and the single number that justifies it.
- "Partner channels": Rank | Channel | Type | Women (mentions) | Note (local or online, campuses merged). Top 10.
- "Certificate programmes": up to 5 bullets: programme, mentions, and a partnership idea (e.g. sponsored seats, a capstone project, interviews for completers).
- Gaps: a programme on a profile doesn't show it led to the job; Draup doesn't show completion dates, cohort gender mix or placement rates. Check programme outcomes and where your hires trained.
- Detail: type totals, the four-year institution total, merges made, the context counts.

RULES
- One base: shares within the cleaned school list only; never divide by the role's profile count, and never across the school and certification lists.
- Under 20 non-degree mentions (editable default): call it thin; suggest title variants, the whole country or "Where women in a role studied".
- A list near 500 rows is cut short at the tail: one-off programmes may be missing and counts are lower bounds; say so.
- Describe programmes, never people: infer nothing about people from programme names, and don't rate programme quality.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "mentions in Draup profiles, current holders"; "% of the cleaned school list"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest title, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by school and certification. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
From Draup profiles of women (inferred) titled [Job title] in [Place], rank the community colleges, bootcamps, non-profit programmes and certificate programmes they list, merged and cleaned, as partner channels for non-degree routes in.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run this for the 0–5 years band only, to see which routes recent entrants used.
```

```text
Draft an outreach email to the top community college's career office proposing a pathway into this role. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Where women in a role studied" for the same title and place to compare degree and non-degree routes.
```

```text
Which employers in this place have the most women in this role, so we can pair these channels with target employers?
```

## Tips for better results

- College systems often list each campus separately; one partnership with the system can reach all of them.
- Non-profit and workforce programmes often welcome employer partners for mock interviews, capstones or hiring commitments; these cost little and build a steady pipeline.
- Certificate programmes show which skills entrants are building; matching junior job ads to them can widen the pool.

## Related prompts

- [Where women in a role studied](../../prompts/11-diverse-talent/women-schools.md): The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.
- [Big STEM campuses with gender balance](../../prompts/11-diverse-talent/campus-women.md): A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- [Schools that produce this talent](../../prompts/07-recruiting-and-sourcing/schools.md): The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- [Degree mix of the talent pool](../../prompts/07-recruiting-and-sourcing/degree-mix.md): The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
