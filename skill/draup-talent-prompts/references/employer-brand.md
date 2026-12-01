# Employer brand

Employer-brand scorecards, head-to-heads with rivals, and messages that play to your strengths.

## Our employer-brand scorecard

- **id:** `brand-scorecard`
- **What you get:** A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- **Use it when:** You need a baseline before an employer-brand refresh, a CHRO or board update, or a recruitment campaign. Use "Employer brand vs three rivals" instead when the question is how you compare with the companies you compete with for talent.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner
- **Time:** 1–2 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Country or city (optional) (e.g. Germany); Audience (optional) (e.g. our CHRO's quarterly people review); Context (optional) (e.g. we relaunched our careers site in March)

### Detailed prompt

```text
Act as my employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Country or city (optional): [one place to view separately, e.g. Germany or Greater London]
- Audience (optional): [who reads it, e.g. our CHRO's quarterly people review]
- Context (optional): [anything else, e.g. "we relaunched our careers site in March"]

STEPS
1. Resolve Our company by website and check the name returned is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me). Resolve the place to Draup's exact name. Say which names were used.
2. Pull the company's brand scores: 0–10 index, review count, the five pillars (Basic, Safety, Social, Self-Esteem, Self-Actualization) and the 18 themes' scores and weights.
3. If I gave a place, pull the same scores for that place only, and work out its share of the company's reviews.
4. Mark every theme Solid (weight 30+ and at least 0.5% of the view's total theme weight) or Thin (below either, or missing). Using Solid themes only, pick the 3 highest and 3 lowest scores, and the 3 themes with the most weight (what employees talk about most).
5. Put each Solid theme in a box by comparing its score with the company index (0.3+ above or below; closer is In line) and its weight with the median Solid weight: Lead with (above, high weight), Hidden strength (above, low weight), Fix first (below, high weight), Watch (below, low weight).

OUTPUT
- Bottom line: 2 sentences: the index and review base, the biggest strength and the weak spot that matters most, and what that means for hiring.
- Recommended next step: one concrete action (who does what, by when) tied to the top "Fix first" or "Lead with" theme, and the score that justifies it.
- "Scorecard": Pillar | Score (0–10) | Strongest theme | Weakest theme | Thin themes. 5 rows, sorted by score.
- "Where to act": Box | Themes (score, weight). 4 rows; In line under Detail.
- Place view (if asked): index, reviews, share of company reviews (over 20%: say the company figure leans on it), and up to 3 themes 0.3+ points away from company level.
- Gaps: what Draup lacks (review dates, so the scores are all-time and can rest on reviews many years old; history; scores by job family or level; reasons) and what to check internally (engagement survey, exit interviews, offer-decline reasons).
- Detail: all 18 themes: Theme | Pillar | Score | Weight | Solid or Thin.

RULES
- Gaps under 0.3 points are ties; the two Solid cut-offs are editable defaults.
- A theme's weight shows what employees talk about most, not what matters most to the business. Never rank Thin themes.
- If the place has under 300 reviews, show its index and pillars only, mark it directional and skip its theme rankings; under 50 reviews, write "too few local reviews" instead of an index (editable defaults).
- Index 0 or no reviews: write "Not in Draup" and stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build an employer-brand scorecard for [Our company] from Draup: index and review count, five pillars, three strongest and three weakest themes, what employees talk about most, and a [Country or city] view if given.
```

### Follow-ups

- Now compare these scores with our three biggest talent competitors.
- Compare our brand across our main sites and show which one lags.
- Turn the 'Lead with' themes into three recruitment messages for our careers page. Check your Draup licence before publishing Draup data externally.
- Which of our 'Fix first' themes is also where our biggest talent competitor scores higher?
- Write a 120-word summary of this scorecard for [Audience].

### Tips

- If most of your people work in one country, add it as the place: the company figure blends reviews from every country you operate in, and the biggest one often dominates.
- A parent's scores can include reviews from its subsidiaries and acquired brands; if you recruit under a separate brand, check whether Draup lists it as its own company.
- The 'Fix first' box often makes the best brief for an EVP workshop: low scores on the themes employees raise most.
- Draup shows current scores without history; "Quarterly brand tracker snapshot" gives you a dated table to compare next time.

## Quarterly brand tracker snapshot

- **id:** `brand-tracker`
- **What you get:** One dated, paste-ready table of the employer-brand score, review count, five pillars and top "Fix first" theme for you and up to five peers, with the change since the snapshot you last saved.
- **Use it when:** You report employer brand every quarter or half-year and need the same compact table each time, because Draup shows current scores without history. Use "Our employer-brand scorecard" instead for a full read of one company, and "Employer brand vs three rivals" to analyse where you win and lose theme by theme.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Peers (e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com (up to 5; the first pass runs 3)); Last snapshot (optional) (e.g. paste the table this prompt gave you last quarter); Context (optional) (e.g. for the Q1 people report)

### Detailed prompt

```text
Act as my employer-brand reporting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Peers: [up to 5 websites, e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com; the first pass runs 3 — skip if you ran the start-here prompt]
- Last snapshot (optional): [paste the tracker table this prompt gave you last time]
- Context (optional): [e.g. "for the Q1 people report"]

STEPS
1. Resolve each company by website and check each is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me); say which names were used. If the pasted snapshot uses a different name for a company, say so before comparing.
2. Pull company-level brand scores for us and the first 3 peers, one company per request: index, reviews, the five pillars (Basic, Safety, Social, Self-Esteem, Self-Actualization) and the 18 themes' scores and weights. Offer to run the remaining peers next.
3. Fix-first theme per company: among its Solid themes scoring 0.3+ below its own index with weight at or above its median Solid weight, the one with the most weight; none qualifies: write "none".
4. If I pasted a last snapshot, compare each company with it. Change label, first match wins: "Not comparable" = company missing from the snapshot, or its review count fell by 10%+ (the data was rebuilt); "Up" = index +0.3 or more; "Down" = index −0.3 or more; else "No meaningful change" (show the raw difference). Apply the same 0.3 test to each pillar.
5. Rank companies by index. Companies within 0.3 points of each other are tied; say so rather than ranking them.

OUTPUT
- Bottom line: 2 sentences: where we rank, the biggest change since the last snapshot (or "first snapshot"), and what it means for next quarter's employer-brand plan.
- Recommended next step: who acts on what by when, and the figure behind it.
- "Brand tracker, [today's date]": Company | Index (0–10) | Reviews | Fix-first theme (score) | Change. Us first, then by index. A plain table, ready to paste into a tracker.
- What changed: up to 3 lines on pillar moves of 0.3+ since the last snapshot, or "none".
- Gaps: what Draup lacks (history, reasons behind changes, scores by role or level); check internally engagement-survey trends and hiring outcomes over the same period.
- Detail: "Pillars, [today's date]": Company and its five pillar scores, ready to paste; each company's Solid-theme count and median Solid weight.

RULES
- Use only scores pulled today and figures I pasted; never estimate a past score.
- Company-level scores only, for every company, every time; a city or country view never goes into the tracker.
- Solid = weight 30+ and at least 0.5% of that company's total theme weight; the 0.3 change band and the 10% review-drop test are editable defaults.
- Say "improved" or "declined" only for an Up or Down label; smaller moves are "no meaningful change".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current" and date the snapshot today. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a dated brand tracker for [Our company] and [Peers]: Draup index, reviews, five pillars and each company's Fix-first theme in one paste-ready table, with the change since [Last snapshot] if I paste it.
```

### Follow-ups

- Run the remaining peers and add them to the tracker table.
- Run "Our employer-brand scorecard" for the company whose index moved most.
- Turn the tracker into a one-slide summary for our CHRO's quarterly people review. Check your Draup licence before publishing Draup data externally.
- Which peers have our strongest theme as their Fix-first theme? Suggest how recruiters could use that.

### Tips

- Save each snapshot where your team can find it; the Change column only works if you paste the last one back in.
- Keep the same peers from quarter to quarter: swapping peers changes your rank without anything changing in the market.
- Employer-brand scores move slowly on large review bases, so "no meaningful change" is a common and honest answer for a quarter.
- A sharp fall in a company's review count often follows a merger or a renamed company; restart that company's series rather than compare.

## Employer brand vs three rivals

- **id:** `brand-head-to-head`
- **What you get:** A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- **Use it when:** Before an EVP refresh, a competitive-hiring push or a leadership review of why candidates choose others. Use "Recruiter pitch card against a rival" instead when a recruiter needs talking points against one named rival this week, and "Rivals whose people we can win" when you need a ranked sourcing target list.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Rivals (optional) (e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com (blank = Draup's talent flow picks them)); Country (optional) (e.g. Germany); Context (optional) (e.g. we keep losing offer-stage engineers)

### Detailed prompt

```text
Act as my competitive employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Rivals (optional): [up to 3 websites, e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com; blank = talent flow picks them — skip if you ran the start-here prompt]
- Country (optional): [narrow the talent-flow pick to one country, e.g. Germany]
- Context (optional): [e.g. "we keep losing offer-stage engineers"]

STEPS
1. Resolve each company by website and confirm each is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me); say which names were used.
2. If I gave no rivals, pull our talent flow by company (Country if given; 12 rows), ranked by total moves both ways; drop our own parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, and take the top 3.
3. Pull brand scores for us and each rival, one company per request: index, reviews, pillars, and the 18 themes' scores and weights.
4. For each theme, work out our score minus each rival's; a gap counts only if the theme is Solid on both sides, else "thin".
5. Label each theme: Clear win (we beat every rival by 0.3+), Clear loss (every rival beats us by 0.3+), Mixed, or Tie.
6. Rival to position against: most moves out from us (talent-flow rivals), otherwise the one beating us on the most Solid themes.

OUTPUT
- Bottom line: 2 sentences: our index rank, the theme that most separates us from rivals, and what it means for hiring.
- Recommended next step: one action (who, what, by when) and the gap that justifies it.
- "Head-to-head": Company | Index (0–10) | Reviews | Standout strength | Standout weakness (Solid theme furthest from the group average). Us first, then by index.
- "Where we win and lose": Theme | Us | Best rival (name, score) | Gap | Verdict (Mixed: who we beat). Up to 8 rows: Clear wins and losses, then Mixed by largest gap to any rival; no ties. If nothing is Clear, say so.
- Talent-flow rivals: moves in, out and net, window printed.
- Gaps: what Draup lacks (scores by role or level, history, decline reasons) and what to check internally (offer-decline reasons, exit interviews).
- Detail: pillars and all 18 themes (score, weight) per company.

RULES
- Gaps under 0.3 points are ties. Solid = weight 30+ and at least 0.5% of that company's total theme weight. Bulk move = 100+ moves one way, under 10% back (likely an acquisition, divestiture or outsourcing deal): set aside, say so. All editable defaults.
- Compare company-level scores only, never a city or country view.
- A rival under 300 reviews stays in; mark its comparisons directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Our company]'s Draup employer-brand scores with [Rivals] (or our top 3 talent-flow rivals): index, reviews, pillars, clear theme wins and losses, and which rival to position against.
```

### Follow-ups

- Build a "Recruiter pitch card against a rival" for the rival we lose most people to.
- Turn our clear wins into three recruitment messages. Check your Draup licence before publishing Draup data externally.
- Run the same comparison for [City], using each company's scores there.
- Run "Quarterly brand tracker snapshot" for us and these rivals so I can track the change next quarter.
- Is our brand the reason we lose people to [Rival]? Check the talent moves and the theme gaps.

### Tips

- Leave Rivals blank the first time: the companies you actually swap people with are often not the ones leadership names.
- Four companies means four large lookups; if your AI runs short of room, run two rivals at a time.
- A rival's lead on a theme employees talk about a lot usually matters more than a bigger lead on a thin one.
- Large peers in one industry (IT services, hospital systems) often sit within a few tenths of each other on the overall index; the theme gaps and a city view usually say more.

## Rivals whose people we can win

- **id:** `brand-win-rivals`
- **What you get:** A short, ranked list of the companies you already hire from whose employees rate them lowest on the themes you are strongest on, with the theme to pitch and the hiring evidence for each, ready to hand to sourcers.
- **Use it when:** You are planning a sourcing push or campaign and need to decide which competitors' employees to approach first. Use "Recruiter pitch card against a rival" instead when you already know the one rival and need a talk track, and "Employer brand vs three rivals" for a strategic comparison with no sourcing angle.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Country (optional) (e.g. Canada); Job family (optional) (e.g. Software Developers); Context (optional) (e.g. we need 60 backend engineers by June)

### Detailed prompt

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Country (optional): [one country, e.g. Canada]
- Job family (optional): [e.g. Software Developers; blank = all]
- Context (optional): [e.g. "we need 60 backend engineers by June"]

STEPS
1. Resolve Our company by website (confirm it is the parent company I meant; if not, retry by name, show both, ask me) and match Job family to our company's exact Draup job-family name; say which names were used.
2. Pull our talent flow by company (Country and Job family if given; 12 rows), sorted by moves into us. Drop our parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, keep the top 3 sources.
3. Pull our brand scores (index, reviews, pillars, the 18 themes' scores and weights): the Country view if it has 300+ reviews and we also operate elsewhere, else company-level; say which. Our strengths = Solid themes 0.3+ above our index.
4. Pull each source's brand scores at the same level as ours, one per request.
5. For each source, find its win themes: our strengths where we beat it by 0.3+, Solid on both sides. Rank by number of win themes, then total gap.
6. Verdict per source, first match wins: "Unknown" = under 300 reviews or a strength theme missing (never ranked first); "Target first" = 2+ win themes and 10%+ of all moves into us in the rows pulled; "Target" = at least 1 win theme; "Hard sell" = none.

OUTPUT
- Bottom line: 2 sentences: the source to target first, the theme likely to resonate there, and what it means for sourcing.
- Recommended next step: who sources where, by when, the lead theme, and the moves-in figure behind it.
- "Where to source": Source | Moves in / out | Win themes (ours vs theirs) | Verdict. Up to 3 rows, best first, window printed.
- Pitch lines: one candidate-friendly sentence per Target source on its top win theme; no scores, no criticism.
- Gaps: what Draup lacks (scores by role or level, why individuals move); check internally recent hires' sources and offer declines.
- Detail: our strengths; each source's 18 themes next to ours; flow rows removed and why.

RULES
- Solid = weight 30+ and at least 0.5% of that view's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Compare like with like (all company-level or all the same country); never mix.
- Write "likely to resonate", never "will switch". A Hard-sell top source still sends us people for reasons scores miss (pay, schedule, location).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves in, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Of the companies [Our company] already hires from ([Country], [Job family]), which have employees rating them lowest where we are strongest? Rank the top 3 sources by Draup brand gaps, with the theme to pitch for each.
```

### Follow-ups

- Build a "Recruiter pitch card against a rival" for the Target-first source.
- Write a 90-word outreach message for people at [Source] that leads with our top win theme. Check your Draup licence before publishing Draup data externally.
- Run the same ranking for the next 3 sources by moves into us.
- Which cities do most of our hires from [Source] come from? Split the moves by location.

### Tips

- Run it with a job family when you can: the companies feeding one team often differ from the company-wide list.
- Review counts don't follow company size: a large source can rest on few reviews, so check the count before trusting a gap.
- A source you already hire many people from is a proven channel; a win theme there often lifts response rates more than opening a new one.
- Country narrows the talent flow; if nearly all your people are in that country, the company-wide brand view says the same with fewer lookups.

## Employer brand in one city

- **id:** `brand-city`
- **What you get:** How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.
- **Use it when:** You are growing a site, offer acceptance in one city is slipping, or a local leader asks how the brand lands there. Use "Compare our brand across our sites" instead to rank several of your own locations, and "Position our brand in a new city" when you have too few local reviews to read.
- **Best for:** Talent Acquisition Leader, Location Strategy & GCC, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. northwindhealth.com); Place (e.g. Phoenix); Local rivals (optional) (e.g. humongoushealth.com, bluesyonderhealth.com); Context (optional) (e.g. offer acceptance for nurses in Phoenix fell this year)

### Detailed prompt

```text
Act as my local employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com; agency: the client employer — skip if you ran the start-here prompt]
- Place: [one city, metro area or country, e.g. Phoenix]
- Local rivals (optional): [up to 2 websites of employers we compete with there, e.g. humongoushealth.com, bluesyonderhealth.com]
- Context (optional): [e.g. "offer acceptance for nurses in Phoenix fell this year"]

STEPS
1. Resolve the companies by website (check each is the company I meant; if not, retry by name, show both, ask me) and the place to Draup's exact name (e.g. Phoenix → Phoenix, Arizona Area, United States); say which names were used.
2. Pull our brand scores for the place only: index, reviews, pillars, the 18 themes' scores and weights; note missing themes.
3. Pull our company-wide scores and work out the place's share of our reviews.
4. Under 300 reviews in the place: also pull our country scores, use them as the main comparison and keep city figures directional.
5. Pull each local rival's scores for the same place, one company per request (several in one request blend into one score).
6. Compare: the place vs company-wide for us (themes that differ by 0.3+), then us vs each local rival in the place (themes Solid in both views, see rules).

OUTPUT
- Bottom line: 2 sentences: how the brand lands in the place compared with company-wide and with local rivals, and what it means for local hiring.
- Recommended next step: one concrete action for the local recruiting or site leader (who, what, by when) and the score that justifies it.
- "Local scores": Company and view | Index (0–10) | Reviews | Strongest pillar | Weakest pillar. Rows: us in the place, us company-wide, us in the country (if pulled), each rival in the place.
- "What's different here": Theme | Us here | Us company-wide | Best local rival (name, score) | Read (local strength, local weak spot or tie, with the gap). Up to 6 rows, largest reliable gaps first.
- Gaps: what Draup lacks (local scores by role or site, history, reasons) and what to check internally (local offer-decline reasons, site engagement scores, recent local hires' feedback).
- Detail: the full theme table for each view.

RULES
- Under 300 reviews or under 6 Solid themes in the place (ours or a rival's): index and pillars only, marked directional, no theme rankings. Under 50 reviews: write "too few local reviews" instead of an index and fall back to the country (editable defaults).
- A theme counts only if it has weight 30+ and at least 0.5% of total theme weight in both views compared; a missing theme is "Not in Draup", never zero.
- Gaps under 0.3 points are ties (editable default).
- Never compare a city score with another company's company-wide score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
How does [Our company]'s employer brand land in [Place]? Compare our local Draup scores with company-wide and with [Local rivals] there, and flag anything resting on too few reviews.
```

### Follow-ups

- Run the same check for [second city] so I can compare the two markets.
- Which employers post the most [Role] jobs in [Place] right now?
- Draft a one-paragraph local careers-page intro that leads with our strongest local theme. Check your Draup licence before publishing Draup data externally.
- Now run "Compare our brand across our sites" for all our main locations.

### Tips

- City views often rest on a few hundred reviews or fewer; treat a big local swing as a question to investigate, not a verdict.
- Use the metro or city name rather than a suburb; Draup scores metro areas and countries.
- Pick local rivals by who your candidates actually choose; your recruiters' offer-decline notes are a good source.

## Position our brand in a new city

- **id:** `brand-new-city`
- **What you get:** For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there.
- **Use it when:** You are opening a site, entering a new city or starting to recruit somewhere your own local reviews are too thin to read. Use "Employer brand in one city" instead when you already have 300+ local reviews and want to see how your brand lands there.
- **Best for:** Talent Acquisition Leader, Location Strategy & GCC, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com · agency: your client's website); City (e.g. Manchester); Target role (e.g. Data Engineer); Local rivals (optional) (e.g. two employer websites; blank = Draup picks the top local posters); Context (optional) (e.g. 150-person hub opening in Q3)

### Detailed prompt

```text
Act as my employer-brand strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com; agency: the client employer — skip if you ran the start-here prompt]
- City: [e.g. Manchester]
- Target role: [e.g. Data Engineer]
- Local rivals (optional): [up to 2 websites; blank = top local posters]
- Context (optional): [e.g. "150-person hub opening in Q3"]

STEPS
1. Resolve the company (confirm it is the parent company I meant; if not, retry by name, show both, ask me), the role and the city to Draup's exact names; say which were used.
2. Pull our brand scores for the city; 300+ reviews there: stop and suggest "Employer brand in one city". Otherwise our base is our country view (index, reviews, pillars, themes), or company-level if the country has under 300 reviews.
3. No local rivals given: pull the top 15 employers posting the role in the city, merge an employer's sites, remove us, job boards and staffing or search firms (judge by name), and take the top 2 companies hiring for themselves; resolve each by website (names can be shared).
4. Pull each rival's brand scores for the city, one company per request; under 300 reviews or under 6 Solid themes there, use its country view instead and label it.
5. Label each theme Solid in our base and at least one rival view, first match wins (thin rival themes are unknown): Shared weakness = all under 6.0; Open position = we beat both rivals by 0.3+; Crowded = a rival beats us by 0.3+; else Tie. Missing themes are "Not in Draup".

OUTPUT
- Bottom line: 2 sentences: the open position we can claim, where local rivals are stronger, and what it means for launch messaging; say our scores are not local.
- Recommended next step: who drafts the local positioning, by when, and the score behind it.
- "Local field": Company and view | Index (0–10) | Reviews | Strongest pillar | Weakest pillar. Rows: us (city), our base, each rival.
- "Where we can stand out": Theme | Us | Rival A | Rival B | Label. Up to 6 rows, Open positions first.
- Gaps: what Draup lacks (how the city will see us, scores by role, local pay); check internally with local staff and partners.
- Detail: the cleaned posting-employer list (postings, flags, merges); each view's 18 themes (score, weight).

RULES
- Solid = weight 30+ and at least 0.5% of that view's total theme weight; all cut-offs are editable defaults.
- Under 300 reviews in any view: index and pillars only, marked directional; under 50, write "too few reviews" instead of an index.
- Scores never go into public copy.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Job postings cover about the last 12 months. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
We're starting to recruit [Target role] in [City], where [Our company] has few reviews. Compare our country-level Draup brand scores with the 2 local employers posting the role most, and find the open position we can claim.
```

### Follow-ups

- Draft a 120-word launch post for our careers page in [City] built on the open position. Check your Draup licence before publishing Draup data externally.
- Who else posts [Target role] jobs in [City]? Show the next 10 employers after cleaning.
- Run the same check for [second city] so we can compare where our story is easier to tell.
- What base pay does the market show for [Target role] in [City]?

### Tips

- Recruitment agencies often dominate posting lists in cities with few direct employers; naming local rivals yourself can save a lookup.
- Local views for rivals often rest on under 300 reviews; their country view is usually the fairer comparison with yours.
- Treat the open position as a hypothesis to test in your first months of interviews, then rerun once you have local reviews.

## Compare our brand across our sites

- **id:** `brand-sites`
- **What you get:** A ranking of your own locations by employer-brand score, showing which site lags the company, on which themes, and how much review evidence sits behind each one.
- **Use it when:** You run several hubs or a capability-centre network and want to know where the brand is weakest before planning site-level fixes or local campaigns. Use "Employer brand in one city" instead when you care about one place and how you compare with local rivals there. Use "Where to focus brand campaigns" when you want to pick cities by where you lose people to local rivals.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com); Sites (optional) (e.g. Seattle, Bengaluru, Kraków, Manila (blank = our largest sites in Draup)); Context (optional) (e.g. Manila attrition is our biggest worry)

### Detailed prompt

```text
Act as my people-analytics partner for employer brand. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Sites (optional): [up to 5 cities or countries, e.g. Seattle, Bengaluru, Kraków, Manila; blank = our largest Draup sites — skip if you ran the start-here prompt]
- Context (optional): [e.g. "Manila attrition is our biggest worry"]

STEPS
1. Resolve the company by website (check it is the company I meant; if not, retry by name, show both, ask me) and each site to Draup's exact place name (e.g. Manila → National Capital Region, Philippines); say which names were used.
2. If I gave no sites, pull our key locations across all business functions (ask for about 25 rows: each site repeats once per function), de-duplicate by metro and keep the 5 largest by Draup-tracked site workforce. Show each site's tracked workforce and tag (headquarters, capability centre).
3. Pull our company-wide brand scores: index, reviews, pillars, the 18 themes' scores and weights.
4. Pull the same scores for each site, one site per request (several places in one request blend into one score); record review counts and missing themes.
5. For each site, work out the index gap to company-wide and the 2 themes furthest below and 1 furthest above company level (Solid themes only, see rules).
6. Rank sites by index; flag any under 300 reviews as directional.

OUTPUT
- Bottom line: 2 sentences: which site lags most and on what, and what it means for retention and hiring.
- Recommended next step: one action for that site's leader or HRBP (what, by when) and the gap behind it.
- "Sites ranked": Site | Index (0–10) | Reviews | Gap to company | Biggest weak theme. Company-wide row first.
- "What drags each site down": Site | Themes below company (site vs company score) | Theme above company | Evidence (Solid or Directional). One row per site.
- Gaps: what Draup lacks (site scores by function or level, history, reasons) and what to check internally (site engagement survey, regretted attrition, exit interviews).
- Detail: site-by-theme scores and weights; tracked site workforce.

RULES
- Under 50 reviews: no index; write "too few reviews". Under 300: index and pillars only, marked directional (editable defaults).
- A theme gap counts only if it is 0.3 points or more and the theme is Solid at the site: weight 30+ and at least 0.5% of the site's total theme weight (editable defaults).
- Tracked site workforce often undercounts headquarters; never compute reviews per employee from it.
- Review volume does not follow site size; say so when a large site has few reviews.
- A site with over 20% of our reviews skews the company figure: also compare it with the other sites (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Site figures are Draup-tracked site workforce, not official headcount.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank [Our company]'s sites ([Sites], or our 5 largest in Draup) by employer-brand score: index, reviews, gap to company-wide, and the themes dragging each site down.
```

### Follow-ups

- For the weakest site, compare our scores there with two local employers we lose people to.
- Show talent moves in and out of [weakest site] over the last 12 months of talent-flow data.
- Draft a one-page brief for [site leader] on the two themes to fix first.
- Repeat this by country for our five biggest countries.

### Tips

- Name your sites yourself if you know them; Draup's largest tracked sites can miss small or new offices.
- Large, established sites with few reviews are common; the score can still start a conversation, but pair it with your own survey.
- Run it twice a year and keep the output: Draup shows current scores only, not history.

## Where to focus brand campaigns

- **id:** `brand-campaign-cities`
- **What you get:** The two cities where a local employer-brand or retention campaign is most likely to pay back: where you lose the most people, which local employer takes the biggest share, and whether its employees rate it higher than yours on themes your people talk about.
- **Use it when:** You have one brand or retention budget and several locations, and need to pick where to spend it. Use "Compare our brand across our sites" instead to rank your own sites by score with no rival angle, and "Employer brand in one city" once you have picked the city.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, Location Strategy & GCC, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com); Cities (optional) (e.g. Charlotte, Chicago, Milwaukee (blank = the 3 metros where we lose the most people)); Country (optional) (e.g. United States of America); Job family (optional) (e.g. Software Developers); Context (optional) (e.g. one regional campaign budget for next year)

### Detailed prompt

```text
Act as my employer-brand investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Cities (optional): [up to 3, e.g. Charlotte, Chicago, Milwaukee; blank = where we lose most people]
- Country (optional): [e.g. United States of America]
- Job family (optional): [e.g. Software Developers; blank = all]
- Context (optional): [e.g. "one regional campaign budget"]

STEPS
1. Resolve the company by website (wrong organisation, subsidiary or loose name match: retry by name, show both, ask me), cities to Draup metro names, Job family to our Draup job-family name; say which were used.
2. Pull our talent flow by metro (Country and Job family if given; 10 rows). No cities given: take the 3 with the most moves out, skipping country or "remote" rows.
3. Per city, pull our talent flow by company in that metro (8 rows, by moves out); drop our own units (parent, subsidiaries, same brand), job boards and bulk moves; merge duplicates. Top destination = the local rival; note its share of our moves out there.
4. Pull our and the rival's brand scores for the city, one company per request (index, reviews, pillars, 18 themes); count each view's Solid themes; list themes the rival leads by 0.3+, Solid in both.
5. Verdict per city, first match wins: "Directional" = either view under 300 reviews or under 6 Solid themes (index and pillars only); "Campaign pays back" = the rival takes 5%+ of our moves out and leads on 2+ themes; "Worth testing" = it leads on 1+; "Not a brand problem" = none.
6. Fund 2 cities: Campaign pays back, then Worth testing, more moves out first; if fewer qualify, say so and never pad.

OUTPUT
- Bottom line: 2 sentences: the cities to fund (or why fewer) and the theme each campaign should lead on.
- Recommended next step: who briefs which local leader by when, and the moves-out figure and theme gap behind it.
- "Where we lose people": City | Moves out / in | Local rival (share of our moves out) | Verdict. Up to 3 rows, window printed.
- "Theme gaps": City | Theme the rival leads (theirs vs ours) | Our weight. Up to 6 rows, funded cities first.
- Gaps: what Draup lacks (why people leave, campaign costs); check internal exits by site and offer declines.
- Detail: flow rows kept and removed; each city view's index, reviews, Solid-theme count.

RULES
- Solid = weight 30+ and 0.5%+ of the view's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back: set aside, say so. All editable defaults, as are the 5% share and 6-theme gate.
- City views compare only with city views; a thin city stays Directional.
- Under 30 moves out to the rival: counts only, no share; at best "Worth testing".
- Write "consistent with", never "because".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city, job family and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once, and if still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where should [Our company] spend its brand budget? For our top 3 metros by people lost ([Country], [Job family]), find the local employer taking most of them and its Draup brand lead over us; pick the 2 cities to fund.
```

### Follow-ups

- Run "Employer brand in one city" for [City] so I can plan the campaign message.
- Build a "Recruiter pitch card against a rival" against the local rival in [City].
- Run the next 3 cities by moves out.
- Turn the two funded cities into a 200-word budget request for our CHRO.

### Tips

- Losing many people in a city you are also growing fast is normal; the share going to one local rival is usually the better signal.
- Local rivals' city views often rest on a few hundred reviews; if a city comes back Directional, a short survey of recent leavers can stand in.
- Add a job family when one team drives most exits: the local rival for nurses or engineers is often not the company-wide one.
- In big metros people leave for many employers at once; a rival taking even a small share can still be the clearest campaign target.

## Turn brand strengths into recruiting messages

- **id:** `brand-messaging`
- **What you get:** Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere.
- **Use it when:** You are writing a campaign, careers-page section, job-ad template or recruiter outreach for one role and place. Use "Which benefits should we lead with?" instead when the decision is only about which benefits to feature against specific rivals.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Target role (e.g. Data Engineer); Place (e.g. Dallas-Fort Worth); Channel (e.g. LinkedIn ad and careers-page section); Tone (optional) (e.g. plain, confident, no buzzwords)

### Detailed prompt

```text
Act as my recruitment-marketing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Target role: [e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Dallas-Fort Worth]
- Channel: [e.g. LinkedIn ad and careers-page section]
- Tone (optional): [e.g. plain, confident, no buzzwords]

STEPS
1. Resolve the company (check it is the one I meant; if not, retry by name, show both, ask me), role and place to Draup's exact names; say which were used.
2. Pull our brand scores for the place (its country if under 300 reviews): index, reviews, pillars, and the 18 themes' scores and weights.
3. Message candidates: Solid themes scoring 0.3+ above our index. Claims to avoid: themes 0.3+ below it, or thin.
4. Pull the benefits named in the role's postings in the place (last 12 months); rank the top 10 by postings naming each; the top 5 are table stakes.
5. Pull the top 15 employers posting the role there; keep 8, leaving us out and splitting them by type.
6. Build 3 message pillars from the strongest candidates, preferring themes this role weighs (career, learning, flexibility, pay, purpose; clinical roles: also team, well-being) over facilities or process; link a pillar to an advertised benefit only when both point the same way.

OUTPUT
- Bottom line: 2 sentences: the strongest true story we can tell this audience and the one claim we must not make.
- Recommended next step: who drafts or approves what, by when, and the score behind the lead message.
- "Message pillars": Pillar | Evidence (theme, score, weight) | Headline (8 words max) | One-line proof. 3 rows.
- Draft copy: about 80 words for an ad or 150 for a page section, in the Tone, with no Draup numbers.
- "Don't claim": up to 3 themes with their scores and why.
- "Table stakes here": top 5 advertised benefits (postings naming each) and whether a strong theme takes us beyond them.
- Gaps: what Draup lacks (our actual benefits, scores by role) and what to check internally (benefit terms, usable employee stories, legal review).
- Detail: top 10 benefits; top 8 employers, in-house vs IT services; the theme table.

RULES
- Never turn a score into a public claim ("rated 8 out of 10"); scores choose the message.
- Solid = weight 30+ and at least 0.5% of total theme weight (editable defaults). A thin strength becomes "test in interviews", never a headline.
- Benefits are advertised, not proven: say "advertised".
- Check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings naming it, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Turn [Our company]'s Draup employer-brand strengths into 3 message pillars for [Target role] in [Place]: evidence, headline, draft [Channel] copy, claims to avoid, and the benefits every rival already advertises there.
```

### Follow-ups

- Write three headline versions for A/B testing, each leading with a different pillar. Check your Draup licence before publishing Draup data externally.
- Rewrite the copy as a recruiter message to senior candidates, under 90 words. Check your Draup licence before publishing Draup data externally.
- Which rivals score higher than us on our lead pillar? Adjust the message if any do.
- Turn the 'Don't claim' list into talking points for hiring managers when candidates raise those topics.

### Tips

- Pair each pillar with a real employee story you have permission to share: the score tells you which story, the person makes it believable.
- If the place has few reviews, the country view is usually a safer base for public messaging.
- Benefits that appear in almost every posting rarely move candidates on their own; lead with what your employees actually rate highly.

## Does brand explain losing people to rivals?

- **id:** `brand-attrition-rival`
- **What you get:** Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- **Use it when:** Exits to one rival are climbing, or leadership asks why so many people go to a particular employer. Use "Employer brand vs three rivals" instead for a general brand comparison not tied to who you are losing people to. Use "Brand problem or pay problem?" when you already know the rival and role and must choose between a pay review and a brand campaign.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com); Rival (optional) (e.g. relecloud.com (blank = talent flow decides)); Job family (optional) (e.g. Software Developers); Country (optional) (e.g. United States of America); Context (optional) (e.g. regretted engineering exits doubled)

### Detailed prompt

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rival (optional): [website, e.g. relecloud.com; blank = talent flow decides]
- Job family (optional): [e.g. Software Developers]
- Country (optional): [e.g. United States of America]
- Context (optional): [e.g. "regretted engineering exits doubled"]

STEPS
1. Resolve companies by website (confirm each is the parent company I meant; if not, retry by name, show both, ask me) and match Job family to our company's exact Draup job-family name; say which names were used.
2. Pull our talent flow by company (Job family and Country if given), sorted by moves out (12 rows); drop our parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, keep the top 5 destinations.
3. Pull our total exits and exit rate (same window and filters), and coverage (tracked workforce at window end vs reported headcount).
4. Test up to 2 destinations: the Rival if given (even outside the top 5), plus the top destination.
5. Pull company-level brand scores for us and each destination: index, reviews, pillars, the 18 themes' scores and weights.
6. For each, list themes where it beats us by 0.3+, Solid on both sides, ordered by our weight.
7. Verdict per destination, first match wins: under 300 reviews = "Directional"; leads on 2+ of our 5 highest-weight Solid themes = "Brand gap likely part of it"; leads on none = "Brand gap unlikely"; else "Mixed" (editable).

OUTPUT
- Bottom line: 2 sentences: who we lose most people to, whether brand plausibly explains it, and what it means for retention.
- Recommended next step: one retention action (who, what, by when) on the top theme gap, and the moves-out figure behind it.
- "Where people go": Destination | Moves out | Moves in | Net | Tested? Top 5, window printed.
- "Why they might go": Destination | Theme where they lead (their score vs ours) | Our weight | Verdict. Up to 6 rows.
- One line: total exits and exit rate (window printed) and coverage.
- Gaps: what Draup lacks (individual reasons, offers, recent months); check internally exit interviews, regretted attrition and counter-offers.
- Detail: the full theme comparison; the flow table.

RULES
- Brand gaps make a reason plausible, not proven: write "consistent with", never "because".
- Under 30 moves out to a destination: counts only, brand test directional. Solid = weight 30+ and at least 0.5% of total theme weight. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Tracked profiles above reported headcount: say the counts are built differently; rates are indicative.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage uses the whole company, never a filtered slice; warn if under 30%. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Who do we lose most people to, and does employer brand explain it? Show [Our company]'s top destinations ([Job family], [Country]), then compare our Draup brand themes with [Rival] and the top destination.
```

### Follow-ups

- Split the moves out to [Destination] by city to see where it's happening.
- Run the same check for [another job family] to see whether the pattern holds.
- Draft a retention brief for our [function] leaders on the top theme gap, in under 200 words.
- Run "Brand problem or pay problem?" for [Role] in [City] against [Destination] to rule pay in or out.

### Tips

- Run it with and without a job family: a company-wide pattern can hide one team's problem, and the reverse.
- A destination that leads only on pay-related themes often points to a compensation review rather than a brand campaign.
- Talent flow is built from profiles, so treat it as a strong signal of where people go, not a complete register of leavers.
- A large one-way flow to a single employer is often an acquisition or outsourcing deal moving a team, not a talent competitor; check before acting on it.

## Brand problem or pay problem?

- **id:** `brand-pay-or-brand`
- **What you get:** For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- **Use it when:** Exits to one rival keep coming up for one role and leadership is debating a pay review against a brand or retention campaign. Use "Does brand explain losing people to rivals?" instead to find which employers you lose people to and test brand across several of them, and "Which benefits should we lead with?" when the question is the benefits line-up.
- **Best for:** Talent Acquisition Leader, Total Rewards & Compensation, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. northwindhealth.com · agency: your client's website); Rival (optional) (e.g. fourthcoffeehealth.org (blank = the employer we lose most people to in the metro)); Role (e.g. Registered Nurse); Metro area (e.g. Charlotte); Context (optional) (e.g. nurse exits to the rival doubled this year)

### Detailed prompt

```text
Act as my total-rewards and employer-brand advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Rival (optional): [one website, e.g. fourthcoffeehealth.org; blank = our top local destination]
- Role: [e.g. Registered Nurse]
- Metro area: [one metro, not a country, e.g. Charlotte]
- Context (optional): [e.g. "exits to the rival doubled"]

STEPS
1. Resolve the companies by website (wrong organisation, subsidiary or loose name match: retry by name, show both, ask me), the role and the metro; say which were used.
2. Pull our talent flow by company in the metro (12 rows, by moves out); drop our own units and bulk moves; merge duplicates. No Rival given: take the top destination. Record moves with the Rival.
3. Pull market base pay for the role in the metro (median, 10th–90th, confidence, salaries), then base pay by employer, keeping only our row and the Rival's.
4. Pay gap = Rival's median minus ours, as % of ours. Pay signal, first match wins: "Unknown" = a row missing, under 30 salaries, or equal to the market median; "Behind" = Rival 5%+ higher; "Ahead" = we are 5%+ higher; else "Level".
5. Pull company-level brand scores for both, one per request. "Brand gap" = the Rival leads by 0.3+ on 2+ of our 5 highest-weight Solid themes other than Compensation. Note Compensation separately.
6. Verdict, first match wins: Behind = "Pay problem" (add "brand too" with a Brand gap); Brand gap = "Brand problem" (add "confirm pay internally" if Unknown); Unknown with the Rival 0.3+ higher on Compensation = "Pay problem likely"; Unknown = "Unclear"; else "Neither: look at schedules, location, role design".

OUTPUT
- Bottom line: 2 sentences: the verdict and what to fund (pay review, brand campaign or neither).
- Recommended next step: who does what by when, and the deciding figure.
- "Pay": Employer | Median base pay (local, USD) | Salaries | Gap to market. Us, the Rival, then the market (10th–90th, confidence).
- "Brand": Theme | Us | Rival | Gap | Our weight. Compensation first, then up to 5 themes the Rival leads.
- Gaps: what Draup lacks (bonus, shift pay, why people leave); check our pay, offer declines, exit interviews.
- Detail: moves with the Rival (in, out, net, window); flow rows removed; both companies' themes.

RULES
- Compensation ratings are sentiment, not pay levels.
- Solid = weight 30+ and 0.5%+ of total theme weight; gaps under 0.3 are ties; bulk move = 100+ moves one way, under 10% back (set aside, say so). These and the 5% and 30-salary cut-offs are editable defaults.
- Under 30 moves with the Rival: counts only. Write "consistent with", never "because".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, role and place came back. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Show how many salaries each employer figure rests on; under 30 is indicative only.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Metro area], is losing people to [Rival] a pay problem or a brand problem? Put Draup employer base pay and the market range next to the brand themes where [Rival] leads [Our company]; give one verdict.
```

### Follow-ups

- Show the market base pay for [Role] in [Metro area] by experience band so I can see where our range falls behind. Base pay only: not bonus, equity or total compensation.
- Run the same check against our second-biggest destination in [Metro area].
- Build a "Recruiter pitch card against a rival" against [Rival] for [Role].
- Draft a 200-word note for our CHRO recommending a pay review, a brand campaign or neither, with the two figures behind it.

### Tips

- Employer pay in Draup rests on reported salaries: large local employers usually have enough, smaller ones often don't, so check the salary count before reading the gap.
- Run it for the metro where the exits happen; pay by employer across a whole country mixes very different local markets.
- A "Neither" verdict is useful too: exits that neither pay nor brand explain often trace to schedules, commute or role design, which exit interviews can confirm.
- Before asking for budget on a "Pay problem" verdict, check your own offer and pay data; Draup shows base pay only.

## Which benefits should we lead with?

- **id:** `brand-benefits`
- **What you get:** A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.
- **Use it when:** You are refreshing job-ad templates, a benefits page or a recruiter script for a role where rivals compete on perks. Use "Turn brand strengths into recruiting messages" instead when you want the full message and copy, not just the benefits line-up.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com · agency: your client's website); Role (e.g. Store Manager); Rivals (e.g. fabrikamgoods.com, tailwindtraders.com); Place (optional) (e.g. United States of America); Context (optional) (e.g. we added paid parental leave)

### Detailed prompt

```text
Act as my total-rewards advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com; agency: the client employer — skip if you ran the start-here prompt]
- Role: [e.g. Store Manager]
- Rivals: [2 websites, e.g. fabrikamgoods.com, tailwindtraders.com — skip if you ran the start-here prompt]
- Place (optional): [country or metro area, e.g. United States of America]
- Context (optional): [e.g. "we added paid parental leave"]

STEPS
1. Resolve the companies (check each is the one I meant; if not, retry by name, show both, ask me), role and place to Draup's exact names; say which were used.
2. Count all rivals' postings for the role in one request (last 12 months, Place if given); under 30 is anecdotal.
3. For each rival, pull the benefits in those postings as shares of its role postings, banded against its most-named benefit (many ads list none): 80%+ of that = standard block, 20–79% = frequent, under 20% = targeted (editable defaults).
4. Pull the market-wide list for the role (Place if given).
5. Pull company-level brand scores for us and each rival (one per request); keep five themes' scores and weights: Core Benefits, Well-being & Leave, Work Design & Flexibility, Compensation, Learning & Skill Development.
6. Map benefits to themes where obvious: health and retirement → Core Benefits; leave → Well-being & Leave; flexible or remote work → Work Design & Flexibility; training and tuition → Learning & Skill Development; bonuses → Compensation.
7. Call each area, first match wins: Don't lead = we trail a rival by 0.3+, or our theme is thin (still list rivals' standard ones); Match = a rival advertises it as a standard block; Lead with = we beat every rival by 0.3+ (Solid both sides: weight 30+, 0.5%+ of theme weight); else Optional.

OUTPUT
- Bottom line: 2 sentences: the area to lead with (or none), the one we must match, and what it means for our ads.
- Recommended next step: one action (who updates what, by when) and the data behind it.
- "Benefit line-up": Benefit area | Rival A | Rival B | Market rank | Call. Rival columns: share of postings, last 12 months; up to 8 rows.
- "How employees rate it": Theme | Us | Rival A | Rival B. 5 rows, scores 0–10, review counts in the header.
- Targeted offers: each rival's targeted benefits and the gaps they hint at.
- Gaps: what Draup lacks (benefit values, eligibility, uptake); check internally our terms, cost and legal review.
- Detail: each rival's cleaned benefits (counts, shares); market top 10.

RULES
- Benefits are advertised, not proven; use names, not descriptions.
- Country-specific benefits count only in that country.
- Compensation ratings are not pay levels.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "postings naming it, last 12 months"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Job postings cover about the last 12 months unless I give dates; count a rival's own postings only.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role], which benefits should [Our company] lead with? Compare what [Rivals] advertise in their postings (standard vs targeted) with how employees rate our benefits, flexibility, pay and learning in Draup.
```

### Follow-ups

- Rewrite our job-ad benefits section for [Role] using this line-up, under 70 words. Check your Draup licence before publishing Draup data externally.
- Repeat the rival benefit pull for [Metro] only to see whether offers change locally.
- Run the same line-up for [second role].
- What base pay does the market show for [Role] in [Place]?

### Tips

- Look hardest at targeted benefits: a perk a rival adds to only some of its ads often shows where it struggles to hire.
- A benefit everyone advertises still belongs in your ad; candidates notice when it is missing.
- Benefit patterns differ a lot between frontline and corporate roles, so run one role at a time.
- A rival whose ads rarely list benefits isn't targeting the few it names; check its careers site before reading too much into small shares.

## Recruiter pitch card against a rival

- **id:** `brand-pitch-card`
- **What you get:** A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- **Use it when:** A recruiter is approaching candidates at a specific competitor, or a finalist is weighing your offer against theirs. Use "Employer brand vs three rivals" instead for a strategic comparison across several competitors.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. northwindhealth.com · agency: your client's website); Rival (e.g. fourthcoffeehealth.org); Role (e.g. Registered Nurse); Place (optional) (e.g. Dallas-Fort Worth); Context (optional) (e.g. the rival pays sign-on bonuses)

### Detailed prompt

```text
Act as my recruiting coach. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com; agency: the client employer — skip if you ran the start-here prompt]
- Rival: [one website, e.g. fourthcoffeehealth.org]
- Role: [e.g. Registered Nurse]
- Place (optional): [city, metro area or country, e.g. Dallas-Fort Worth]
- Context (optional): [e.g. "the rival pays sign-on bonuses"]

STEPS
1. Resolve both companies by website (confirm each is the parent company I meant; if not, retry by name, show both, ask me) and the place to Draup's exact names; say which were used.
2. Pull brand scores for both (index, reviews, pillars, 18 themes' scores and weights), for the Place if set; if either has under 300 reviews there, use company-level for both and say so.
3. Sort Solid themes, first match wins: Shared weakness (both under 6.0), Our edge (we lead by 0.3+), Their edge (they lead by 0.3+), else Tie.
4. Pull talent moves with the rival (Place's country if given): joined us from it, left us for it. Keep only the rival's own row.
5. Write the card: up to 3 pitch points from Our edge, ordered by our weight (under 3: add high-scoring ties as "we match them"; an edge on a theme below our index is "better than there", never a headline); for each Their edge, an honest reframe (what we offer instead, or a question to ask); for each Shared weakness, an acknowledgement, not a sell.

OUTPUT
- Bottom line: 2 sentences: the strongest reason a rival's candidate should talk to us, and the topic to handle carefully.
- Recommended next step: the recruiter's next-call move (one question, one point) and the score behind it.
- "Pitch card": Point | What to say (one candidate-friendly sentence, no scores) | Evidence (theme, ours vs theirs). Up to 3 rows.
- "Handle with care": Their edge or Shared weakness | Honest response. Up to 4 rows.
- "Likely objections": 3 likely objections (pay, flexibility, growth), each answered in one sentence from the scores, or "check with the hiring manager" if the data can't support it.
- "Movement between us": joined us from them, left us for them, net, window printed.
- Gaps: what Draup lacks (the rival's offer, employer pay for this role, team culture; scores and moves cover all roles); check internally our offer range, sign-on policy and the manager's selling points.
- Detail: both companies' theme scores and weights.

RULES
- The card is for the recruiter: never tell a candidate a score or say "employees rate us higher". Sell what we offer; never criticise the rival.
- Solid = weight 30+ for either company and at least 0.5% of its total theme weight. All cut-offs are editable defaults.
- Staffing or search firms: present it as the client's case; the client approves every claim first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a recruiter pitch card for [Role] candidates at [Rival]: our 3 strongest honest reasons from Draup brand scores, topics to handle with care, answers to likely objections, and moves between [Our company] and [Rival].
```

### Follow-ups

- Turn the pitch card into a first message under 90 words to a [Role] at [Rival]. Check your Draup licence before publishing Draup data externally.
- Which other employers do people from [Rival] most often move to?
- What's the market base pay for [Role] in [Place], so I can handle the pay objection?
- Build the same card against [second rival].

### Tips

- Lead with your edge on a theme employees talk about a lot: a small lead on a big topic lands better than a big lead on a niche one.
- When the rival is ahead on something candidates care about, acknowledging it often builds more trust than avoiding it.
- Agencies: share the card with your client first; the client should confirm each point reflects the team the candidate would join.
- Set the Place when both companies are large there: the local view can show gaps the company-wide scores hide.

## News that could hurt our employer brand

- **id:** `brand-news`
- **What you get:** A 90-day read of layoffs, restructuring, centre openings, hiring plans and HR leadership news about you and up to two talent rivals, with the stories candidates are most likely to raise and an honest recruiter answer for each.
- **Use it when:** Before a hiring push or campus season, or when recruiters say candidates keep asking about something in the news. Use "Recruiter pitch card against a rival" instead when you need a full talk track against one competitor, and "Our employer-brand scorecard" for how employees rate you overall.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. fabrikam.com · agency: your client's website); Rivals (optional) (e.g. cohoindustrial.com, fabrikammotors.com); Window (optional) (e.g. last 90 days (up to 365)); Context (optional) (e.g. campus season starts in January)

### Detailed prompt

```text
Act as my employer-brand risk monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Rivals (optional): [up to 2 websites, e.g. cohoindustrial.com, fabrikammotors.com — skip if you ran the start-here prompt]
- Window (optional): [default 90 days; up to 365]
- Context (optional): [e.g. "campus season starts in January"]

STEPS
1. Resolve each company by website (confirm it is the parent company I meant; if not, retry by name, show both, ask me); say which names were used.
2. One request per company: Draup news in the window on layoffs, restructuring, centre openings, large hiring plans and HR or leadership changes, with the company named.
3. Clean each list (see the news rule; same-name companies count as mis-tagged) and bucket each story by content, not tag: Cuts and restructuring, Growth and hiring, Leadership and HR, Legal or reputation, Other.
4. Rate each of our stories, first match wins: High = cuts, restructuring, legal or immigration issues touching the roles or countries we hire in; Medium = any other cut, restructuring or legal item; Positive = hiring, new centres or learning investment; Low = the rest.
5. Pull our company-level brand scores once (index, reviews, theme scores and weights). For each High or Medium story, name the theme the worry maps to (cuts → Work Environment & Safety; pay freezes → Compensation; restructuring → Career Advancement) and our score.

OUTPUT
- Bottom line: 2 sentences: the story candidates will most likely raise, whether our brand data helps answer it, and what it means for hiring.
- Recommended next step: who briefs recruiters on what, by when, and the story behind it (headline, outlet, date).
- "Our news": Date | Headline (short) | Bucket | Impact | Theme (our score). Up to 8 rows, High first, then newest.
- "Rivals' news": Rival | Story (date) | Bucket | What it means for us (recruit from them, or expect questions). Up to 3 rows per rival.
- "Recruiter answers": one honest, factual sentence per High story, marked "check with comms first" if disputed or unfolding.
- Gaps: what Draup lacks (social-media sentiment, internal announcements, outlets it doesn't track); check internally comms' approved lines and the real scope of any cuts.
- Detail: every kept story with outlet and date; dropped stories and why.

RULES
- If sources give different job-cut numbers, show both; never add a number a story doesn't give.
- Never name individuals: describe leaders by role (e.g. "the new HR head").
- A rival's cuts are a recruiting opening only if they touch roles we hire; say which, or say "unclear".
- Brand scores are overall ratings, not reactions to a story: never link a score to a news item as cause.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "news, last 90 days"; "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Scan Draup news from the last 90 days for [Our company] and [Rivals]: layoffs, restructuring, centre openings, hiring and HR leadership moves. Flag what candidates will ask about and give recruiters an honest answer for each.
```

### Follow-ups

- Turn the recruiter answers into a one-page FAQ for our recruiting team.
- Which roles were affected by [Rival]'s cuts, and how many people in those roles does Draup show in [City]?
- Rerun this for the last 365 days so I can see the pattern over the year.
- Draft a short, factual careers-page note on our hiring plans that addresses the top story. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it monthly in busy hiring seasons: candidates often bring up stories recruiters haven't seen.
- Different outlets often report different job-cut numbers for the same event; brief recruiters on the range, not one figure.
- Agree recruiter answers with your comms team before use; a consistent line often matters more than the exact wording.

## Client employer-brand diagnostic for a pitch

- **id:** `brand-client-diagnostic`
- **What you get:** For a client or prospect you recruit for, where its employer brand trails the companies it competes with for talent, whose people it can still win, and the sourcing approach that case supports, ready for a pitch or client review.
- **Use it when:** You are a staffing, RPO or search firm pitching an engagement or preparing a client review, and want a data-backed case for how to source. Use "Employer brand vs three rivals" instead for an in-house comparison of your own company, and "Rivals whose people we can win" for a sourcing target list without the pitch framing.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Client (e.g. fabrikam.com); Job family (optional) (e.g. Software Developers); Country (optional) (e.g. United Kingdom); Context (optional) (e.g. pitch on 12 March)

### Detailed prompt

```text
Act as my client-insight analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [client or prospect website, e.g. fabrikam.com]
- Job family (optional): [e.g. Software Developers; blank = all]
- Country (optional): [e.g. United Kingdom]
- Context (optional): [e.g. "pitch on 12 March"]

STEPS
1. Resolve the client by website (confirm it is the parent company meant; if not, retry by name, show both, ask me) and match Job family to the client's exact Draup job-family name; say which names were used.
2. Pull the client's talent flow by company (Job family and Country if given; 12 rows), ranked by total moves both ways. Drop its parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, and keep the top 3 talent rivals.
3. Pull brand scores (index, reviews, pillars, 18 themes' scores and weights) for the client and each rival, one per request: company-level, or the Country view if all four have 300+ reviews there; say which.
4. Handicaps: Solid themes where the client trails 2+ rivals by 0.3+. Selling points: Solid themes where it beats 2+ rivals by 0.3+.
5. Label each rival, first match wins: "Directional" = under 300 reviews (label by flow only) or under 30 two-way moves (label by brand only); "Defend against" = net loss to it of 10%+ of two-way moves and the client trails it on 2+ Solid themes; "Source from" = net gain of 10%+, or the client beats it on 2+ Solid themes; else "Neutral".

OUTPUT
- Bottom line: 2 sentences: the client's biggest brand handicap, where candidates are most winnable, and what it means for our proposal.
- Recommended next step: what we take to the client meeting, by when, and the data behind it.
- "Client vs talent rivals": Company | Index (0–10) | Reviews | Moves in / out | Label. Client first, window printed.
- "Handicaps and selling points": Theme | Client | Rivals (lowest–highest) | Read. Up to 6 rows, handicaps first.
- "Proposed sourcing approach": 3 bullets: rivals to source from and the selling point; how to handle the handicap with candidates; what the client could fix or fund.
- Gaps: what Draup lacks (the client's offers, time-to-fill, team culture); ask the client about open roles, offer declines and agency mix.
- Detail: all 18 themes per company (score, weight); flow rows removed and why.

RULES
- Solid = weight 30+ and at least 0.5% of that company's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Frame handicaps as the market's view; never disparage anyone; keep scores away from candidates.
- The client approves any wider use; check your Draup licence before sharing Draup data outside your firm.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Diagnose [Client]'s employer brand against its top 3 talent-flow rivals ([Job family], [Country]): handicaps, selling points, which rivals to source from or defend against, and a 3-point sourcing approach for our pitch.
```

### Follow-ups

- Turn this into three slides for the client pitch: the field, the handicaps, our approach. Check your Draup licence before publishing Draup data externally.
- Build a "Recruiter pitch card against a rival" for the client against the top Source-from rival.
- What base pay does the market show for [Role] in [City], so we can set salary expectations with the client?
- Run the same diagnostic for [second client] so we can compare where our help matters most.

### Tips

- Open the pitch with the selling points, then the handicaps: clients often hear a balanced view as more credible.
- Filtering by the job family you would recruit usually gives sharper rivals than the company-wide flow.
- Agree with the client before quoting any of this to candidates; the brand view is theirs to approve.

## Our engagement survey against the market

- **id:** `brand-survey-vs-market`
- **What you get:** Your engagement survey themes set beside Draup's employer-brand scores for you and 2–3 peers, each placed as a Confirmed gap, Hidden risk, Inside-only issue, Confirmed or Untold strength, or At parity, so the readout says where the outside view agrees with your staff and where it doesn't.
- **Use it when:** You present engagement-survey results to the executive committee or board and someone asks "how does this compare outside?". Use "Our employer-brand scorecard" for the brand view alone without survey data, and "Employer brand vs three rivals" for a full head-to-head on every theme.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. woodgrovebank.com); Peers (e.g. adatuminsurance.com, humongousinsurance.com, fabrikaminsurance.com); Survey results (e.g. Career growth 58% favourable (norm 66%); Pay fairness 52% (60%); Job security 61% (65%)); Scale (optional) (e.g. % favourable); Context (optional) (e.g. the board asks how we compare outside)

### Detailed prompt

```text
Act as my people-insights lead preparing our engagement survey readout. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [2–3 websites, e.g. adatuminsurance.com, humongousinsurance.com, fabrikaminsurance.com — skip if you ran the start-here prompt]
- Survey results: [up to 8 themes, each with our score and our benchmark, e.g. "Career growth 58% favourable (norm 66%); Pay fairness 52% (60%); Job security 61% (65%)"]
- Scale (optional): ["% favourable" (default) or "1–5 mean"]
- Context (optional): [e.g. "the board asks how we compare outside"]

STEPS
1. Find each company by website; if the name returned is a subsidiary, venture arm or loose name match, retry by name, show both and ask me. First pass: us and 2 peers; offer the third.
2. Per company, one lookup: brand index, review count, the 18 theme scores and weights. Thin = weight under 30 or under 0.5% of that company's total.
3. Map each survey theme to the closest Draup theme (e.g. career growth → Career Advancement; pay fairness → Compensation; managers → Leadership & Management; job security → Work Environment & Safety, approximate). Mark weak matches "approximate"; no sensible match = "No market equivalent", left out of the grid.
4. Inside view per theme: Above if our score beats our benchmark by 5% of the scale or more (5 points favourable, 0.2 on a 1–5 mean), Below if as far under, else In line (editable).
5. Outside view per mapped theme: our Draup score vs the average of usable peers (theme not Thin); 0.3+ above = Above, 0.3+ below = Below, else Tie.
6. Place each theme, first match wins:
   - Not judged: outside view Thin (for us or every peer) or missing, or no benchmark given.
   - Confirmed gap: inside Below and outside Below.
   - Hidden risk: inside In line or Above, outside Below.
   - Inside-only issue: inside Below, outside Tie or Above (likely fairness, communication or local, not market position).
   - Confirmed strength: inside Above and outside Above.
   - Untold strength: inside In line, outside Above.
   - At parity: everything else.

OUTPUT
- Bottom line: 2 sentences: where survey and market agree, where they disagree most, and what it means for the action plan.
- Recommended next step: one action (owner, what, by when) on the top Confirmed gap or Hidden risk, with its two numbers.
- "Survey vs market": Survey theme (our score vs benchmark) | Draup theme | Us vs peer average (0–10) | Placement. Confirmed gaps and Hidden risks first; up to 8 rows.
- "What it means": 3 bullets: placement → action (fix, explain, or tell candidates).
- Gaps: Draup scores cover all levels and countries, with no history or unit cut; check results by unit and exit-interview themes internally.
- Detail: each company's index, reviews, pillars, mapped theme scores and weights.

RULES
- Never set a survey score against a Draup score: compare the survey only with our benchmark, and Draup scores only with peers'.
- Use the peer average only with 2+ usable peers; with one, label it "one peer, directional".
- If our company has under 300 reviews, call every outside view directional; if under 50, stop after step 2 and say the outside view isn't reliable (editable defaults).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data and say which name was used; if nothing matches, retry once with Draup's closest spelling; never silently drop one.
- Check every company came back in each answer. A missing one means Draup didn't recognise it or has no data, not zero: say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". No data = "Not in Draup"; never fill gaps from memory or outside sources; if a step comes back empty or odd, say so and try one fallback.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Scores within 0.3 are a tie. Use scores only; never quote or paraphrase reviews.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map my engagement survey themes [Survey results] to Draup's employer-brand themes, compare our Draup scores with [Peers], and place each theme as a confirmed gap, hidden risk, inside-only issue, strength or parity.
```

### Follow-ups

- For the top Hidden risk, run "Does brand explain losing people to rivals?" against the company we lose most people to.
- Show the same comparison for our largest country only, using Draup's scores for that country.
- Turn the placements into one board slide with the two actions we are committing to.
- Draft three recruiting messages from our Confirmed and Untold strengths. Check your Draup licence before publishing Draup data externally.

### Tips

- Use the same benchmark you report internally (company norm or last year's score) so the inside view matches your existing readout.
- Hidden risks are often worth more attention than confirmed gaps: they can surface in candidates' decisions before they show in your survey.
- An Inside-only issue on pay usually points to fairness or communication rather than pay levels; check range position and pay communication before funding increases.
- Keep the theme mapping fixed from year to year so changes in placement mean something.

## How our people rate learning vs peers

- **id:** `brand-learning-scores`
- **What you get:** Your employees' learning and career-growth scores set beside up to three peers, with how much people talk about learning, the gap between learning and career progression, and one story label for your academy.
- **Use it when:** Before an academy or L&D strategy review, when leadership asks whether learning is a reason people join or stay, or when you want an outside measure next to your engagement survey. Use "Employer brand vs three rivals" for the full brand comparison across all themes, and "Learning priorities for a job family" to decide what the academy should teach.
- **Best for:** L&D & Skills, CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. northwindtelecom.com); Peers (e.g. contosotelecom.com, thephonecompany.com, thephonecompany.net); Country or city (optional) (e.g. United Kingdom); Context (optional) (e.g. our cloud academy launched last year)

### Detailed prompt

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

### Quick version

```text
Compare how employees rate learning, career advancement, managers and innovation at [Our company] versus [Peers] in Draup, with review counts, share of talk, the learning-to-career gap and a story label; add a [Country or city] view if given.
```

### Follow-ups

- Show the same learning and career scores for each of our main sites and flag the weakest one.
- Run "Learning priorities for a job family" for our largest job family so the academy teaches the skills employers are asking for.
- Draft three internal messages that promote our academy using the themes where we are Ahead. Check your Draup licence before publishing Draup data externally.
- Turn this into one slide for our L&D steering committee with the table and the story label.

### Tips

- A high learning score with a much lower career score often means people value the training but cannot see where it leads: publishing the destination roles can help more than adding courses.
- Run it at company level first; local views are often thin outside the biggest countries.
- Keep the same peer set every quarter so the trend you build up yourself means something.
