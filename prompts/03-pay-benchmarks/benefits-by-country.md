[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Benefits norms across countries for a role

> **The benefits employers name most in job postings for one role in 2–4 countries side by side, banded as norm, common or niche within each country, sorted into global and local norms, with your own gaps per country.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're harmonising benefits across countries, entering a new country, or checking whether a global benefits standard fits local markets. Use "Benefits rivals advertise for a role" for named competitors in one place, "Benefits offered to juniors" for entry-level offers, and "Structure increase by country" for the pay side of a multi-country review. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Supply Chain Analyst |
| `[Countries]` | United Kingdom, India, Mexico |
| `[Our benefits by country]` | Optional: UK: pension, private health, 25 days leave; India: health insurance, gratuity, flexible hours |
| `[Statutory items]` | Optional: UK: pension auto-enrolment; India: gratuity, provident fund |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my global benefits analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Supply Chain Analyst]
- Countries: [2–4, in full, e.g. United Kingdom, India, Mexico]
- Our benefits by country (optional): [e.g. "UK: pension, private health, 25 days leave; India: health insurance, flexible hours"]
- Statutory items (optional): [the items you know are required by law in each country]

STEPS
1. Resolve the role and countries to Draup's exact names.
2. Per country, the benefits named in the role's postings (last 12 months), ranked by postings mentioning each.
3. Clean each list: names only (descriptions are generic); merge near-duplicates; drop junk. Flag products from another country's system (for example US-style health savings or flexible spending accounts outside the US) as "likely mis-tagged" and leave them out of rankings.
4. Band each benefit within its own country against that country's most-named benefit (editable defaults): 50%+ "norm", 20–49% "common", under 20% "niche". Most-named benefit in under 20 postings: that country is directional.
5. Take the top 10 of each country and combine them. Pattern per benefit, first match wins:
   - "Global norm": norm in every country.
   - "Local norm": norm in at least one country, not all.
   - "Widely common": common or better everywhere.
   - "Niche": the rest.
6. Our benefits, if given, per country: Have, Don't have or Unclear (not listed; add "confirm"). Gap = a Global or Local norm in that country that we Don't have. Items in Statutory items: tag "statutory (your list)", never a gap. Without that list, add once: "Leave, retirement and health items can be statutory in some countries: check locally."
7. Sort: gaps, Global norms, Local norms, then Widely common.

OUTPUT
- Bottom line: 2 sentences: what is standard everywhere, and the biggest local difference or gap.
- Recommended next step: one action, owner and date (e.g. "benefits lead confirms the India gaps with local HR by month end"), and the evidence behind it.
- "Benefits by country" table: Benefit | one column per country (rank, band). Up to 10 rows, in step 7 order; Gap and statutory tags in the cell.
- Harmonisation calls: up to 4 bullets: what to standardise globally, what to keep local, what to confirm.
- Gaps: counts are postings mentioning a benefit, not employers offering it; no values, eligibility, statutory status or uptake; check local benefits advisers. Base pay only: not bonus, equity or total compensation.
- Detail: each country's cleaned top 10 with posting counts, mis-tagged and dropped items.

RULES
- Compare countries by rank and band only; never by raw counts or percentages of postings (posting volumes differ by country).
- First pass: 1 role, 4 countries; offer more.
- Never present a benefit as statutory unless it is in my Statutory items.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings mentioning it, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Postings: last 12 months unless I give dates; leave out job boards and aggregators. Benefit lists are raw text: merge variants and drop junk before ranking the top 10.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Countries], which benefits do job postings (last 12 months) name most in each country, which are global versus local norms, and where do [Our benefits by country] fall short? Ranks, not raw counts.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Poland] and re-run the comparison.
```

```text
Run "Benefits rivals advertise for a role" in [United Kingdom] for [Tesco, Sainsbury's] to see what named rivals lead with.
```

```text
Re-run for [Data Analyst] so I can see whether the pattern holds across the family.
```

```text
Draft a one-page benefits harmonisation proposal from this. Check your Draup licence before sharing Draup data outside the company.
```

## Tips for better results

- A benefit that is a norm everywhere is usually a hygiene factor; harmonise it first and stop debating it.
- Local norms are often driven by law or tax treatment; ask local HR before you remove one to simplify the global plan.
- If one country's list is thin, try a closely related role there before drawing conclusions.

## Related prompts

- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Structure increase by country](../../prompts/03-pay-benchmarks/structure-increase.md): An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.
- [Benefits offered to juniors](../../prompts/12-campus-and-early-careers/junior-benefits.md): The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.
- [Which benefits should we lead with?](../../prompts/10-employer-brand/benefits.md): A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
