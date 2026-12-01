[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# AI impact one-pager for leadership

> **A one-page leadership view of how AI is reshaping hiring in your industry: AI-related job postings, their growth and share of all postings, which functions and peers lead, Draup's automation label for your key roles with reskilling options, and three moves to make.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The board or CEO asks "what does AI mean for our workforce?" and wants one page. Use "Automation exposure for a role mix" for a role-by-role skills view, "AI hiring in my industry or company" for the hiring detail behind this page, and "Redeployment memo for roles at risk" once a role is earmarked for automation. | CHRO & HR Leadership, L&D & Skills, Workforce Planner & People Analytics | Everyone | 6–10 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Key roles]` | Underwriter, Claims Adjuster, Actuarial Analyst, Customer Service Representative |
| `[Our company]` | Optional: northwindhealth.com |
| `[Peers]` | Optional: contosoinsurance.com, fabrikaminsurance.com, adatuminsurance.com |
| `[AI terms]` | Optional: default list in the prompt |
| `[Context]` | Optional: we employ 2,000 claims staff |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-strategy adviser preparing a one-page AI briefing for leadership. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Key roles: [up to 4 roles that matter most to us, e.g. Underwriter, Claims Adjuster, Actuarial Analyst, Customer Service Representative]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers (optional): [up to 3 websites, e.g. contosoinsurance.com, fabrikaminsurance.com, adatuminsurance.com — skip if you saved talent competitors]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Machine Learning, Large Language Model, LLM, Agentic AI, AI Agent]
- Context (optional): [e.g. "we employ 2,000 claims staff"]

STEPS
1. Resolve the industry and roles to Draup's exact names; say which were used.
2. AI-related postings: postings in the industry (by primary industry) mentioning any AI term, for the last 12 complete months and the 12 before, plus all industry postings for the latest 12 months. Compute growth and the AI share. Exclude job boards in steps 2 and 3.
3. For the latest 12 months of AI-related postings: the top 6 business functions and the top 8 posting companies.
4. If I gave our company or peers: one lookup for their AI-related postings and one for all their postings, same window; AI share = AI-related ÷ all postings × 100 per company. Outside the top 8, show our count beside the 8th company's. Compare shares only for companies with 300+ postings in the window (editable default); fewer = small base, unranked.
5. For each key role, one lookup: Draup's automation label, job family, and 2 peer roles at a similar level (laterals, not promotions) as reskilling destinations. No automation label: write "Not in Draup".
6. Write three moves, each tied to one number: hiring, reskilling, and role or organisation design.

OUTPUT
- Bottom line: 2 sentences: how fast AI is entering hiring in this industry and what it means for our workforce.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "AI in [Industry] hiring at a glance": AI-related postings (last 12 months); growth vs the 12 before; share of all industry postings; share in the top function.
- "Who is leading": Company | AI-related postings (last 12 months) | Type (in-house, IT services, staffing). Top 8, plus our company if given.
- "Us and peers" (if given): Company | AI-related postings | All postings | AI share %. Us first.
- "Our key roles": Role | Automation label | Job family | Reskilling options.
- "Three moves": move → number → owner.
- Gaps: what AI changes inside each job, productivity effects and our own AI adoption are not in Draup; say what to check internally.
- Detail: top 6 functions with counts; AI terms used.

RULES
- Call them "AI-related postings": a posting counts if it mentions any AI term anywhere, including "experience with AI tools". Use the same terms in both windows.
- Never turn an automation label into a job-loss forecast or a ranking; describe it as Draup's label for how digital the role already is.
- Companies are grouped by primary industry, so neighbouring sectors can appear (health insurers under insurance): say so if they dominate.
- If our company isn't in the top 8, say "not among the top 8", not "no AI hiring".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Employer lists come from job postings in the last 12 months unless I give dates: leave out job boards and aggregators, flag staffing firms and merge duplicate company names. Separate IT-services and consulting employers from companies hiring for themselves.
- Job postings: state the window on every count; growth compares two equal windows.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
One-page AI impact view for [Industry]: AI-related postings last 12 months vs the 12 before and as a share of all postings, top functions and hiring companies, automation label and reskilling options for [Key roles], three moves.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which skills appear most in AI-related postings in [Industry] over the last 12 months, and which are new compared with the 12 before?
```

```text
For [Key role], show how many of its postings mention AI terms this year versus last year.
```

```text
Build a reskilling path from [Key role] to [Peer role] using Draup's skill lists.
```

```text
Turn this one-pager into a single slide for the board. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Keep the AI term list stable from one briefing to the next; changing it changes the trend.
- Leadership often reads the share of postings more easily than raw counts; lead with the share and the growth.
- Pick roles where you employ the most people, not the most technical ones; that is where the workforce question really sits.
- Pair the automation labels with your own headcount per role to show leaders where the exposure sits.

## Related prompts

- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Automation exposure for a role mix](../../prompts/08-skills-and-roles/automation-labels.md): Your role mix grouped by Draup's automation label, with each role's two-year posting trend in your market, so you can see which exposed roles are already losing demand and where to start reskilling.
- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
