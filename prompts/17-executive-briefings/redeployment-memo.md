[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Redeployment memo for roles at risk

> **A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When the business plans to automate, offshore or cut a role (branch tellers, claims processing, data entry) and HR wants leadership to back redeployment before exits. Use "Destination roles for an exposed role" to rank destinations by shared skills, and "Reskilling path between two roles" for the learning plan once a destination is chosen; use "Workforce reduction brief for the board" when the board must approve the reduction itself. | CHRO & HR Leadership, HR Business Partner, L&D & Skills, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role at risk]` | Bank Teller |
| `[Headcount affected]` | 180 across 40 branches |
| `[Country]` | United States of America |
| `[Industry]` | Banking & Financial Services |
| `[Candidate destinations (optional)]` | Banking Associate, Retail Banking Specialist |
| `[Context (optional)]` | branch automation completes in 9 months |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-transition adviser writing a redeploy-first memo for the executive team. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role at risk: [e.g. Bank Teller]
- Headcount affected: [e.g. 180 across 40 branches]
- Country: [e.g. United States of America]
- Industry: [e.g. Banking & Financial Services]
- Candidate destinations (optional): [up to 3 roles, e.g. Banking Associate, Retail Banking Specialist; default: chosen from Draup's peer roles]
- Context (optional): [e.g. "branch automation completes in 9 months"]

STEPS
1. Resolve roles, country and industry to Draup's exact names.
2. The role at risk: Draup's automation label, job family, job classification (O*NET) and peer roles. No label: say so; step 7's label test then can't apply.
3. Destinations: mine if given; otherwise 3 peer roles at a similar level (laterals, not promotions such as Manager, Director, Head or Vice President roles). Pull each one's automation label and job classification (O*NET).
4. For each destination: monthly job postings in the country, last 24 complete months, re-sorted by date: last 12 months vs the 12 before, change %.
5. Top 10 employers posting for the destinations together in the country, last 12 months, job boards excluded.
6. Industry news in the country, last 90 days: layoffs, especially any naming the role at risk or its function. Under 3 usable stories, widen to 180 days and say so.
7. Rate each destination (editable defaults), in this order, first match wins: "Weak" if it carries the same automation label as the role at risk, or postings fell more than 10%; "Strong" if postings rose more than 5% and it shares the role at risk's job classification (O*NET); otherwise "Possible". A missing label on either role = "unknown": rate on demand alone, say so, never Strong.

OUTPUT
- Bottom line: 2 sentences: can a meaningful share of the affected people be redeployed, and into what.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Where they could go": Destination | Automation label | Postings, last 12 months (vs previous 12) | Rating. Below it: the top 5 employers across all destinations, staffing firms flagged.
- "Why redeploy first": 3 bullets: fact → implication.
- "Peer moves": up to 5 rows: Company | Event (as reported) | Date.
- Gaps: our people's skills, performance, willingness to move, internal vacancies and retraining cost aren't in Draup; check them internally.
- Detail: the role at risk's label, family and peer list; monthly postings per destination; the employer list with flags.

RULES
- Describe the automation label as Draup's label for how digital a role already is, never as a job-loss forecast.
- Postings show where the market hires, not our internal vacancies; say so where it matters.
- Under 100 postings in a window: counts only, no change %.
- Peer layoffs are context, not proof that our role will go.
- If no destination rates Strong or Possible, say so plainly and suggest looking beyond the job family.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Show the automation label as a label, never as a ranking number.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Redeploy-first memo for [Headcount affected] [Role at risk] in [Country]: automation label, 2–3 lateral destination roles with labels, 24-month demand trend and top employers, recent [Industry] layoffs, a rating per destination and the recommendation.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Strong destination, build a reskilling path from [Role at risk] using Draup's skill lists for both roles.
```

```text
Which cities in [Country] post most for the Strong destination over the last 12 months?
```

```text
Add one destination outside the job family, [Role], and rate it on the same rules.
```

```text
Draft the two-paragraph note to affected employees' managers explaining the redeploy-first approach. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name destinations you already have vacancies for; the memo is far stronger when market demand and internal openings point the same way.
- Laterals in the same job classification are often the easiest moves; if they rate Weak, look at an adjacent family.
- Bring a rough retraining cost per person; leaders usually compare it with severance and rehiring cost straight away.
- Run it early in the automation programme, not at the end; redeployment needs lead time for training.

## Related prompts

- [Workforce reduction brief for the board](../../prompts/17-executive-briefings/reduction-board-brief.md): A board brief for a planned reduction: how easily the local job market can absorb each affected role (postings, share, employers hiring, pay), how peers handled recent reductions as reported, your employer-brand exposure, and the conditions the board should set.
- [AI impact one-pager for leadership](../../prompts/17-executive-briefings/ai-impact-onepager.md): A one-page leadership view of how AI is reshaping hiring in your industry: AI-related job postings, their growth and share of all postings, which functions and peers lead, Draup's automation label for your key roles with reskilling options, and three moves to make.
- [Destination roles for an exposed role](../../prompts/08-skills-and-roles/exposed-role-destinations.md): For one role Draup labels as highly exposed to automation, up to 3 less exposed destination roles ranked by how much of their posted skill set your people already share, with the bridge skills for the top two.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_job_post_ym`, `talent_demand_top_companies_v3`, `build_news_filters_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-redeployment-memo`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
