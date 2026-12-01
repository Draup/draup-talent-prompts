[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How peers invest in learning

> **A dated, side-by-side view of what up to three peers are investing in for learning: their learning and reskilling priorities, the learning platforms Draup detects and the learning partners they work with, grouped into shared themes for your academy plan.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the annual academy or L&D strategy refresh, before choosing a learning platform or delivery partner, or when leadership asks what peers are doing on reskilling. Use "What's on a company's HR agenda" for one company's full HR priorities, "A company's HR tech stack" for every HR system at one company, and "How our people rate learning vs peers" for employees' view of learning. | L&D & Skills, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Business context, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Peers]` | contosotelecom.com, thephonecompany.com, thephonecompany.net |
| `[Our company]` | Optional: contosotelecom.com |
| `[Focus]` | Optional: reskilling for cloud and AI |
| `[Context]` | Optional: choosing a learning platform next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my learning-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Peers: [up to 3 company websites, e.g. contosotelecom.com, thephonecompany.com, thephonecompany.net — skip if you ran the start-here prompt]
- Our company (optional): [website, e.g. contosotelecom.com, to set us beside the peers]
- Focus (optional): [e.g. reskilling for cloud and AI; default: all learning]
- Context (optional): [e.g. "choosing a learning platform next year"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Say which names were used.
2. Priorities: pull each company's Human Resources priorities that list Learning & Development as a work area (up to 10). Draup attaches that work area to most HR priorities, so keep only those whose name or description is about reskilling, upskilling, training, academies, education partnerships or certifications; list the rest under Detail as "hiring or leadership priorities with a learning tag". For each kept one give: name, one-line summary in your words, source (earnings call or news) and calendar month. Newest first; drop items over 18 months old (editable default) and say how many. Focus matches first.
3. Technology: pull each company's tech-stack products for the Learning & Development work area (up to 50; the list is sorted by product type, so a shorter pull silently cuts off content libraries, virtual classrooms and simulators). If exactly 50 come back, say the list may be cut and offer the rest. Keep High or Medium usage with last evidence within 18 months (the rest under Detail). Group: learning platform (learning management or experience platform), content library, course authoring, virtual classroom, coaching, digital adoption, language learning, other (put science or engineering software tagged as learning, such as simulation tools, here and never call it a learning platform). Ignore the confidence score.
4. Partners: pull each company's vendors with active Learning & Development engagements (up to 10): name, engagement count, delivery locations, relationship type. Mark Specialist if Learning & Development is its only work area with this company, otherwise Generalist (it delivers other kinds of work too).
5. Use cases, tools and providers attached to a priority are linked by work area, not confirmed parts of it: never report a use case as a company programme; name a provider only if step 4 lists it.
6. Group kept priorities into up to 4 themes (e.g. cloud and AI reskilling; network skills; leadership; redeployment). Status, first match wins: Shared (2+ companies), Fading (newest evidence over 12 months old), Single.
7. If I gave our company, repeat steps 2–4 for us (4 more lookups; with 3 peers, offer this as a second pass to stay near 12): platforms in common, and Shared themes where we show no priority.

OUTPUT
- Bottom line: 2 sentences: what peers invest in for learning and what it means for our academy plan.
- Recommended next step: one action (who, what, by when) and the dated evidence behind it.
- "Peer learning moves": Company | Newest learning priority (month, source) | Main learning platforms (usage) | Learning partners (count; top 2, Specialist or Generalist). One row per company.
- "Shared themes": Theme | Companies | Newest evidence (month) | What it means for our academy. Up to 4 rows, Shared first.
- Us vs peers (if asked): one line each for platforms in common and themes we lack.
- Gaps: no learning budgets, hours, completion, catalogues or contract values; quiet programmes never reach earnings calls or news; a detected product shows use, not a contract. Check vendor references before shortlisting.
- Detail: every kept priority, the grouped product list, the partner list and what you dropped.

RULES
- No learning priority in Draup means "no learning priority found in earnings calls or news", never "does not invest in learning".
- For each type, first match wins: two or more products at High or Medium usage = "dual stack or migration under way" (name them); exactly one at High or Medium = "main platform" (give its usage); none at High or Medium = "no main platform detected".
- Count a vendor once per company.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used.
- Date every item (e.g. "news, Sep 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount or spend.
- Company financial and priority labels follow the company's fiscal calendar: translate fiscal quarters to calendar months.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Peers], show dated learning and reskilling priorities, learning platforms Draup detects (by usage) and learning partners with active engagements, grouped into shared themes; focus on [Focus] and compare with [Our company] if given.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the full learning technology list for the peer whose platform choice looks most like ours, with first and last evidence dates.
```

```text
Run "How our people rate learning vs peers" for the same companies.
```

```text
Vet the top Specialist learning partner with "Vet a staffing, RPO or IT vendor".
```

```text
Turn the shared themes into a one-page benchmark for our L&D steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Priorities announced on earnings calls usually signal funded programmes; news items can be lighter announcements.
- Generalist vendors often deliver learning inside a wider outsourcing deal, so they rarely make a good benchmark for a specialist academy partner.
- Ask your peer network which platform carries their technical academies: usage data shows what is used, not what it is used for.

## Related prompts

- [What's on a company's HR agenda](../../prompts/13-company-workforce/hr-agenda.md): A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.
- [A company's HR tech stack](../../prompts/13-company-workforce/hr-tech-stack.md): The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.
- [People priorities of our industry's biggest employers](../../prompts/14-industry-outlook/peer-priorities.md): The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.
- [How our people rate learning vs peers](../../prompts/10-employer-brand/learning-scores.md): Your employees' learning and career-growth scores set beside up to three peers, with how much people talk about learning, the gap between learning and career progression, and one story label for your academy.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
