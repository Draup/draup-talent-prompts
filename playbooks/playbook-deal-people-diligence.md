[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Plan the people side of an acquisition or merger

> **Goal:** Assess the talent risks of an acquisition, merger or divestiture before signing, learn from comparable past deals and track integration after close.

**For:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics · **Time:** About 25–35 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. People due diligence for a deal

Rates integration risk for the buyer and target: momentum, capability and location overlap, culture gap, HR systems and who already recruits the target's people. Check both companies resolve to the right parent before you start. Carry forward the High-risk areas.

Open the full prompt: [People due diligence for a deal](../prompts/13-company-workforce/deal-diligence.md)

Quick version:

```text
People due diligence for [Acquirer] buying [Target]: momentum, capability and location overlap, EVP gap, core HR and recruiting systems, who recruits the target's people; each rated Low, Medium or High, overall risk and one action.
```

## Step 2. A company's acquisitions and talent impact

Lists the buyer's acquisitions over the last 1–3 years and, for the largest, hires and exits before and after each deal. Carry forward the most comparable past deal.

Open the full prompt: [A company's acquisitions and talent impact](../prompts/13-company-workforce/acquisitions.md)

Quick version:

```text
List [Company]'s acquisitions in the last [Period] with size and intent; for the 3 largest Draup tracks, compare hires and exits before and after the deal, show where leavers went, label each deal's talent impact, one action for [Why I'm looking].
```

## Step 3. Talent risk after a rival's acquisition

For that comparable deal, shows whether the acquired company's people left faster than before (integration transfers excluded) and where they went. Use it to set a realistic retention assumption and to name the employers likely to recruit the target's people.

Open the full prompt: [Talent risk after a rival's acquisition](../prompts/05-talent-competitors/acquisition-talent.md)

Quick version:

```text
After [Acquirer] acquired [Acquired company]: Draup external exits before vs after the acquisition (transfers into the acquirer removed), hires, tracked workforce, top external destinations, and whether there's a recruiting window.
```

## Step 4. Turn any answer into a slide

Turns the risk scorecard and the retention assumption into one slide for the deal team or board, with numbers re-checked. Keep deal names out of shared files until the deal is public.

Open the full prompt: [Turn any answer into a slide](../prompts/17-executive-briefings/answer-to-slide.md)

Quick version:

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

## Step 5. Is a deal's integration under way?

After close, run it monthly for the first year: whether the target's job ads are winding down, how many people have moved to the buyer and integration news, with an integration stage. Carry forward any stage that is behind plan.

Open the full prompt: [Is a deal's integration under way?](../prompts/13-company-workforce/deal-integration.md)

Quick version:

```text
Is [Acquirer]'s integration of [Target] under way since [Deal month]? Target postings before vs since, moves to the acquirer, exits, talent-acquisition leader moves (counts), news, an integration stage and one action.
```

## What you finish with

A rated people-risk scorecard for the deal, a retention assumption based on a comparable past deal, the employers likely to recruit the target's people, a monthly integration tracker and a deal-team slide.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
