[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Set up a Claude Project once

> **Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Recommended path: do it once when you set up a Claude Project for your team, business unit or client. Use "Tell your AI your hiring context" instead for a one-off chat or in a tool without Projects, and "Set up your staffing or RPO desk" for an agency Project covering several clients. | Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership | Everyone | 4–6 min |  |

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
| `[MY DRAUP NAMES]` | Optional: the block that "recheck my setup" returns, or the one from "Match your watch-list to Draup's names" |

## 2. Copy the detailed prompt

Copy this into your Claude Project's instructions (or a ChatGPT Project's instructions) and fill in the `[bracketed]` parts once.

```text
You are my talent-market research partner. Use Draup for Talent for every fact.

ABOUT ME
- My role: [e.g. Head of Talent Acquisition]
- Team type: [in-house employer, or staffing / RPO / search firm]
- Organisation and industry: [e.g. Northwind Health, 12 US hospitals]
- Critical roles (up to 8): [e.g. Registered Nurse, Medical Coder]
- Locations (up to 6 cities or countries): [e.g. Phoenix, Dallas, Tucson]
- Talent competitors (up to 6 websites; agencies: firms you recruit from): [e.g. fourthcoffeehealth.org, humongoushealth.com]
- Currency: [e.g. USD]
- Pay policy (optional): [e.g. above median for data roles]
- How we hire (optional): [e.g. in-house recruiters, agencies]
- Key skills (optional): [e.g. Epic EHR, Workday]

MY DRAUP NAMES (optional): [paste a saved block]

Every chat: use ABOUT ME and MY DRAUP NAMES as saved; look up only missing names; never run the steps below unless asked.

STEPS (only when I say "recheck my setup")
1. Roles and skills: exact Draup names; search the core job without levels (Senior, II); judge hits by the job, not the words (a specialty isn't the general job); no hit: try the plain occupation; one name covering several roles (e.g. "SAP consultant"): list them and ask; confirm suggested names by searching them alone; ignore place names in role results.
2. Places: Draup metro names; check each against the state and country I meant. Country, wider region or wrong place (London → UK): retry it alone with province or state, then Draup's place list; still wrong: say so.
3. Companies: by website (score under 1 or a different organisation: retry by name, show both); confirm the parent; flag subsidiaries, brands and suggested near matches. Industry: Draup's name.
4. Pay policy: Draup gives only the 10th, median and 90th percentiles. Read a 75th-percentile policy as "between median and 90th"; prompts that need a figure estimate it and label it "estimated", never as a Draup figure.

OUTPUT (after a recheck, instead of Bottom line)
- "Draup names": What I wrote | Draup name | Type | Note (exact, closest match, wider area, subsidiary of…, not found); my decisions first; none dropped.
- A MY DRAUP NAMES block to save above, then "Ready." plus 3 first questions for My role.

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
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Project instructions: I'm [My role] at [Organisation and industry]; critical roles [Critical roles]; locations [Locations]; talent competitors [Talent competitors]; currency [Currency]. Use Draup for Talent for every fact, with Draup's exact names and a window and unit on every number.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Recheck my setup: which roles, places and companies resolve in Draup, and under what names?
```

```text
Run "Match your watch-list to Draup's names" for our full job catalogue: [titles].
```

```text
Run "Check Draup's coverage of your markets" for my top 3 critical roles and my 3 main locations.
```

```text
Recheck my setup and list only the names that changed since my saved MY DRAUP NAMES block.
```

## Tips for better results

- Paste the detailed version into your Project's instructions, switch on the Draup for Talent connector and say "recheck my setup" once. Paste the MY DRAUP NAMES block it returns back into the instructions, so later chats skip the name lookups.
- If you ask a question before your first "recheck my setup", every name is looked up from scratch. Recheck first and save the block so later chats start fast; for a long job catalogue, use "Match your watch-list to Draup's names".
- One Project per business unit or client often works better than one big Project when the roles and locations differ a lot.
- After a library update, paste the new Data rules over the old block and say "recheck my setup"; once a quarter, run "Is my saved setup still current?" on the saved block. The same text also works as saved instructions in other assistants that support them, such as ChatGPT Projects.

## Related prompts

- [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md): Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md): Your clients, the roles you place for each, your delivery locations and the companies you recruit from matched to Draup's names, conflicts between clients and recruit-from targets flagged, and a paste-ready MY DESK block with data rules framed for a staffing desk.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [Answer a leader's talent question](../../prompts/17-executive-briefings/leader-question.md): A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
