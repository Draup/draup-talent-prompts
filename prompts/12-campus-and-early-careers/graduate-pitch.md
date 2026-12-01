[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Graduate pitch against rival employers

> **The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are preparing campus talks, careers-fair stands or graduate adverts in a city where established employers dominate junior hiring. Use "Recruiter pitch card against a rival" instead for an experienced-hire pitch against one named company. Use "Check our graduate offer package" when the question is the offer itself, not the message. | Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer | In-house HR & TA | 4–6 min | Hiring demand, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Software Development Engineer |
| `[City]` | Pune |
| `[Rivals]` | Optional: northwindbank.com, fabrikamcloud.com |
| `[Our company]` | Optional: northwindhealth.com |
| `[Context]` | Optional: we can't match the biggest payers but run a rotation programme |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers employer-brand strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Software Development Engineer]
- City: [a metro area, e.g. Pune]
- Rivals (optional): [up to 3 websites to use instead of the top hirers, e.g. northwindbank.com; useful when your real rivals share your industry]
- Our company (optional): [our website if Draup tracks us, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we can't match the biggest payers but run a rotation programme"]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used.
2. Unless I named rivals: pull the top 15 employers of entry-level postings (0–2 years required) for the role in the city, last 12 months, leaving out job portals. Drop job boards and staffing firms, label IT-services firms, and take the top 3 remaining employers (tie for 3rd: take the exact company match, name the other).
3. Find each rival (and our company) by website or name and check the name returned is the company meant; if it is another organisation, a subsidiary or a loose name match, retry once, show both and ask me.
4. Pull Draup's employer-brand score for each at company level; keep only the index, review count, and sub-scores with their weights.
5. Keep the graduate-relevant sub-scores: Learning & Skill Development, Career Advancement, Compensation, Work Design & Flexibility, Team & Collaboration, Leadership & Management. Ignore sub-scores under 2% of that company's total weight (editable default).
6. For each rival find its weakest and strongest graduate-relevant area, and any area where all three are weak.

OUTPUT
- Bottom line: 2 sentences: where the main graduate rivals are weakest and the pitch that exploits it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rival scorecard": Rival | Entry-level postings, last 12 months | Brand index, 0–10 (reviews) | Weakest graduate area (score) | Strongest (score). 3 rows, plus us if given.
- "Pitch lines": 3 one-line campus messages, each tied to a named sub-score gap and to something in Context or our own scores that makes it true for us.
- Gaps: company-level scores mix all roles and countries and lean towards frontline staff at big hourly employers; no graduate-only sentiment here; check your new-joiner survey and offer-decline reasons.
- Detail: all six sub-scores per company, review counts, employers 4–15 with labels.

RULES
- Call an area "weak" only if it is at least 0.5 below that company's own index (editable default). Scores within 0.3 points are a tie: say "no meaningful difference".
- Never build a pitch line on a directional score alone.
- If our company is given, claim an advantage only where our score beats the rival's by more than 0.3; otherwise word the line as a promise we will prove, not a comparison.
- City-level scores usually rest on few reviews: offer them as a follow-up only.
- Never use reviewers' job titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, city and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates; merge duplicate company names before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [City], take the top 3 entry-level hirers (or [Rivals]), compare their employer-brand scores on learning, career growth, pay and flexibility, and give three campus pitch lines that beat them.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same rivals' scores for this city only, and say which rest on fewer than 300 reviews.
```

```text
Draft a 60-second campus talk opening built on the three pitch lines. Check your Draup licence before publishing Draup data externally.
```

```text
Which benefits do entry-level postings for this role here mention most?
```

```text
Turn the pitch lines into a careers-fair banner and two social posts. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Graduates often weigh learning and career growth above pay, so a rival's weak spot there is usually the strongest campus message.
- Lead with what you can prove, such as a rotation or mentoring programme, rather than a general claim about culture.
- Firms that post many junior roles can score well overall but poorly on flexibility or autonomy; read the sub-scores, not just the index.

## Related prompts

- [Check our graduate offer package](../../prompts/12-campus-and-early-careers/offer-check.md): A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes.
- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- [Candidate pitch versus target employers](../../prompts/07-recruiting-and-sourcing/pitch-angles.md): Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band.

*Tested live with Draup for Talent.*

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
