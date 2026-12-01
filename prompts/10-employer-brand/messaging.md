[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Turn brand strengths into recruiting messages

> **Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing a campaign, careers-page section, job-ad template or recruiter outreach for one role and place. Use "Which benefits should we lead with?" instead when the decision is only about which benefits to feature against specific rivals. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | Employer brand, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Target role]` | Data Engineer |
| `[Place]` | Dallas-Fort Worth |
| `[Channel]` | LinkedIn ad and careers-page section |
| `[Tone]` | Optional: plain, confident, no buzzwords |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruitment-marketing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Target role: [e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Dallas-Fort Worth]
- Channel: [e.g. LinkedIn ad and careers-page section]
- Tone (optional): [e.g. plain, confident, no buzzwords]

STEPS
1. Resolve the company (check it is the one I meant; if not, retry by name, show both, ask me), role and place to Draup's exact names; say which were used.
2. Pull our brand scores for the place (its country if under 300 reviews): index, reviews, pillars, and the 18 themes' scores and weights.
3. Message candidates: Solid themes scoring 0.3+ above our index. Claims to avoid: themes 0.3+ below it, or thin.
4. Pull the benefits named in the role's postings in the place (last 12 months); rank the top 10 by postings naming each; the top 5 are table stakes.
5. Pull the top 15 employers posting the role there; keep 8, leaving us out and splitting them by type.
6. Build 3 message pillars from the strongest candidates, preferring themes this role weighs (career, learning, flexibility, pay, purpose; clinical roles: also team, well-being) over facilities or process; link a pillar to an advertised benefit only when both point the same way.

OUTPUT
- Bottom line: 2 sentences: the strongest true story we can tell this audience and the one claim we must not make.
- Recommended next step: who drafts or approves what, by when, and the score behind the lead message.
- "Message pillars": Pillar | Evidence (theme, score, weight) | Headline (8 words max) | One-line proof. 3 rows.
- Draft copy: about 80 words for an ad or 150 for a page section, in the Tone, with no Draup numbers.
- "Don't claim": up to 3 themes with their scores and why.
- "Table stakes here": top 5 advertised benefits (postings naming each) and whether a strong theme takes us beyond them.
- Gaps: what Draup lacks (our actual benefits, scores by role) and what to check internally (benefit terms, usable employee stories, legal review).
- Detail: top 10 benefits; top 8 employers, in-house vs IT services; the theme table.

RULES
- Never turn a score into a public claim ("rated 8 out of 10"); scores choose the message.
- Solid = weight 30+ and at least 0.5% of total theme weight (editable defaults). A thin strength becomes "test in interviews", never a headline.
- Benefits are advertised, not proven: say "advertised".
- Check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings naming it, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Turn [Our company]'s Draup employer-brand strengths into 3 message pillars for [Target role] in [Place]: evidence, headline, draft [Channel] copy, claims to avoid, and the benefits every rival already advertises there.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write three headline versions for A/B testing, each leading with a different pillar. Check your Draup licence before publishing Draup data externally.
```

```text
Rewrite the copy as a recruiter message to senior candidates, under 90 words. Check your Draup licence before publishing Draup data externally.
```

```text
Which rivals score higher than us on our lead pillar? Adjust the message if any do.
```

```text
Turn the 'Don't claim' list into talking points for hiring managers when candidates raise those topics.
```

## Tips for better results

- Pair each pillar with a real employee story you have permission to share: the score tells you which story, the person makes it believable.
- If the place has few reviews, the country view is usually a safer base for public messaging.
- Benefits that appear in almost every posting rarely move candidates on their own; lead with what your employees actually rate highly.

## Related prompts

- [Which benefits should we lead with?](../../prompts/10-employer-brand/benefits.md): A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.
- [Our employer-brand scorecard](../../prompts/10-employer-brand/scorecard.md): A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Draft a job description from postings](../../prompts/08-skills-and-roles/jd-draft.md): An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
