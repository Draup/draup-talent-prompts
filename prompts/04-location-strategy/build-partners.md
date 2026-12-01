[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Who could build our centre for us?

> **A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're weighing a build-operate-transfer arrangement, a managed centre or a partner-run start in a city instead of building it yourself. For engineering, R&D or embedded centres it also checks engineering-services firms. Use "Vet a staffing, RPO or IT vendor" for a full due-diligence scorecard on one firm, and "Can a vendor staff this role?" to test named vendors' bench for one role. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Industry ecosystem, Vendors & contingent, Hiring demand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Hyderabad |
| `[Industry]` | Insurance |
| `[Main role]` | Business Analyst |
| `[Context]` | Optional: 300-person tech and claims centre; open to build-operate-transfer |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my centre-partner analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [where the centre will be, e.g. Hyderabad]
- Industry: [your industry as Draup names it, e.g. Insurance]
- Main role: [the role you'll need most, e.g. Business Analyst]
- Context (optional): [e.g. "300-person centre; open to build-operate-transfer"]

STEPS
1. Resolve the city, industry and role to Draup's exact names.
2. Local scale: pull the 50 largest IT-services employers in the city by Draup-tracked local workforce; for engineering, R&D or embedded work, also the 50 largest product-engineering-services employers. Merge name variants and parent/subsidiary pairs.
3. Industry footprint: pull Industry's outsourcing vendors with Draup's footprint size.
4. Candidates: firms in both lists, by local workforce; keep the top 8, plus up to 2 "specialists" (industry list's top third, smaller local workforce).
5. Hiring now: pull the 20 IT-services and engineering-services companies posting most for Main role in the city in the last 12 months, job boards excluded. Merge name variants and match them to the candidates.
6. For the top 3 by fit, then industry footprint, pull each one's outsourcing profile: top customers, customer industries, top delivery cities, workloads; note whether City is a top delivery city.
7. Rate each candidate's fit (rules below).

OUTPUT
- Bottom line: 2 sentences: which firms could credibly build a centre for you here and the main risk of handing it over.
- Recommended next step: one concrete action (e.g. which 3 firms to invite to an RFI, by when) and the data point behind it.
- "Partner shortlist": Firm | Tracked workforce in city | Industry footprint (top, middle or bottom third) | Postings for Main role (12 months) | Fit. Up to 10.
- "Top 3 up close": Firm | Top delivery cities | Customer industries | Main workloads.
- Gaps: what Draup doesn't show (whether a firm offers build-operate-transfer, rates, attrition on client teams, bench available now, references) and RFI questions.
- Detail: cleaned lists, merges, firms dropped and why.

RULES
- Fit, checked in order, first match wins: Strong (top third of the city list and of the industry list, and posting for Main role); Good (in both lists and posting for Main role or in the industry list's top third); Possible (in both lists otherwise); Specialist (added in step 4). "Top third" uses each list's own cut-off from Draup (editable defaults).
- The industry footprint is Draup's worldwide measure of a firm's outsourcing work for that industry: compare firms only with each other; it is not headcount.
- Local workforce covers every function, mostly other clients' teams: never divide it by footprint or postings.
- Staffing firms, advertising or media groups and clients' own captive units are not centre builders: drop them. Flag business-process and customer-experience firms unless the centre is for operations. Customer names show who a firm works for; never present them as references.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every place, industry, role and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Outsourcing records are Draup-derived records of work with vendors, not contracts: use vendor names, footprint and workloads, not headcount.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which IT- or engineering-services firms could build a centre for us in [City]? Cross their local workforce with their [Industry] outsourcing footprint and current [Main role] postings; rate fit and show the top 3's delivery cities, customer industries and workloads.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Vet a staffing, RPO or IT vendor" on the top 2 firms.
```

```text
Which of these firms is also posting for [Second role] in [City] in the last 12 months?
```

```text
Repeat for [City B] and show which firms could serve both cities.
```

```text
Draft an RFI question list for the top 3 firms covering build-operate-transfer terms, ramp plan, attrition and transfer of staff.
```

## Tips for better results

- For engineering or embedded centres, engineering-services firms are often better builders than IT-services giants; the answer checks both.
- A large local workforce is mostly other clients' teams; ask each firm how many people it could move or hire for you in the first 6 months.
- A specialist with a smaller local team but deep industry work can be a better build-operate-transfer partner than a giant.
- Draup doesn't record which firms offer build-operate-transfer; make it the first RFI question.

## Related prompts

- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Can a vendor staff this role?](../../prompts/16-contingent-and-vendors/bench-check.md): A comparison of up to 3 vendors on one role: how many of their tracked people hold that title and where, whether they are hiring for it now, and how big the local talent pool is, so you can test a vendor's staffing claims before signing.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
