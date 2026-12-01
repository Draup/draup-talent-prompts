[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Same role, two markets

> **For one role in two countries or cities, what is the same and what differs in the skills, job titles and experience employers ask for, so you can write one global job template with local variants.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing one global job description or competency profile with local variants, moving work between countries, or opening a second hub. Use "Compare our role with rivals' postings" to compare against named companies, "Draft a job description from postings" to write one market's ad, and "Two cities head to head" to compare whole cities for a site decision. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[Market A]` | United Kingdom |
| `[Market B]` | India |
| `[Context]` | Optional: "Northwind Health is moving security monitoring to a second hub" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my global job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Cyber Security Analyst]
- Market A: [country or city, e.g. United Kingdom]
- Market B: [country or city, e.g. India]
- Context (optional): [e.g. "Northwind Health is moving security monitoring to a second hub"]

STEPS
1. Resolve the role and both places. Compare like with like (two countries or two cities); if I mix them, say so. Write countries in full.
2. For each market (last 12 months, job boards left out), pull: total postings for the role (the total across all industries), the top 20 skills, the top 10 job titles, and the minimum experience asked (distribution, median, and how many postings state one).
3. Work out shares: postings naming the skill ÷ that market's total postings. A skill missing from one market's top 20 is "below top 20 (under X%)", X being that market's 20th skill's share; compare it as X and say so.
4. Classify each skill, first match wins (editable defaults): Thin market = under 50 postings in a market (for a city, retry the country; if still thin, say the comparison is weak and draw no verdicts); Role name = repeats the role's own name; Stronger in A = at least 10 points higher in A and at least 1.5 times B's share; Stronger in B = the mirror; Global core = 20%+ in both; Local only = in one market's top 20 and below the other's; Shared = the rest.
5. Titles: the 3 most common titles in each market, and whether the same wording or level words are used.
6. Experience: each market's median minimum (and its base), the gap in years, and the share of stated postings asking for 0–2 years.

OUTPUT
- Bottom line: 2 sentences: how similar the role is across the two markets and what that means for one global template.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills side by side": Skill | Market A share | Market B share | Gap (points) | Verdict. Up to 12 rows: Stronger in A or B first, then Local only, then Global core.
- "Titles and experience": one line per market: top 3 titles, median minimum years (postings stating one) and the share asking for 0–2 years.
- "Global template": the core requirements both markets share, plus one line of local additions per market, labelled as your judgement.
- Gaps: postings in different languages and job-board cultures name skills differently; postings carry no pay; check with local hiring managers before finalising.
- Detail: each market's total postings, top 20 skills with counts and shares, top 10 titles and experience distribution.

RULES
- Compare shares, never raw counts: the markets differ in size.
- Don't explain a difference (regulation, cost, culture) unless Draup shows it; label any reason as a hypothesis.
- If one market's top skills look generic or thin next to the other's, say the extraction may differ and treat gaps as directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Role] job postings in [Market A] and [Market B] (last 12 months): skills by share in each, what's global vs local, top titles and experience asked, and a global template with local variants.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft the global job description with a local-variant box for each market. Check your Draup licence before publishing Draup data externally.
```

```text
Compare base pay for this role in both markets. Base pay only: not bonus, equity or total compensation.
```

```text
Add [Market C] to the comparison and show which skills hold in all three.
```

```text
Run "Skills by level for one role" in the market with the larger gap in experience asked.
```

## Tips for better results

- Countries usually give steadier comparisons than cities; switch to cities when the decision is about a specific hub.
- The Global core list is a good backbone for one competency profile; keep local additions short so the template stays global.
- Large experience gaps between markets often reflect how employers advertise, not the work itself: check a few local postings before setting different levels.

## Related prompts

- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [Draft a job description from postings](../../prompts/08-skills-and-roles/jd-draft.md): An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.
- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Compare an industry in two countries](../../prompts/14-industry-outlook/two-countries.md): One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
