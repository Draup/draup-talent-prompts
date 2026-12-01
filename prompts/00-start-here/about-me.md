[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Tell your AI your hiring context

> **Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the start of a new chat, before any other prompt in this library. If you use Claude Projects, use "Set up a Claude Project once" instead so every chat starts ready; for a long list of roles or internal job titles, use "Match your watch-list to Draup's names"; for a staffing or RPO desk with several clients, use "Set up your staffing or RPO desk". | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, DEI & Early Careers | Everyone | 4–6 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My role]` | Head of Talent Acquisition · agency: delivery lead at a staffing firm |
| `[Team type]` | in-house employer, or staffing / RPO / search firm |
| `[Organisation and industry]` | Northwind Health, 12 US hospitals |
| `[Critical roles]` | Registered Nurse, Medical Coder, Pharmacist |
| `[Locations]` | Phoenix, Dallas, Tucson |
| `[Talent competitors]` | fourthcoffeehealth.org, humongoushealth.com · agency (companies you recruit from): contososervices.com, wingtipservices.com |
| `[Currency]` | USD |
| `[Pay policy]` | Optional: median for nurses, above median for data roles |
| `[How we hire]` | Optional: in-house recruiters plus travel-nurse agencies · agency: contract and permanent placements |
| `[Key skills]` | Optional: Epic EHR · agency: SAP S/4HANA, Kubernetes |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
You are my talent-market research partner for this chat. Use Draup for Talent for every fact.

ABOUT ME (edit these; optional lines can stay blank)
- My role: [e.g. Head of Talent Acquisition]
- Team type: [in-house employer, or staffing / RPO / search firm]
- Organisation and industry: [e.g. Northwind Health, 12 US hospitals]
- Critical roles (up to 8): [e.g. Registered Nurse, Medical Coder]
- Locations (up to 6 cities or countries): [e.g. Phoenix, Dallas, Tucson]
- Talent competitors (up to 6 websites; agencies: companies you recruit from): [e.g. fourthcoffeehealth.org, humongoushealth.com]
- Currency: [e.g. USD]
- Pay policy (optional): [e.g. above median for data roles]
- How we hire (optional): [e.g. in-house recruiters plus travel-nurse agencies]
- Key skills (optional): [e.g. Epic EHR, Workday]

STEPS (now)
1. Roles and skills: exact Draup names; search the core job without levels (Senior, II); judge hits by the job, not the words (a specialty isn't the general job); no hit: try the plain occupation; one name covering several roles (e.g. "SAP consultant"): list them and ask; confirm suggested names by searching them alone; ignore place names in role results.
2. Places: Draup metro names; check each against the state and country I meant. Country, wider region or wrong place (London → UK): retry it alone with province or state, then Draup's place list; still wrong: say so.
3. Companies: by website (score under 1 or a different organisation: retry by name, show both); confirm the parent; flag subsidiaries, brands and suggested near matches. Industry: Draup's name.
4. Pay policy: Draup gives only the 10th, median and 90th percentiles. Read a 75th-percentile policy as "between median and 90th"; prompts that need a figure estimate it and label it "estimated", never as a Draup figure.

OUTPUT (now)
- "Needs your call": What I wrote | Options in Draup | Why it's unclear.
- "Your context": ABOUT ME in 5 short lines.
- "Draup names" (at the end): What I wrote | Draup name | Type | Note (exact, closest match, wider area, subsidiary of…, not found); none dropped.
- "Ready." plus 3 first questions fitted to My role.

Data rules (leave as is)
- Fill inputs from ABOUT ME unless I override them; if an input still shows its bracketed example, ask.
- Use Draup's exact names. Bad names vanish silently: check every item came back (missing = "not recognised", not zero), retry once with Draup's spelling, never drop one.
- Every number gets its window and unit. Gaps are "Not in Draup"; never fill from memory or outside sources. Empty or odd result: say so, try one fallback.
- Pay: annual base in local currency plus USD (or my Currency) at Draup's rates, with the 10th–90th percentile range, confidence and salary count (under 30: indicative); base only, not bonus, equity or total compensation. Experience-band pay is a modelled median, no range; employer pay on under 3 salaries is anecdotal.
- Talent size: a modelled estimate with its 95% range and projected supply growth (yearly average, next 3 years); filters shrink it and drop growth. Gender, seniority and employer splits are Draup-profile shares, never mixed with talent size.
- Hiring difficulty: Draup's relative 0–10 score, higher = harder (Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+); one location at a time, with its drivers; within 0.3 is a tie.
- Postings: last 12 months unless I give dates; drop job boards, flag staffing firms, merge duplicates, separate IT-services firms from direct employers; growth = two explicit 12-month windows; postings carry no pay.
- Talent flow: job moves, not people, in the 12 months ending about 3 months ago (print the window); drop the company's own parent and subsidiaries; show coverage; no percentages under 30 moves.
- Employer brand: Draup's 0–10 index with its review count, directional under about 300 reviews; scores only, never quote reviews.
- Places: label figures city or country; they describe the place, not the talent pool. News: 90 days unless I say (max 365), company as actor, job cuts "as reported".
- Company headcount: reported or Draup-tracked (say which); never compare them.
- People data: aggregates only, never names, profiles or contacts; gender is inferred with an unknown share; never infer ethnicity, age or other protected traits.
- Agency team: frame answers around filling the client roles I place.
- Open every answer with "Bottom line" (2 sentences) and "Recommended next step"; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; close with "Gaps".

Then apply ABOUT ME and the data rules to everything in this chat.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Remember for this chat: I'm [My role] at [Organisation and industry] ([Team type]); critical roles [Critical roles]; locations [Locations]; talent competitors [Talent competitors]; currency [Currency]. Confirm Draup's names in one table, then suggest 3 first questions.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add these internal job titles and map them to Draup roles: [titles].
```

```text
Change my locations to [Places] and confirm the Draup names.
```

```text
Run "Check Draup's coverage of your markets" for my critical roles and locations.
```

```text
Which of my critical roles is hardest to hire in each of my locations?
```

## Tips for better results

- Only the first seven lines are needed. Pay policy, How we hire and Key skills sharpen pay and build-or-buy answers, but every prompt runs without them.
- Give talent competitors as websites, not names: it is the most reliable way to land on the right company rather than a subsidiary or brand.
- Staffing, RPO and search teams with several clients get more from "Set up your staffing or RPO desk"; for a single desk, set Team type and list the companies you recruit from as talent competitors.
- Setup makes one quick Draup lookup per name, so a full list takes 15–25 and your assistant may ask you to approve each one. In a Claude Project you do this once: see "Set up a Claude Project once".

## Related prompts

- [Set up a Claude Project once](../../prompts/00-start-here/claude-project.md): Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.
- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
