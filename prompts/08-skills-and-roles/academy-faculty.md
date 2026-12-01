[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Staff our academy's trainers and designers

> **A hire, borrow or partner call for each academy seat (subject trainers, learning designers) from trainer pool sizes, the pay gap to practitioners and the training providers already employing subject trainers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting up or expanding an internal academy and must decide who teaches: hire instructors, use internal experts or bring in a training provider. Use "How peers invest in learning" to see which learning partners peer companies actually use, and "Build or buy each skill" when the question is the learners' skills rather than the faculty. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent supply, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Location]` | United Kingdom |
| `[Subject skills]` | Kubernetes, Amazon Web Services (AWS), Microsoft Azure |
| `[Practitioner role]` | Site Reliability Engineer (SRE) |
| `[Delivery roles]` | Technical Instructor, Instructional Designer |
| `[Seats needed]` | Optional: 3 subject trainers, 2 designers |
| `[Context]` | Optional: "cloud academy opens in Q2" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my academy capability planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [where the academy delivers, e.g. United Kingdom]
- Subject skills: [up to 3 skills the faculty must teach, e.g. Kubernetes, Amazon Web Services (AWS), Microsoft Azure]
- Practitioner role: [role learners train for, e.g. Site Reliability Engineer (SRE)]
- Delivery roles: [default: Technical Instructor, Instructional Designer]
- Seats needed (optional): [e.g. 3 subject trainers, 2 designers]
- Context (optional): [e.g. "cloud academy opens in Q2"]

STEPS
1. Resolve the location, skills and roles.
2. For each delivery role, pull its postings by industry (last 12 months, job boards left out). If over half sit in education, government or unclassified postings, flag "broad or vocational pool" (editable default).
3. Pools: talent size for the delivery and practitioner roles (one lookup), then the instructor pool requiring any subject skill. Subject share = filtered ÷ base estimate. Under 30 profiles behind it: "too thin to size"; no profile count: say so, indicative.
4. Pay: one comparison of median annual base pay, delivery roles vs practitioner. Practitioner premium = practitioner median ÷ Technical Instructor median − 1.
5. Who employs subject trainers: the top 15 employers posting delivery roles with any subject skill. Type each: training provider; school or community-skilling body (context only); recruiter (flag, never a partner); employer training its own people.
6. Route each seat type, first match wins (editable defaults):
   a. Unknown: pool or pay missing.
   b. Subject trainers, practitioner-led: subject share under 5% or too thin to size. Internal experts teach with a designer, or a step-5 provider delivers. Premium 40%+ (both medians on 30+ salaries): add "hiring these trainers means near-practitioner pay; consider part-time internal faculty".
   c. Subject trainers, hire: the rest.
   d. Designers, hire in-house: pool at least 10 times the seats needed (or 500+ if I gave no seats) and pay confidence Medium or High.
   e. Designers, contract: the rest.
7. Partner longlist: providers from step 5 with 3+ postings (editable default).

OUTPUT
- Bottom line: 2 sentences: hire, borrow or partner per seat type, and the deciding number.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Delivery bench": Role | Pool (95% range; growth/yr, projected) | With subject skills | Median base pay (local, USD) | Route.
- "Who employs subject trainers": Employer | Type | Postings (12 months). Up to 8 rows, training providers first.
- "Practitioner premium": one line with both medians and the gap.
- Gaps: Draup has no trainer quality, day rates or provider prices; get quotes.
- Detail: industry mix per role, filtered estimates, pay range, salary count and confidence per role, every employer typed.

RULES
- Employer rows are postings, not headcount: never rank providers by size.
- Under 30 salaries behind a median is indicative only and never decides a route.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For an academy in [Location] teaching [Subject skills] to future [Practitioner role]s: size the trainer and designer pools, the share with the subject skills, pay against practitioners, who employs subject trainers, and hire, borrow or partner per seat.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for a second delivery city and tell me where trainers are easier to hire.
```

```text
Profile the top two training providers from the list (who they are, size and hiring trend), using "Vet a staffing, RPO or IT vendor" as the template.
```

```text
Draft a part-time internal faculty proposal for our practitioners, using the practitioner premium as the case.
```

```text
Which certifications do postings for the practitioner role ask for most? I want the faculty to hold them.
```

## Tips for better results

- General instructor roles often include vocational and further-education teaching: read the subject-skills column, not the headline pool.
- When the pay gap to practitioners is large, a blend of internal experts and one full-time designer is often cheaper than hiring subject trainers.
- Training providers that post many subject-trainer roles are both your competition for trainers and candidate delivery partners.

## Related prompts

- [How peers invest in learning](../../prompts/13-company-workforce/learning-investments.md): A dated, side-by-side view of what up to three peers are investing in for learning: their learning and reskilling priorities, the learning platforms Draup detects and the learning partners they work with, grouped into shared themes for your academy plan.
- [Build or buy each skill](../../prompts/08-skills-and-roles/build-or-buy.md): A build, buy or borrow call for each of up to 4 skills in one role and place, based on how much of the role's talent pool already lists the skill, how often job postings ask for it and whether that demand is rising.
- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Reskilling cost case for one role](../../prompts/08-skills-and-roles/reskill-cost-case.md): A first-year cost per filled seat for reskilling versus hiring into one role, built from your training cost and time to proficiency plus Draup's pay, hiring difficulty, talent pool and posting trend, ready to take to finance.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
