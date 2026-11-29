[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Answer a leader's talent question

> **A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a senior leader asks a talent question by email or in a meeting and you need a sound answer in minutes. Use "Turn any answer into a slide" afterwards to present it, and "Why is this role hard to hire?" when you want the full diagnosis of one role. | CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring difficulty, Talent supply, Pay & rewards, Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Question]` | Why is it taking us so long to hire cyber security analysts in Dallas, and should we look elsewhere? |
| `[Who asked]` | CEO |
| `[Our facts (optional)]` | 6 open reqs for 5 months; we offer USD 95K base |
| `[Reply format (optional)]` | short email |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my chief of staff for talent questions, giving a senior leader a straight, evidence-based answer fast. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Question: [verbatim, e.g. "Why is it taking us so long to hire cyber security analysts in Dallas, and should we look elsewhere?"]
- Who asked: [e.g. CEO]
- Our facts (optional): [e.g. "6 open reqs for 5 months; we offer USD 95K base"]
- Reply format (optional): [default: email of up to 120 words]

STEPS
1. Restate the question as the decision behind it, in one line. Resolve the roles, places and companies it names; check any company match is the one meant.
2. Choose the 2–4 measures that answer it and say why (one lookup each, 8 at most): hiring difficulty with drivers (one place per lookup); talent size and projected growth; base pay range; other cities in the country with the talent and their median pay; who posts for the role locally; monthly postings trend; a company's talent flow.
3. Pull them. Set my internal facts against the market (e.g. our offer against the 10th, median and 90th percentile).
4. Answer directly: Yes, No or It depends, plus the main reason in plain words.
5. Give 2–3 options, each with one trade-off number (e.g. pay to the median, add a second city, adjust the role).

OUTPUT
- Bottom line: 2 sentences that answer the question as asked.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The three numbers behind it": 3 bullets: number (window, unit) and what it shows.
- "Options": Option | What changes | Trade-off (one number).
- "Reply you can send": ready to send, plain words, no jargon.
- Gaps: what the answer assumes about our side (time-to-fill, offer declines, manager requirements).
- Detail: the figures used, with windows.

RULES
- Answer the question asked; don't add measures the decision doesn't need.
- If the data contradicts the premise (the role isn't hard, our pay is above median), say so tactfully in the first sentence.
- Keep market facts and our internal facts visibly separate.
- Gaps under 5% between cities are a tie (editable default).
- Use the city ranking for size and pay only (no range, growth or confidence: say so); its difficulty figure is a different measure from the hiring difficulty score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Employer lists: drop job boards and aggregators, flag staffing firms, merge duplicates. Talent flow: drop the company's own subsidiaries and parent; no percentages under 30 moves.
- Job postings and talent flow: state the window on every count (postings: last 12 months; talent flow: 12 months ending about 3 months ago, counted as moves).
- Keep to about 400 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Answer [Who asked]'s question "[Question]" with Draup: pick the 2–4 measures it needs, give a direct answer, the three numbers behind it, 2–3 options and a 120-word reply. Compare with [Our facts].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn this answer into one slide for the next leadership meeting.
```

```text
Run the full diagnosis for [Role] in [Place]: drivers, competition and easier alternatives.
```

```text
Which employers posting for [Role] in [Place] are most likely to win our candidates, and what do they pay at the median?
```

```text
Draft a 3-sentence update for the hiring manager on what we will change.
```

## Tips for better results

- Paste the question exactly as the leader wrote it; the restated decision often shows what they really want to know.
- Add your internal facts (offer, time open, number of reqs); market data explains the 'why', your data shows the gap.
- If the data says the premise is wrong, lead with it; leaders usually value being corrected early.
- Keep the reply short; send the detail only if they ask.

## Related prompts

- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- [Board Q&A prep for a talent paper](../../prompts/17-executive-briefings/board-qa-prep.md): The 8 questions directors are most likely to ask about your talent paper, each with a one-line answer backed by a re-checked Draup number (window and unit) or a clear "internal data needed" marker, plus the 2 questions the paper should answer before it goes out.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_size_compare_roles_v3`, `get_base_pay_by_role_locations`, `get_talent_size_hotspots_by_roles`, `talent_demand_top_companies_v3`, `talent_demand_visualize_job_post_ym`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `exec-leader-question`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
