[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Market map for a leadership search

> **A counts-only market map for a senior search: how many people hold the leadership title in a country or metro, which employers and metros hold most of them, how settled they are, which employers are recruiting that layer now, and the senior pay band, with no names.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You've won or are pitching a retained or executive search (for example a head of data, plant director or finance director) and need the market map for the kick-off or the client update. Use "Find a leader for the new centre" when the search is tied to one candidate city for a site launch, and "Leader moves in my function at rivals" for recent moves in and out of rival leadership teams. In-house HR checking succession cover should start with "External bench for a succession plan". | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 6–10 min | Talent pool profiles, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Leadership title]` | head of data |
| `[Title variants (optional)]` | chief data officer, director of data |
| `[Exclude words (optional)]` | data protection, data centre, privacy |
| `[Place]` | United Kingdom |
| `[Minimum experience (optional)]` | 12 years |
| `[Client (optional)]` | Contoso Retail |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my executive-search researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Leadership title: [as written on profiles, e.g. head of data]
- Title variants (optional): [up to 3, e.g. chief data officer, director of data]
- Exclude words (optional): [different jobs sharing the words, e.g. data protection, data centre]
- Place: [country or metro, e.g. United Kingdom]
- Minimum experience (optional): [total years; default 12]
- Client (optional): [e.g. Contoso Retail; left out of targets]

STEPS
1. Resolve Place. Search the title and variants as written on profiles, with Exclude words removed and minimum experience applied.
2. Title check: titles match word by word, not as phrases. Judge the top 50 title rows: if over a fifth of their profiles are a different job (e.g. sales, marketing), add those words to Exclude words, rerun once and report the on-target share.
3. Where they work: current employers, top 15 after merging spelling variants and parent with subsidiary; flag recruiters, public bodies and implausible names. Work out the top 10's share; count the Client separately.
4. Where they live: top 10 metros (skip for one metro).
5. How settled: years at current employer from one distribution: median; shares under 2, 2–5 and over 8 years.
6. Who is recruiting this layer: postings for the titles in the Place, last 12 months vs the 12 before (top 25 employers each); keep the top 8 in-house with both counts.
7. Senior pay: resolve the closest Draup role by searching the title's core noun (e.g. "data" → Chief Data Officer); pull annual base in the Place (median, 10th–90th, confidence, salary count), then one try at the minimum-experience band's modelled median.

OUTPUT
- Bottom line: 2 sentences: how deep and concentrated this market is, and where to start.
- Recommended next step: one action (who, which employers, by when) and the number behind it.
- "Where the leaders are": Rank | Employer | Profiles | Share of list. Top 10, Client excluded.
- "The market in numbers": Measure | Value | Base. Rows: profiles matched; market depth; titles on target; top-10 employer share; top 3 metros; median years at employer; under 2 years; median base and 10th–90th (salaries).
- "Recruiting this layer now": top 5 in-house employers, postings, last 12 months vs prior 12.
- Gaps: profiles are a sample; no reporting lines, intent to move or notice terms; names come from your own research.
- Detail: employers 11–15; metros; title check (grouped); recruiters posting this title.

RULES
- Employers with 1–2 matching profiles are grouped as "others"; titles are grouped too, never showing a single-profile title that names an employer or unit, so no one can be identified.
- Market depth = matched profiles × on-target share (editable defaults): Deep = 200+; Workable = 50–199; Thin = under 50 (suggest variants). Top 10 employers hold 40%+ of the list = concentrated, 20–39% = mixed, under 20% = fragmented.
- Leadership pay: under 30 salaries, Low confidence, or a 10th percentile equal to the 90th = indicative only; never quote it to the client as a range.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, place and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words; top results first, then offer more.
- People data is aggregate only: no individuals' names, profiles or contacts; never infer ethnicity, nationality, age or other protected traits. Never divide one list's count by another's; shares are of Draup profiles, not of every leader.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings: remove job boards, aggregators, recruiters and search firms, and merge duplicate company names.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Counts-only market map for [Leadership title] (+ variants) in [Place], [Minimum experience]+ years: top employers and metros, title check, tenure, employers recruiting this layer now, and senior base pay. No names.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun for [Metro] only and compare its top employers with the national list.
```

```text
Show the same map for [Adjacent title], the layer below, as a bench for the search.
```

```text
Turn this into a one-page market update for the client. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Recruit from one target company" for the top employer on the list.
```

## Tips for better results

- Write titles the way leaders put them on profiles; two or three variants usually catch most of the market without much noise.
- Leadership titles share words with unrelated jobs; the title check and Exclude words keep the map honest.
- A fragmented market favours a broad research sweep; a concentrated one favours mapping a few target employers in depth.
- If the answer stops early in your chat tool, ask for one list at a time, starting with current employers.

## Related prompts

- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- [Find a leader for the new centre](../../prompts/04-location-strategy/site-leader.md): The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there.
- [Leader moves in my function at rivals](../../prompts/05-talent-competitors/function-leader-moves.md): Counts of leadership hires, exits and promotions in one function (HR and talent acquisition, engineering, product or any other) at up to 3 rivals over the last year, where departing leaders went, whether their teams followed, and what the pattern may signal. No names.
- [Compare the senior bench across cities](../../prompts/01-talent-supply/senior-bench.md): For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `visualize_job_title`, `visualize_account`, `visualize_locations`, `visualize_current_org_experience`, `talent_demand_top_companies_v3`, `search_talent_entities_v3`, `get_base_pay_compare_roles_v3`, `get_base_pay_by_role_locations`

Status: **tested live**. Prompt id: `sourcing-leadership-market-map`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
