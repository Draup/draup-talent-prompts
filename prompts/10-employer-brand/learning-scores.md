[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How our people rate learning vs peers

> **Your employees' learning and career-growth scores set beside up to three peers, with how much people talk about learning, the gap between learning and career progression, and one story label for your academy.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an academy or L&D strategy review, when leadership asks whether learning is a reason people join or stay, or when you want an outside measure next to your engagement survey. Use "Employer brand vs three rivals" for the full brand comparison across all themes, and "Learning priorities for a job family" to decide what the academy should teach. | L&D & Skills, CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 2–4 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindtelecom.com |
| `[Peers]` | contosotelecom.com, thephonecompany.com, thephonecompany.net |
| `[Country or city]` | Optional: United Kingdom |
| `[Context]` | Optional: our cloud academy launched last year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my learning-culture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindtelecom.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. contosotelecom.com, thephonecompany.com, thephonecompany.net — skip if you ran the start-here prompt]
- Country or city (optional): [one academy location, e.g. United Kingdom]
- Context (optional): [e.g. "our cloud academy launched last year"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Resolve the place.
2. Pull each company's company-level brand scores, one request each: index, review count, every theme's score and weight. Keep four themes: Learning & Skill Development, Career Advancement, Leadership & Management and Innovation Culture & Projects.
3. Share of talk = theme weight ÷ the company's total weight. Solid = weight 30+ and 0.5%+ of the total; otherwise Thin (editable defaults).
4. Per company: Learning vs index = Learning − index; Learning-to-career gap = Learning − Career Advancement.
5. Per kept theme: Ahead (we beat every peer by 0.3+), Behind (every peer beats us by 0.3+), Tie (all within 0.3) or Mixed (name who we beat). Thin on either side: "thin".
6. One story label for us, first match wins (editable defaults):
   a. Not enough evidence: our Learning theme is Thin, or under 300 reviews.
   b. Learning without a path: Learning 0.3+ above our index and a Learning-to-career gap of 1.0+, with Career Advancement Solid (else skip to c).
   c. Learning is a selling point: Learning Ahead of peers, or 0.5+ above our index.
   d. Learning lags: Learning Behind peers, or 0.3+ below our index.
   e. In line: the rest.
   Note if most peers share it (industry pattern).
7. If I gave a place, pull our scores there (one request); repeat steps 3–4. Under 300 local reviews: index, Learning, Career Advancement only, directional; under 50: "too few local reviews".

OUTPUT
- Bottom line: 2 sentences: learning and career scores vs peers, and what that means for the academy.
- Recommended next step: one action (who, what, by when) and the score gap behind it.
- "Learning and career scores": Company | Index (reviews) | Learning (share of talk) | Career Advancement | Learning-to-career gap. Us first, then peers by index.
- "Where we stand": Theme | Us | Peer range | Verdict, for the four kept themes.
- Story: label, deciding numbers, peer pattern.
- Place view (if asked): local index, reviews, Learning and Career Advancement vs our company level.
- Gaps: no cut by job family, level or programme, no history or reasons; check your survey's learning items, internal fill rate and completion data. Save this table each quarter.
- Detail: kept themes per company: score, weight, share, Solid or Thin.

RULES
- Gaps under 0.3 are ties: say "no meaningful difference".
- Share of talk shows what people discuss, not what matters most; never rank a Thin theme.
- Never compare a place-level score with another company's scores.
- Scores reflect all reviewers, not only learners. A review count under a quarter of the set's largest may cover only part of the company: directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company and place came back in each answer. A missing one means Draup didn't recognise it or has no data there, not zero: say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare how employees rate learning, career advancement, managers and innovation at [Our company] versus [Peers] in Draup, with review counts, share of talk, the learning-to-career gap and a story label; add a [Country or city] view if given.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same learning and career scores for each of our main sites and flag the weakest one.
```

```text
Run "Learning priorities for a job family" for our largest job family so the academy teaches the skills employers are asking for.
```

```text
Draft three internal messages that promote our academy using the themes where we are Ahead. Check your Draup licence before publishing Draup data externally.
```

```text
Turn this into one slide for our L&D steering committee with the table and the story label.
```

## Tips for better results

- A high learning score with a much lower career score often means people value the training but cannot see where it leads: publishing the destination roles can help more than adding courses.
- Run it at company level first; local views are often thin outside the biggest countries.
- Keep the same peer set every quarter so the trend you build up yourself means something.

## Related prompts

- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Our employer-brand scorecard](../../prompts/10-employer-brand/scorecard.md): A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- [Keep the people we reskill](../../prompts/08-skills-and-roles/reskilled-retention.md): A retention-pressure call for a cohort you are reskilling into a better-paid role: the pay step-up, how hard the role is to hire, which local employers post for it and whether they already recruit from you, with three levers to keep your graduates.
- [Learning priorities for a job family](../../prompts/08-skills-and-roles/learning-priorities.md): A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
