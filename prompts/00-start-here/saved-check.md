[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is my saved setup still current?

> **Every name in your saved MY DRAUP NAMES, MY DESK, MY LEVEL BANDS or STAND-INS block marked Same, Changed or Not found, the pay and talent-size refresh dates behind your roles, and an updated, dated block to paste back.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a quarter, after a library update, or when answers start saying a name wasn't recognised. Use "recheck my setup" in "Set up a Claude Project once" to rebuild names from ABOUT ME, and "Match your watch-list to Draup's names" to map new titles. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer, Total Rewards & Compensation | Everyone | 2–4 min | Pay & rewards, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Saved block]` | Roles: Registered Nurse (= RN); Healthcare Assistant (= CNA). Places: Toronto Area, Canada; Hamilton Area, Canada. Companies: sinaihealth.ca → Sinai Health |
| `[Date saved]` | Optional: August 2026 |
| `[Main place]` | Optional: Toronto |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Saved block: [paste MY DRAUP NAMES, MY DESK, MY LEVEL BANDS or STAND-INS exactly as saved, e.g. "Roles: Registered Nurse (= RN); Healthcare Assistant (= CNA). Places: Toronto Area, Canada; Hamilton Area, Canada. Companies: sinaihealth.ca → Sinai Health"]
- Date saved (optional): [e.g. August 2026]
- Main place (optional): [the place most answers use, e.g. Toronto; default: the first place in the block]

STEPS
1. Read the block: list every role, skill, place and company, with what I originally wrote (the "=" notes) where given.
2. Roles: pull talent size for all saved roles in the main place in one lookup (up to 10 a lookup). A role that comes back is still valid; note its talent-size refresh date and the growth refresh date. A role that doesn't: search the saved name alone; if it is no longer an exact match, re-resolve from what I originally wrote (judge by the job; plain occupation if needed) and mark it Changed or Not found.
3. Pay stamp: pull base pay for the saved roles in the main place in one lookup; note each role's pay update date, confidence and salary count. A role with talent size but no pay: "no pay in this place".
4. Skills: search each saved skill name alone; an exact match is Same.
5. Places: resolve the saved names together. Any that comes back different (a country, wider region or another place): check it alone in Draup's place list before marking it Changed.
6. Companies: look up each by its saved website. Same needs the identical name from an exact website match, not a loose or suggested near match; a loose or suggested near-match hit, even with the same name, is "Changed: confirm". A different name, or none: retry by name, show both, mark it Changed.
7. Level bands and stand-ins: keep the text; recheck only the roles inside them, as in step 2.

OUTPUT
- Bottom line: 2 sentences: how many saved names still hold, how many changed, and whether the data behind them has refreshed since [Date saved].
- Recommended next step: what to replace in the saved block, where to paste it, and when to check again (editable default: in 3 months or after a library update).
- "What changed" (only rows that aren't Same, up to 10): Saved name | Now in Draup | Status (Changed, Changed: confirm, Not found, no pay in this place) | What to do.
- "Data freshness" (main place): Role | Pay updated | Talent size refreshed | Pay confidence (salaries); then the growth refresh date in one line.
- Updated block: the full saved block with changes applied and today's date on top, ready to paste back.
- Gaps: names worth adding and what this check doesn't date (postings, talent flow, employer brand).
- Detail: every saved name marked Same.

RULES
- Same means the identical Draup name came back from an exact match; anything else is Changed until I confirm.
- Never drop a saved name: every one appears in "What changed" or Detail.
- Flag a pay update or talent-size refresh older than 6 months, and pay resting on under 30 salaries (editable defaults); never rank anything on a flagged figure.
- Pull no market figures beyond the two stamping lookups: this checks names and dates, not the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, place and company to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency with Draup's confidence level; base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables and the block. First pass: 20 names, roles first (about 12 lookups); offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check my saved block against Draup today: [Saved block]. Mark each role, skill, place and company Same, Changed or Not found, stamp pay and talent-size refresh dates for my roles in [Main place], and give the updated block.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-resolve the Changed names from what I originally wrote and show the options side by side.
```

```text
Stamp the same refresh dates for my roles in [Place 2].
```

```text
Show exactly which lines of my Project instructions to replace with the updated block.
```

```text
Run "Check Draup's coverage of your markets" for the roles whose pay was flagged.
```

## Tips for better results

- Keep the "=" notes (what you originally wrote) in your saved block; they let a changed name be re-resolved without asking you again.
- Put the date on your saved block; the check then shows what has refreshed since.
- A name marked Changed isn't necessarily wrong: Draup sometimes adds a closer role. Confirm before you replace it.

## Related prompts

- [Set up a Claude Project once](../../prompts/00-start-here/claude-project.md): Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.
- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Track our critical pools quarter on quarter](../../prompts/01-talent-supply/quarterly-tracker.md): A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
