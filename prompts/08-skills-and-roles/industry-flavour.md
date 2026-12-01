[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Industry-specific skills for a role

> **For one role, the skills employers in your industry ask for far more (or less) often than the wider market, so you know which modules to buy off the shelf and which to build in-house.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are designing or refreshing a learning path for a role your industry shapes in its own way (e.g. cloud engineers at telecoms, data scientists at banks). Use "Same role, two markets" to compare two locations instead of two industries, "Compare our role with rivals' postings" for named competitors, and "Is our curriculum still current?" to rate existing modules. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 2–4 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cloud Engineer |
| `[Our industry]` | Telecommunications |
| `[Location]` | Optional: United Kingdom |
| `[Context]` | Optional: "our academy buys vendor courses and builds telecom modules in-house" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-curriculum analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the destination role your programme trains for, e.g. Cloud Engineer]
- Our industry: [e.g. Telecommunications]
- Location (optional): [country or city, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "our academy buys vendor courses and builds telecom modules in-house"]

STEPS
1. Resolve the role, the industry and the location to Draup's exact names; say which were used. Use one of step 2's industry groups; map a sub-industry to its group (e.g. Pharmaceuticals → Life Sciences) and say so. An empty industry pull means a name mismatch, not zero: fix it and retry once.
2. Market baseline: pull the top 40 skills in job postings for the role in the location (last 12 months, job boards left out) and the role's total postings (the total across all industries in the same pull). Share = a skill's postings ÷ total postings.
3. Industry view: pull the top 25 skills in the role's postings from employers whose primary industry is my industry, same location and filters. Industry share = skill postings ÷ the industry's bucket total from step 2.
4. Thin check (editable defaults): if the industry has under 300 postings for the role in the location, or its top skill appears in under 100, rerun steps 2 and 3 at country or global level and label every figure with the level used.
5. Lift = industry share ÷ market share. A skill in the industry top 25 but outside the market top 40 gets "market share below X%", X being the 40th skill's share, and its lift is "at least" industry share ÷ X.
6. Merge true duplicates and drop non-skills; list both.
7. Classify each skill, first match wins (editable defaults):
   a. Thin: under 30 industry postings. Show it; draw no signal.
   b. Industry-specific: lift 1.5 or more.
   c. Less asked in our industry: lift 0.67 or less, and market share 10%+.
   d. Shared core: industry share 20%+ and lift between 0.67 and 1.5.
   e. Background: the rest.
8. For each Industry-specific skill, say in one line (your judgement) whether vendors usually teach it or it needs in-house content.

OUTPUT
- Bottom line: 2 sentences: how different the industry's version of the role is, and the one module to build in-house first. If the lifted skills are general tools, not domain skills, say so and that no in-house module is clearly justified; don't invent one.
- Recommended next step: one action (who does what, by when) and the lift behind it.
- "What our industry adds": Skill | Industry share | Market share | Lift | Class. Industry-specific first, up to 10 rows.
- "Shared core you can buy off the shelf": Skill | Industry share | Market share. Up to 8 rows.
- "Less asked in our industry": one line per skill with both shares.
- Gaps: postings show what employers ask for, not proficiency; industry follows the employer's primary industry, so IT-services firms serving it sit outside; check your vendor roadmap.
- Detail: both skill lists with counts, totals (incl. the untagged-industry share), merges, drops and the level used.

RULES
- Compare shares, never raw counts.
- A skill outside a list is "below top N", never zero.
- If the industry is a big share of the role's market (over 40%, editable default), say the comparison is muted and lifts will look small.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check the role, industry and place came back in each answer. A missing row means an unrecognised name or no data, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "% of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Location], compare the skills employers in [Our industry] ask for with the whole market: which skills are industry-specific, which are shared core and which my industry asks for less.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same comparison for [Second role] in [Our industry] so both pathways share one in-house module list.
```

```text
Show which of the industry-specific skills are rising or fading in our industry's postings, last 12 months vs the 12 before.
```

```text
Build a reskilling path from [Feeder role] to [Role] that treats the industry-specific skills as wave 2.
```

```text
Turn the industry-specific list into a one-page brief for our learning vendors. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Industry-specific skills are often where in-house content earns its cost; shared core skills are usually cheaper to buy from vendors.
- If your industry posts few roles in one country, the global comparison is often more stable and still tells you what to build.
- Run it for the destination role, not the feeder role: the point is what your people must learn for your version of the job.

## Related prompts

- [Same role, two markets](../../prompts/08-skills-and-roles/two-markets.md): For one role in two countries or cities, what is the same and what differs in the skills, job titles and experience employers ask for, so you can write one global job template with local variants.
- [Is our curriculum still current?](../../prompts/08-skills-and-roles/curriculum-audit.md): A module-by-module health check of your learning catalogue: which modules teach skills that job postings are dropping, which stay current, and which rising skills no module covers yet, based on two years of postings for the roles the curriculum serves.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
