[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Build, buy or borrow a capability

> **A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a business unit asks for a new capability (for example 40 site reliability engineers) and you must decide how to source it before headcount is approved. Use "Contract or full-time for this role?" when the sourcing route is settled and you only need the employment mix for a fixed headcount, and "Map our shift to future roles" when several of today's roles could feed several future roles. | Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Pay & rewards, Roles & skills, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Capability (role)]` | Site Reliability Engineer |
| `[Location]` | Hyderabad |
| `[Headcount needed]` | 40 in 12 months |
| `[Our company website]` | northwindhealth.com |
| `[Adjacent roles (optional)]` | DevOps Engineer, Cloud Engineer |
| `[Context (optional)]` | we have 25 DevOps engineers in Hyderabad today |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Capability (role): [e.g. Site Reliability Engineer]
- Location: [one city or country, e.g. Hyderabad]
- Headcount needed: [e.g. 40 in 12 months]
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Adjacent roles (optional): [roles you could reskill from, e.g. DevOps Engineer]
- Context (optional): [e.g. "25 DevOps engineers in Hyderabad"]

STEPS
1. Resolve the role, location and adjacent roles. Find our company by website and check it is the company I meant; if it is another organisation, a subsidiary or a fuzzy match, retry by name, show both and ask me.
2. Buy: pull the role's talent size (95% range, growth per year), difficulty with drivers and base pay (median, 10th–90th percentile, confidence, salaries) in the location.
3. Build: use the adjacent roles I named, else roles my Context says we employ, else the 2 closest of Draup's related roles (skip ERP and sales roles). Pull the same size, difficulty and pay, and compare each with the target's top 15 skills from Draup's skill list (not the role description): shared and missing.
4. Borrow: resolve the nearest workload to Draup's exact workload name first (e.g. "Artificial Intelligence & Data Science", not "Artificial Intelligence"; a near-miss name returns no vendors rather than an error), then list our company's vendors active in it, sorted by engagements yourself: vendor, engagements, delivery locations, relationship type. If our company isn't in Draup, rate Borrow "not checked".
5. Rate each option and recommend a buy/build/borrow mix.

OUTPUT
- Bottom line: 2 sentences: the mix and the number that drives it.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Option scorecard": Option | Key evidence | Rating (Green/Amber/Red) | Share of plan.
- "Adjacent roles": Role (source) | Talent size | Difficulty (0–10, band) | Median base vs target | Shared (of 15) and missing skills.
- Gaps: your bench, training capacity, vendor rates, time-to-fill.
- Detail: the target role's figures; top 10 vendors.

RULES (editable defaults; first match wins)
- Buy: Red at difficulty 7+ or plan over 5% of the pool; Amber at difficulty 5–6.9 or 2–5%; else Green.
- Build: Green when an adjacent role has 3× the target's pool, 10+ shared skills and lower difficulty; Amber when it shares 7+ skills but misses the pool or difficulty test; else Red. A role from our own bench needs only the skills test. Median pay gap = rough uplift for a reskilled person.
- Borrow: Red with no active vendor; Green with 2+ vendors, or one vendor and a need under 12 months; else Amber.
- Compare the plan with yearly net supply growth (talent size × projected growth per year), a pressure gauge, not people you can hire; no growth figure = "not checked".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Vendor data counts engagements (Draup-derived records, not contracts or headcount).
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build, buy or borrow [Headcount needed] [Capability] in [Location]? Score buying (pool, growth, difficulty, pay), building (our bench or 2–3 adjacent roles: skill overlap, pay gap) and borrowing (our vendors for this work); recommend a mix.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a 90-day reskilling plan for the closest adjacent role: the missing skills in learning order and the certifications postings ask for most.
```

```text
Run the same scorecard for [Second location] and show both locations side by side.
```

```text
Which of our existing vendors deliver this workload from [Location] or nearby, and how many engagements does each have?
```

```text
Turn the scorecard into a one-page decision memo for [Business leader] with the recommended mix and its cost at median base pay.
```

## Tips for better results

- Name the adjacent roles you actually have on staff, or list them in Context; Draup's related roles come from the same job family and are often not your real bench.
- Add a Context line with your internal headcount: the build option is only as strong as the bench behind it.
- A vendor already doing this work for you is often the fastest bridge while you hire or reskill.

## Related prompts

- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Workforce plan memo for a new capability](../../prompts/17-executive-briefings/new-capability-memo.md): A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.
- [Build or buy each skill](../../prompts/08-skills-and-roles/build-or-buy.md): A build, buy or borrow call for each of up to 4 skills in one role and place, based on how much of the role's talent pool already lists the skill, how often job postings ask for it and whether that demand is rising.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `role_description_v3`, `get_core_skill_filter_options_v3`, `get_outsourcing_engagement_details`

Status: **tested live**. Prompt id: `planning-build-buy-borrow`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
