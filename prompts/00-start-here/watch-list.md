[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Match your watch-list to Draup's names

> **Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have more names than the start-here prompt handles (a job catalogue, a requisition list, a competitor set), or internal titles like "Software Engineer III" that don't match Draup's names. Use "Tell your AI your hiring context" instead to set up a chat with a handful of roles and places. For specialty, contract or local titles Draup doesn't name (an ICU or travel nurse), follow up with "Stand-in roles for titles Draup doesn't name". | Recruiter & Sourcer, Workforce Planner & People Analytics, Total Rewards & Compensation, L&D & Skills | Everyone | 4–6 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles or internal job titles]` | Clinical Nurse II, Revenue Cycle Specialist, Software Engineer III, Site Reliability Engineer |
| `[Skills]` | Optional: Epic EHR, SAP S/4HANA, Kubernetes, Workday |
| `[Places]` | Phoenix, Dallas-Fort Worth, Manila, Guadalajara |
| `[Companies]` | fourthcoffeehealth.org, proseware-health.com, Kaiser Permanente |
| `[Industries]` | Optional: hospitals, banks, IT services |
| `[Context]` | Optional: titles come from our job catalogue; levels run I to IV |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles or internal job titles (up to 20): [e.g. Clinical Nurse II, Revenue Cycle Specialist, Software Engineer III, Site Reliability Engineer]
- Skills (optional, up to 10): [e.g. Epic EHR, SAP S/4HANA, Kubernetes, Workday]
- Places (up to 10 cities or countries): [e.g. Phoenix, Dallas-Fort Worth, Manila, Guadalajara]
- Companies (up to 10; websites work best): [e.g. fourthcoffeehealth.org, proseware-health.com, Kaiser Permanente]
- Industries (optional): [e.g. hospitals, banks, IT services]
- Context (optional): [e.g. "titles come from our job catalogue; levels run I to IV"]

STEPS
1. Roles: for each title, set aside levels, grades and team tags (I–IV, Senior, Lead, Principal, "Med/Surg", "EMEA") as a seniority note, then search the core job. Draup matches every word, so shorter searches work better; spell out abbreviations (RN → registered nurse) and search manager or director titles with the level too.
2. Judge each hit by the job, not the words. Reject a hit that shares words but describes a different job (e.g. a staff-nurse title landing on a nurse-consultant role). No good hit: search the occupation in plain words (e.g. "registered nurse", "medical biller"). Use a suggested name only after searching it on its own returns it as an exact match. If only skills come back, say so and offer the closest role. If one title spans several Draup roles (e.g. "SAP consultant"), list up to 5 and ask.
3. Skills: find exact Draup skill names. Where Draup splits a product into modules or editions (e.g. Workday, SAP S/4HANA), list the main options and ask which matter.
4. Places: find each Draup metro name (e.g. "Bengaluru Area, India"). Resolve cities together and check each against the state and country I meant; retry alone, with province or state, any that came back as a country, wider region or wrong place (London → UK), then search Draup's place list; still wrong: mark it "country only", "wider area" or "not found".
5. Companies: look up by website first, by name if no website, and show the match. A website match scores 1; lower, or a different organisation, means it wasn't recognised: retry by name. Show scores; mark suggested near matches. Check parent versus subsidiary or brand and ask which to keep.
6. Industries: map each to Draup's industry or sub-industry name (e.g. hospitals → Hospitals & Healthcare Services).

OUTPUT
- Bottom line: 2 sentences: how many of my items matched cleanly and how many need my decision.
- Recommended next step: the decisions to make, then where to paste the saved block.
- "Needs your call" (up to 10 rows): What I wrote | Options in Draup | Why it's unclear.
- "MY DRAUP NAMES": one plain-text block grouped as Roles, Skills, Places, Companies (website → Draup name), Industries, with level notes in brackets, ready to paste into "Tell your AI your hiring context" or "Set up a Claude Project once".
- Gaps: titles with no Draup equivalent, and what to check internally.
- Detail: "Matched": What I wrote | Draup name | Type | Match (exact, close, judgement call) | Note (level set aside, country only, subsidiary of…).

RULES
- Every item I gave appears in "Needs your call" or "Matched"; none is dropped.
- Keep levels out of the Draup role name; "Turn our job levels into experience bands" maps them later.
- Ignore place names that appear in role or skill searches.
- A matched name doesn't guarantee data in every city; to check depth, run "Check Draup's coverage of your markets".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill, place and company I asked about came back. A missing row means Draup didn't recognise the name, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup"; never fill gaps from memory.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 600 words including tables and the block. First pass: 20 items, roles first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Match these to Draup's exact names: roles or job titles [Roles or internal job titles], skills [Skills], places [Places], companies [Companies]. Set levels aside, list what needs my decision with options, then give one paste-ready MY DRAUP NAMES block.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the names you matched to my ABOUT ME and confirm.
```

```text
For the judgement calls, show Draup's description and peer roles for each option so I can decide.
```

```text
Map the next 20 titles in my list: [titles].
```

```text
Run "Check Draup's coverage of your markets" for the roles and places you matched.
```

```text
Run "Turn our job levels into experience bands" for the roles you matched and our levels I to IV.
```

## Tips for better results

- Paste titles straight from your job catalogue or requisition list; the prompt sets levels like II or Senior aside and keeps them as notes.
- Websites beat company names: a name search can land on a brand or subsidiary rather than the parent.
- Local licence titles (a vocational or practical nurse, a personal support worker) often share one Draup role; treat those "judgement call" rows as a first draft for your job-architecture or compensation team, who decide whether to pool them.
- Each name takes one quick lookup, so a 20-item list makes about 25; split a long job catalogue across a few runs.

## Related prompts

- [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md): Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- [Stand-in roles for titles Draup doesn't name](../../prompts/00-start-here/stand-ins.md): For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower cut from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.
- [Map our skills list to the market](../../prompts/08-skills-and-roles/taxonomy-map.md): Each item in your internal skills framework matched to Draup's market skill name (exact, close, partial or no market equivalent), with postings demand, the skills employers pair it with, and a short list of items to rename or retire.
- [Score a niche role Draup doesn't name](../../prompts/02-hiring-difficulty/niche-title.md): For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
