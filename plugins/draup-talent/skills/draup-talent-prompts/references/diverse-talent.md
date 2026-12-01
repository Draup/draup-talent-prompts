# Diverse talent pipelines

Gender mix of talent pools and cities, realistic slate goals and where to find diverse talent (aggregate data only).

## Gender mix of a talent pool

- **id:** `diversity-gender-mix`
- **What you get:** The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- **Use it when:** You need a defensible baseline before setting a representation goal, briefing a hiring manager or answering "what does the market look like?". Use "Compare gender mix across cities" instead when you are choosing between several locations. Use "Set a realistic representation goal" when you have a whole hiring plan to set a goal against.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Product Manager); Place (e.g. Toronto); Job titles (optional) (e.g. product manager, senior product manager); Context (optional) (e.g. our product team is 30% women; our goal is 40% by 2028)

### Detailed prompt

```text
Act as my DEI talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Product Manager]
- Place: [city, metro area or country, e.g. Toronto]
- Job titles (optional): [up to 3, as written on profiles, e.g. product manager, senior product manager]
- Context (optional): [e.g. "our product team is 30% women; our goal is 40% by 2028" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. Note the place's country.
2. Pull Draup's gender split (% women, men, unknown) for the role in the place, in the country (enter the country as the place) and worldwide (no place). A split identical to the worldwide one means the place wasn't applied: retry once with Draup's spelling.
3. Count Draup profiles currently holding the job titles in the place by inferred gender (women, men, unknown); with no titles given, search the role name.
4. For scale only, pull Draup's talent estimate for the role in the place (95% range, growth, profile count).
5. Pull women's share of the country's workforce (latest value; year only if shown).
6. For every split, work out women among known = women ÷ (women + men), then the place's gap in points to the country, the role worldwide and the workforce share.

OUTPUT
- Bottom line: 2 sentences: women's share of this pool (among known gender) and what it means for a realistic goal.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Gender mix": View | Women % | Men % | Unknown % | Women among known %. Rows: role in place; role in country; role worldwide; profiles with the job titles in place.
- "How it compares": 3 bullets: place vs country, worldwide and the workforce share, each in points with what it means.
- Gaps: what Draup doesn't have (self-reported gender, non-binary identities, ethnicity, disability, pay equity) and what to check internally (representation by level; applicant and offer data by gender).
- Detail: the talent estimate (scale only), profile counts, workforce share (year if shown).

RULES
- Call the split directional if unknown is above 15% or the job-title count or the estimate's profile count is under 200 (editable defaults).
- Gaps under 2 points are "in line" (editable default).
- If my Context gives a current share or goal, compare it in points with women among known here; don't turn it into a hiring number.
- The workforce share covers every job in the country: treat it as context for parity, never as this role's target.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "% of workforce, latest"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Label every location figure city or country.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Show the inferred gender split of [Role] in [Place] from Draup: women, men and unknown shares and women profiles counted, against the country, the role worldwide and women's share of the national workforce, with pool size for scale.
```

### Follow-ups

- Now run "Women's share by career stage" for this role and place: is women's share lower among people with 10+ years' experience?
- Which employers in this place have the most women in this role, and what share of their team is women?
- Is a shortlist with at least 2 women out of 5 realistic for this role here?
- Write a one-paragraph summary of this for our diversity report. Check your Draup licence before publishing Draup data externally.

### Tips

- Add the two or three title variants your market uses; profile counts match titles as people write them, so variants can change the count.
- Lead with women's share among known gender and keep the unknown share visible: it is the honest way to present inferred data.
- A gap to the national workforce share can reflect the education pipeline as much as the local market; check both before choosing a fix.

## Compare gender mix across cities

- **id:** `diversity-compare-cities`
- **What you get:** A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.
- **Use it when:** You are shortlisting locations for a new team, hub or capability centre and representation is one of the criteria. Use "Cities with more women in a role" instead when you have no shortlist yet and want to discover cities inside one country.
- **Best for:** Location Strategy & GCC, DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Places (e.g. Hyderabad, Warsaw, Dublin, Singapore, São Paulo); Job title (optional) (e.g. data scientist); Context (optional) (e.g. new 80-person analytics hub; target 35% women)

### Detailed prompt

```text
Act as my location-strategy analyst with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Data Scientist]
- Places: [2–5 cities or metro areas, e.g. Hyderabad, Warsaw, Dublin, Singapore, São Paulo]
- Job title (optional): [as written on profiles, e.g. data scientist]
- Context (optional): [e.g. "new 80-person analytics hub; target 35% women"]

STEPS
1. Resolve the role and each place to Draup's exact names and list them. Note each place's country. First pass: up to 5 places; offer to continue.
2. For each place, one at a time (combined pulls blend places), pull Draup's gender split for the role: % women, men, unknown. Pull the role worldwide once; a place split identical to it means the place wasn't applied: retry once with Draup's spelling.
3. In one search across the places, count Draup profiles currently holding the job title per place, women only; then everyone. Per place: women profiles, all profiles and women ÷ all (a second, profile-based share).
4. In one side-by-side pull, get women's share of the workforce for each country (latest value; year only if shown).
5. Rank places by women among known (step 2) and work out each place's gap in points to its country's workforce share.

OUTPUT
- Bottom line: 2 sentences: the best and hardest place for a gender-balanced team in this role (or say they are similar), and what that means for my shortlist.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Side by side": Place | Women among known % | Unknown % | Women profiles | Country workforce women %. Highest share first.
- "What stands out": 3 bullets: highest share, most women profiles and biggest gap to the workforce share, each with its number and what it means.
- Gaps: what this doesn't cover (pool size, pay, competition, cost, policies such as parental leave) and what to check internally (representation and retention at your existing sites).
- Detail: men %, each place's role-split women % next to its profile-based share, the worldwide reference, country figures (year if shown).

RULES
- A place with under 100 profiles with the job title (editable default) is "thin": show it, don't name it the winner.
- If a place's two women's shares (role split, profile-based) differ by over 5 points (editable default), call it less certain.
- Treat differences under 2 points as similar (editable default).
- If my Context mentions size or cost, say this table doesn't cover them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "% of workforce, latest"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by location. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same place from the same search run with and without the women filter.
- Label every location figure city or country; the workforce share describes the country's whole workforce, not this talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare the inferred gender mix of [Role] across [Places]: women's share among known gender, unknown share, women profiles per place and each country's women's workforce share, ranked highest share first, thin places flagged.
```

### Follow-ups

- Add median annual base pay for the role in each of these places, with Draup's 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Add Draup's talent-size estimate for the role in each place, with the 95% range and projected supply growth (yearly average over the next 3 years).
- For the top place, which employers have the most women in this role?
- Run "Women's share of the workforce by country" for these countries to see the 5-year direction.

### Tips

- Look at both columns: a high share in a small city can mean fewer women in total than a lower share in a big hub.
- If two places are within a couple of points, let pay, pool size and cost decide; representation differences that small are rarely decisive.
- Country workforce figures describe every job in the country; they hint at long-run pipeline, not at today's pool for one role.

## Cities with more women in a role

- **id:** `diversity-women-hotspots`
- **What you get:** A ranked list of cities in one country where people in a role work, with the number of women (inferred) and their share in each city against the national share, so you can see where to source beyond the main hub.
- **Use it when:** You want to widen a diverse sourcing campaign, plan remote or hybrid hiring inside one country, or find a second hub with a better gender mix. Use "Compare gender mix across cities" instead when you already have a shortlist of places, possibly in several countries.
- **Best for:** Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Job title (e.g. cyber security analyst); Country (e.g. United Kingdom); Title variants (optional) (e.g. security analyst, soc analyst); Experience band (optional) (e.g. 3–8 years)

### Detailed prompt

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. cyber security analyst]
- Country: [e.g. United Kingdom]
- Title variants (optional): [up to 3, e.g. security analyst, soc analyst]
- Experience band (optional): [total years, e.g. 3–8 years; default: all experience]

STEPS
1. Resolve Country to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which were searched.
2. Set the national baseline: count Draup profiles with those titles in the country by inferred gender (women, men, unknown). Work out women ÷ all (compared with city shares) and women among known.
3. Count profiles with those titles by city, women only, then for everyone. Keep cities with at least 30 profiles in the everyone list (editable default). An empty count means a name wasn't recognised, not zero.
4. For each kept city: women, all and women's share = women ÷ all from these two searches.
5. Rank cities by number of women. Among cities with 100+ profiles (editable default), flag "above-average share" if the share is at least 3 points above the national women ÷ all (editable default), and "below average" if 3+ points under.
6. If an experience band is given, apply it to every count in steps 2–4 and say so.

OUTPUT
- Bottom line: 2 sentences: where most women in this role are, which cities punch above their size on share, and what that means for my sourcing plan.
- Recommended next step: one concrete action (e.g. which recruiter opens which second city, by when) and the single number that justifies it.
- "Where women in this role are": Rank | City | Women (profiles) | All (profiles) | Women share %. Top 10 by number of women.
- "Above-average share": up to 5 flagged cities with their size; then one line on any large city below average.
- Gaps: what Draup doesn't show (willingness to relocate, remote workers who list a home town, self-reported gender) and what to check internally (where your past diverse hires came from, your remote-work policy).
- Detail: cities 11–20; the national baseline with the unknown share; titles and experience band used.

RULES
- Compare city and national shares on one basis: women ÷ all (unknown included).
- No share for cities under 30 profiles (editable default): list their counts only.
- Keep Draup's city, county and region names as given; don't merge or add them up.
- If the national baseline has fewer than 300 profiles, call the whole picture directional and suggest title variants.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of profiles in the city"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by location. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same city from the same search run with and without the women filter.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Job title] in [Country], rank cities by the number of women (inferred) in Draup profiles, with women's share in each city against the national share; flag cities with an above-average share and skip shares on thin bases.
```

### Follow-ups

- For the top two above-average cities, which employers have the most women in this role?
- Repeat this for a second job title we hire into the same team: [Job title].
- Draft a short, inclusive outreach message for this role in [City] that leads with flexible or hybrid work and would appeal to women without targeting by gender. Check your Draup licence before publishing Draup data externally.
- Add median annual base pay for the role in the top 5 cities. Base pay only: not bonus, equity or total compensation.

### Tips

- Big hubs usually hold the most women in absolute terms even when their share is average; second cities with an above-average share are often less contested.
- Add the title variants your market actually uses; a single title can hide whole cities.
- An experience band changes the picture: run it once for your hiring band, not only for everyone.

## Is a balanced shortlist realistic here?

- **id:** `diversity-slate-check`
- **What you get:** A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- **Use it when:** Before you commit to a diverse-slate goal on a requisition, or promise one to a hiring manager or client. Use "Gender mix of a talent pool" instead for a general market baseline without a slate target, "Set a realistic representation goal" for a whole hiring plan, and "Pitch a client on a diverse slate" if you are a staffing or search firm briefing a client. Use "Slate odds for all open requisitions" to check up to 5 requisitions in one table.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); Job titles (e.g. cyber security analyst, security analyst, soc analyst); Place (e.g. London); Experience band (e.g. 3–8 years); Slate target (e.g. at least 2 women in a final slate of 5); Context (optional) (e.g. no women on our last 4 final slates)

### Detailed prompt

```text
Act as my talent-acquisition analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Role: [Draup role name, e.g. Cyber Security Analyst]
- Job titles: [up to 3, as written on profiles, e.g. cyber security analyst, security analyst, soc analyst]
- Place: [city, metro area or country, e.g. London]
- Experience band: [total years the requisition needs, e.g. 3–8 years]
- Slate target: [e.g. at least 2 women in a final slate of 5]
- Context (optional): [e.g. "no women on our last 4 final slates"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Count Draup profiles with the job titles in the place and band by inferred gender (women, men, unknown). Set p = women among known = women ÷ (women + men). An empty count means a name wasn't recognised, not zero.
3. Repeat with no band (whole pool).
4. Cross-check: Draup's gender split for the role in the place (women among known).
5. From the slate target take n (slate size) and k (women wanted). Work out:
   - expected women per slate = n × p;
   - chance of at least k women if candidates mirror the pool (binomial);
   - longlist needed: k ÷ p qualified candidates, rounded up, to expect k women; and the smallest longlist with an 80% chance of at least k (editable default).
6. If the target is a stretch or unrealistic, test up to 3 levers, one count each: band widened 2 years each side; up to 2 extra titles; the whole country (Draup's exact country name). Report which moves p most.

OUTPUT
- Bottom line: 2 sentences: feasible, stretch or unrealistic, with p and the odds, and what it means.
- Recommended next step: one concrete action (who changes what, by when) and the single number that justifies it.
- "The numbers": Measure | Value. Rows: women profiles in band; women among known %; unknown %; expected women per slate; chance a slate meets the target; longlist needed (expected / 80% chance).
- "Levers": Lever | Women among known % | Change in points. Up to 3 (or "not needed").
- Gaps: Draup doesn't see who applies or is open to a move; check pass-through rates by gender at each stage, and local law and policy on slate goals.
- Detail: whole-pool counts, the cross-check, the formula with your numbers.

RULES
- Feasible if the chance is 60% or more, stretch at 30–59%, unrealistic under 30% (editable defaults).
- Say the odds assume candidates mirror the market; if my funnel loses women faster, real odds are lower.
- Under 50 women profiles in the band (editable default) is thin: the slate may depend on relocation, remote candidates or adjacent titles.
- Word this as a sourcing-effort estimate, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 3–8 years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band was applied.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Can we get [Slate target] for [Role] in [Place] at [Experience band]? Use Draup's inferred gender counts to show women's share of the qualified pool, the odds a slate meets the target, the longlist needed, and the best lever.
```

### Follow-ups

- Which cities in this country have more women in this role? Use them as a second sourcing market.
- Which employers in this place have the most women in this role, so we can build a target list?
- Run "Women's share by career stage" for this title to see whether the senior band is the problem.
- Write a two-paragraph note to the hiring manager explaining the slate odds and the lever we recommend.

### Tips

- Run it for the experience band the role truly needs; inflated requirements often shrink women's share faster than the overall pool.
- If the odds are low, widening the band or adding a second city usually helps more than adding more sourcing hours in the same pool.
- Pair this with your own pass-through rates by gender: if women drop out at screening, fix that before sourcing harder.

## Women's share by career stage

- **id:** `diversity-career-stage`
- **What you get:** Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.
- **Use it when:** You are setting representation goals by level, designing a returner or leadership programme, or explaining why senior slates lack women. Use "Is a balanced shortlist realistic here?" instead when you have one requisition and a slate target.
- **Best for:** DEI & Early Careers, HR Business Partner, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Job title (e.g. software engineer); Place (e.g. Warsaw); Leadership title (optional) (e.g. engineering manager); Experience bands (optional) (e.g. 0–3, 4–9 and 10+ years)

### Detailed prompt

```text
Act as my people-analytics partner for diversity. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. software engineer; add local entry-level forms such as "associate software engineer" (India) or "graduate software engineer" (UK), or run "Graduate job titles by country" first]
- Place: [city, metro area or country, e.g. Warsaw]
- Leadership title (optional): [the title people move up into, e.g. engineering manager]
- Experience bands (optional): [total years, no overlaps; default: 0–3, 4–9 and 10+ years]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the job titles as written on profiles; say which were searched.
2. For each band, count Draup profiles holding the job title in the place by inferred gender (women, men, unknown). Bands must not overlap. An empty count means a name wasn't recognised, not zero.
3. Count any leadership title in the place by inferred gender (all experience).
4. For each row, work out women among known = women ÷ (women + men), and the unknown share.
5. Work out: the change in points between adjacent bands (drop or rise); the senior-to-early ratio (senior band share ÷ earliest band share; 0.55 means the senior share is 55% of the early one, above 1 means higher); and the leadership share against the senior band.
6. Reference: Draup's gender split for the nearest Draup role in the place; say whether it sits close to the all-band picture.

OUTPUT
- Bottom line: 2 sentences: where women's share is lowest and where it falls most, and what that implies for where to act (entry hiring, mid-career retention, promotion or senior hiring).
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Women by career stage": Stage | Profiles | Women | Women among known % | Unknown %. One row per band, plus the leadership title.
- "Where it breaks": 3 bullets: the biggest change between adjacent stages, the senior-to-early ratio, and leadership against the senior band, each with its number and a practical implication (e.g. entry channels, sponsorship for promotion, a returner programme).
- Gaps: a snapshot of today's profiles, not a tracked cohort: a lower senior share can reflect who entered the field years ago, not only who left; check your promotion, exit and pay-equity data by gender.
- Detail: the reference role split; titles and bands used.

RULES
- A change of 3+ points between adjacent stages is meaningful (editable default); smaller moves are "broadly flat".
- A band under 100 profiles (editable default) is directional: show it, but don't build the conclusion on it.
- Use snapshot language: "a lower share among senior profiles", never "women leave" or "women aren't promoted".
- If the share rises between stages, say so plainly; the weakest stage may be entry, not seniority.
- Keep one title and one place per table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 10+ years' experience"; "% of known gender"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which bands were applied.
- People data is aggregate only: counts by experience band and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Show women's share (inferred, among known gender) of [Job title] in [Place] by career stage, 0–3, 4–9 and 10+ years, plus [Leadership title], and say where the share is lowest and where it changes most.
```

### Follow-ups

- Run the same stages for [Second place] so we can see whether the pattern is local or market-wide.
- Which employers in this place have the highest share of women among senior profiles in this title?
- Draft three programme ideas aimed at the weakest stage, each tied to the number behind it.
- Turn this into a slide for our DEI council. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it for your own hub and one comparison city; a gap that appears everywhere is a market pattern; one that appears only at home deserves an internal look.
- Compare the leadership title with the senior band, not with the early band: the fair question is whether senior women reach management at the same rate.
- Keep the snapshot caveat in any summary; it stops the data being read as a claim about any one employer.

## Where women in a role work

- **id:** `diversity-women-employers`
- **What you get:** The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- **Use it when:** You are building a diverse sourcing target list, briefing an agency, or looking for employers whose teams are more balanced than the market. Use "Benchmark gender mix against rivals" instead when you already know which companies to compare. Use "Women's share by industry for a role" first if you want to choose industries before employers.
- **Best for:** Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. data scientist); Place (e.g. Bengaluru); Title variants (optional) (e.g. senior data scientist, applied scientist); Exclude (optional) (e.g. our own company, e.g. Northwind Health)

### Detailed prompt

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data scientist]
- Place: [city, metro area or country, e.g. Bengaluru]
- Title variants (optional): [up to 3, e.g. senior data scientist, applied scientist]
- Exclude (optional): [our own company, e.g. Northwind Health — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. Market baseline: count profiles with those titles in the place by inferred gender; market share = women ÷ all.
3. Pull the current employers of women with those titles in the place. Keep the top 15 after merging spelling variants; if a list is too long to read in full, say so and work from its top 100 rows. Flag parent and subsidiary listed separately; list training institutes, bootcamps, staffing and outsourcing firms, "self employed" and odd names separately; label government and universities "public sector".
4. Pull the same employer list for everyone (no women filter).
5. For each top-15 employer: women, all, women ÷ all (steps 3 and 4) and the gap to the market in points; "Not in Draup" for its share if it isn't in the everyone list.
6. Keep my Exclude company out of the ranking; report its share against the market.

OUTPUT
- Bottom line: 2 sentences: where women in this role work, which employers run more balanced teams, and what that means for my target list.
- Recommended next step: one concrete action (e.g. which recruiter targets which 5 employers, by when) and the single number that justifies it.
- "Where women in this role work": Rank | Employer | Women (profiles) | Women % of all | vs market (pts). Top 10 by number of women.
- "More balanced teams": up to 5 employers 5+ points above the market (editable default) with 50+ profiles: recruit from, learn from, or both.
- Gaps: Draup doesn't show official headcount by gender, pay equity, retention or who is open to a move; check where your past women hires came from.
- Detail: employers 11–15; the separate list; the market baseline with unknown share; my Exclude company.

RULES
- Use women ÷ all (unknown included) for employers and the market alike.
- No share under 30 profiles in the everyone list (editable default): counts only.
- Keep training institutes, bootcamps, staffing and outsourcing firms out of both tables.
- Use this for outreach targeting only, never to single out or profile individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of the estimated talent pool or of official headcount; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same employer from the same search run with and without the women filter.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
List the top 10 employers of women (inferred) titled [Job title] in [Place] from Draup profiles, with women's share of each employer's team against the market; flag training institutes and staffing firms; exclude [Exclude].
```

### Follow-ups

- Turn the top 10 into a sourcing target list with one pitch angle for each employer.
- Which of these employers are growing or shrinking their workforce, so we know where people may be open to a move?
- Run "Benchmark gender mix against rivals" for our company and the top 4 balanced employers.
- Where did women in this role study? Show the top 10 institutions.
- Combine the top cities from "Cities with more women in a role", these employers and the top schools from "Where women in a role studied" into a 30-day recruiter plan: weekly targets, channels and owners.

### Tips

- Employers with a high share are useful twice: as places to recruit from, and as peers whose policies are worth studying.
- Lists include training institutes and contractors because people list courses and agencies as employers; the answer separates them so your target list stays clean.
- Add your market's title variants; the employer picture can shift a lot when the search is broader.

## Benchmark gender mix against rivals

- **id:** `diversity-rival-benchmark`
- **What you get:** Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.
- **Use it when:** You are preparing a DEI review, a board question ("how do we compare?") or an employer-brand story with specific peers in mind. It works best for roles with common titles and sizeable local teams; where companies title the role in many ways (banks, for example), start with "Women's share by industry for a role". Use "Where women in a role work" instead to discover employers you hadn't considered.
- **Best for:** DEI & Early Careers, HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. data scientist); Title variants (optional) (e.g. applied scientist); Place (e.g. Bengaluru); Companies (e.g. contososervices.com, treybank.com); Our company (optional) (e.g. northwindhealth.com); Experience band (optional) (e.g. 5+ years)

### Detailed prompt

```text
Act as my DEI benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data scientist]
- Title variants (optional): [up to 2, e.g. applied scientist]
- Place: [city, metro area or country, e.g. Bengaluru]
- Companies: [up to 2 peers by website, e.g. contososervices.com, treybank.com]
- Our company (optional): [our website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Experience band (optional): [total years, e.g. 5+ years; default: all]

STEPS
1. Resolve Place to Draup's exact name. Find each company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If a company's local unit is listed separately, ask which to use or include both. Use Draup's exact names from then on. First pass: 3 companies including mine; offer to continue.
2. Market baseline: count profiles with the titles in the place by inferred gender (women, men, unknown).
3. For each company separately, count profiles with the titles in the place currently working there, by inferred gender, with any band. If every company is under 50 profiles, rerun all rows once with titles containing the role's core words (e.g. "cyber security"); if still under 50, say Draup can't benchmark them here and suggest "Women's share by industry for a role".
4. For each company and the market: women among known = women ÷ (women + men), unknown share and gap to the market in points; rank by women among known.

OUTPUT
- Bottom line: 2 sentences: who runs the most and least balanced teams for this role here, where my company sits, and what it means.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Benchmark": Company | Profiles | Women among known % | vs market (pts) | Unknown %. Highest first, plus a Market row; mark mine.
- "Reading it": 3 bullets: the leader and what might explain it (to investigate, not assume), my position against the median peer, and any count too small to trust.
- Gaps: Draup profiles aren't HR headcount; calibrate against our HR data. No pay equity, promotion rates or policies.
- Detail: raw counts and women % of all per row; parent or subsidiary choices.

RULES
- No share for a company under 50 profiles (editable default): count only.
- If a count looks implausibly small for the company's presence here, say so (uneven title matching or a subsidiary).
- Same titles, place and band for every row.
- Treat gaps under 3 points as "in line with the market", or under 6 points below 150 profiles (editable defaults). This is internal benchmarking: don't word it as a public claim about named companies.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of known gender"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of official headcount or the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Benchmark women's share (inferred, among known gender) of [Job title] and [Title variants] in [Place] at [Companies] and [Our company] against the market, from Draup profiles; flag thin counts and say plainly if they can't be compared.
```

### Follow-ups

- Repeat the benchmark for the senior band only (10+ years) to see whether the leaders stay ahead at senior level, if every company still has 50+ profiles.
- Run "Inclusion scores against peers" for the top two balanced companies and ours.
- Run the same benchmark for [Second job title] in the same place.
- Draft three questions for our DEI council based on this benchmark.

### Tips

- Use company websites, but check the name Draup returns: a group website can land on a subsidiary or local unit.
- Large employers often have a separate local technology or capability-centre unit; check which one holds the people you care about.
- Calibrate first: if Draup's figure for your own company is close to your HR data, you can trust the peer figures more.
- Shares here are of known gender; "Where women in a role work" shows women as a share of all profiles, so the same company can read a point or two lower there.

## Where women in a role studied

- **id:** `diversity-women-schools`
- **What you get:** The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships.
- **Use it when:** You are planning campus partnerships, scholarships, women-in-STEM events or referral drives for a role where women are under-represented. Use "Big STEM campuses with gender balance" instead to rank institutions by their graduate gender mix rather than by where today's women professionals studied. Use "Bootcamp and community routes into a role" for the community colleges, bootcamps and non-profit programmes behind the diploma-route and non-degree-route totals.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. mechanical engineer); Place (e.g. Pune); Title variants (optional) (e.g. design engineer, product engineer); Experience band (optional) (e.g. 0–5 years for an early-careers view)

### Detailed prompt

```text
Act as my early-careers and diversity partnerships lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. mechanical engineer]
- Place: [city, metro area or country, e.g. Pune]
- Title variants (optional): [up to 3, e.g. design engineer, product engineer]
- Experience band (optional): [total years, e.g. 0–5 years for an early-careers view; default: all]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender and work out women among known.
3. Pull the schools attended by women with those titles in the place. Merge campus, department, abbreviation and former-name variants; drop high schools, school boards, coaching centres, job sites and junk. Group diploma, polytechnic and community-college rows as "diploma route", and bootcamps and coding programmes as "non-degree route". An empty count means a name wasn't recognised, not zero.
4. Keep the top 10 degree-granting institutions after merging, plus the diploma-route total. Show each as a share of the cleaned list.
5. Flag institutions whose name shows they are women-only, and those outside the place or country (where women moved from or studied remotely).
6. Apply any experience band to steps 2 and 3 and say so.

OUTPUT
- Bottom line: 2 sentences: where women in this role studied and what that means for where to invest in campus or community outreach.
- Recommended next step: one concrete action (e.g. which team approaches which 3 institutions, by when) and the single number that justifies it.
- "Where women in this role studied": Rank | Institution | Women (profiles) | Share of list % | Note (women-only, diploma route, outside the place). Top 10.
- "Outreach angles": 3 bullets: the anchor institution, women-only colleges, and the diploma, non-degree or out-of-region routes, each with its count and a concrete idea (e.g. sponsored lab, returner event, diploma-to-degree pathway).
- Gaps: Draup doesn't show graduates by gender per course, current students or scholarship eligibility; check where your own women hires studied and your campus conversion rates.
- Detail: institutions 11–15, the diploma-route breakdown, the context counts, merges made.

RULES
- One base: shares within the cleaned women's school list only; never divide by the role's profile count or a talent estimate.
- If the top 10 institutions hold under 25% of the cleaned list (editable default), call it fragmented: favour associations, online communities and referrals over campuses.
- Describe institutions only: never infer nationality, ethnicity, religion or caste from school names.
- Under 50 profiles in the women's list: directional; suggest title variants or a wider place. A list near 500 rows is cut short; shares are approximate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "% of the cleaned women's school list"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by school. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows, merge spelling variants, and never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Show the top 10 institutions attended by women (inferred) titled [Job title] in [Place], from Draup profiles: variants merged, schools and junk dropped, women-only colleges and diploma routes flagged, with women's share of the role for context.
```

### Follow-ups

- Run this for the early-career band only (0–5 years) to see which institutions feed recent women hires.
- Run "Big STEM campuses with gender balance" for this place to find institutions we're not yet reaching.
- Which employers in this place have the most women in this role?
- Draft a one-page campus partnership proposal for the top 3 institutions. Check your Draup licence before publishing Draup data externally.

### Tips

- Women-only colleges and diploma routes are easy to miss in an all-gender list; they often punch above their size for outreach.
- School names on profiles are messy; the answer merges variants, but check anything surprising with a local campus team.
- Run an early-career band as well as the full list: the full list shows history, the early-career band shows today's pipeline.

## Women's share of the workforce by country

- **id:** `diversity-country-workforce`
- **What you get:** A side-by-side of 2–8 countries: women's share of the national workforce with its 5-year direction, labour-force size and unemployment, plus women's share of your role's pool in each, to judge where gender-balanced hiring is easiest.
- **Use it when:** Early in a location or capability-centre decision, a global representation target-setting exercise, or when leadership asks why representation differs by country. Use "Compare gender mix across cities" instead when you are comparing specific cities for one role.
- **Best for:** Location Strategy & GCC, DEI & Early Careers, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Countries (e.g. India, Poland, Mexico, Philippines, Malaysia, Egypt); Role (optional) (e.g. Data Scientist); Context (optional) (e.g. choosing a second global delivery centre; group target is 40% women by 2030)

### Detailed prompt

```text
Act as my global workforce strategist with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–8 countries, e.g. India, Poland, Mexico, Philippines, Malaysia, Egypt]
- Role (optional): [Draup role name, e.g. Data Scientist]
- Context (optional): [e.g. "choosing a second global delivery centre; group target is 40% women by 2030"]

STEPS
1. Resolve each country (and the role, if given) to Draup's exact names and say which were used. If I name a city, use its country and say so.
2. In one side-by-side pull, get each country's women's share of the workforce, labour force, working population, unemployment rate and median age (latest values).
3. For the 2 countries with the highest women's share and the 1 with the lowest (editable default), pull the full country profile to get the 5-year trend of women's share, its latest year and its source as Draup lists it.
4. If a role is given, pull Draup's gender split for the role in each country (enter the country as the place, one per pull, first pass up to 5 countries: % women, men, unknown) and once for the role worldwide. If a country's split is identical to the worldwide one, the place wasn't applied: retry once with Draup's spelling.
5. Work out the role's women among known per country and its gap in points to the national workforce share.

OUTPUT
- Bottom line: 2 sentences: where the national workforce and the role pool are most and least gender-balanced, and what that means for my location or goal decision.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Country comparison": Country | Women in workforce % | Labour force (millions) | Unemployment % | Role: women among known %. Highest workforce share first.
- "Direction and gaps": 3 bullets: the fastest-rising women's share (points over 5 years), the largest role-versus-workforce gap, and the country where the role already matches or beats the workforce share, each with what it means.
- Gaps: Draup's location data doesn't break down participation by age, education, sector or city, or cover policy such as parental leave, childcare or shift rules: check with local HR and counsel.
- Detail: working population, median age, the 5-year trend values, the role's men and unknown shares, the worldwide role reference.

RULES
- Women's share of the workforce is women as a % of the whole workforce (a country figure); don't call it a participation rate.
- A change under 1 point over 5 years is "flat" (editable default).
- Role shares come from Draup profiles and national shares from official statistics: compare them only as point gaps; never blend them into one figure.
- Keep the role column "Not in Draup" for any country whose role split can't be confirmed as country-specific.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of workforce, latest"; "% of Draup profiles, current"; "unemployment %, latest value"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Label every location figure city or country. Labour-force, population and women's workforce figures describe the country, not the talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Countries]: women's share of the national workforce with its 5-year direction, labour force and unemployment, plus women's share of [Role] in each country from Draup, and the gap between the two in points.
```

### Follow-ups

- For the top two countries, compare the gender mix of this role across their main cities.
- Add Draup's talent-size estimate for the role in each country, with the 95% range and projected supply growth (yearly average over the next 3 years).
- Add each country's governance and political-stability scores so we can see the trade-offs side by side.
- Write a one-page note for leadership on why representation targets should differ by country. Check your Draup licence before publishing Draup data externally.

### Tips

- A low national share doesn't rule a country out: a role pool that already matches its workforce share can be a strong base for a balanced team.
- The 5-year direction is often more useful than the level when setting multi-year targets.
- Policy matters as much as supply: check parental-leave, childcare and shift rules with local HR before committing to a target.

## Big STEM campuses with gender balance

- **id:** `diversity-campus-women`
- **What you get:** A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones.
- **Use it when:** You are planning a campus calendar, women-in-STEM events or graduate-programme targets for a city or country: leave Role blank to scan all STEM output, or name the role you hire graduates into to narrow the list and add the early-career gender check. Use "Where women in a role studied" instead to see which institutions today's women professionals in a role came from, and "Build a target-school list across cities" (Campus and early careers) to compare 2–4 cities side by side.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Place (e.g. Hyderabad); Role you hire graduates into (optional) (e.g. Data Engineer); Minimum STEM graduates (optional) (e.g. 300 a year); Job title for the early-career check (optional) (e.g. data engineer); Context (optional) (e.g. graduate engineering programme of 60 hires; aiming for 40% women)

### Detailed prompt

```text
Act as my early-careers strategist with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [city, metro area or country, e.g. Hyderabad]
- Role you hire graduates into (optional): [e.g. Data Engineer; blank = all STEM output]
- Minimum STEM graduates (optional): [per year; default 300]
- Job title for the early-career check (optional): [e.g. data engineer; default: the role, if used as a title]
- Context (optional): [e.g. "60 graduate hires; aiming for 40% women"]

STEPS
1. Resolve Place and Role to Draup's exact names; for a role, find its job family. Say which names were used.
2. Pull the place's institutions by STEM graduates, top 25: STEM and total graduates, gender index, research index, academic year. With a role, narrow to its job family; if empty, drop the filter and say so.
3. Pull the same list by gender diversity index, top 15, same filter.
4. Merge, taking gender indexes from the step-3 ranking where present. Build:
   - "Balanced and big": STEM graduates at or above the minimum and index at or above the list's median, by STEM graduates. If under 3 qualify, add the 3 closest as "near miss".
   - "Women-led options": step-3 institutions with 50+ STEM graduates (editable default) not already listed; flag women-only colleges.
   - In both lists, flag institutions that list no bachelor's degree (postgraduate-only) or only diplomas: they rarely supply graduate-programme hires.
5. Early-career check (if a role or title is given): female, male and unknown profiles with the title in the place, 0–3 years vs all experience; women's share of known and the gap in points.

OUTPUT
- Bottom line: 2 sentences: the best campuses for scale and women's share, whether early-career talent is more balanced than experienced (if checked), and what it means for my campus plan.
- Recommended next step: one action (who adds which 3 campuses to the calendar, by when) and the number behind it.
- "Balanced and big": Institution | STEM graduates | Gender index (0–10) | Total graduates | Academic year. Up to 10.
- "Women-led options": up to 5 bullets with index and STEM graduates.
- "Early-career check" (if run): Group | Female | Male | Unknown | Women's share of known (%). Rows: 0–3 years; all experience.
- Gaps: no women graduates by course or placement outcomes; check your offer and acceptance rates by campus and gender.
- Detail: rest of the list, institutions listed for the place, local median index, job family used.

RULES
- The gender diversity index is Draup's 0–10 score from women's share of all an institution's recent graduates (higher = more women), not the chosen field's. It is not a percentage: never convert it or compare it with early-career shares.
- The field filter only decides which institutions appear; counts stay whole-institution; say so.
- A missing or indistinguishable score or STEM count is "Not in Draup"; don't rank on it. Flag rows over a year older than the newest (editable default) as dated.
- Under 15 institutions here (editable default): coverage is thin; offer the country or a neighbouring area, never names from memory.
- Early-career check: under 30 profiles in a group (editable default), counts only. A gap under 3 points (editable default) is "about the same".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and title to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "STEM graduates, latest academic year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every role, title and place came back; a missing row means unrecognised or no data, not zero: retry once with the closest spelling, nearest role or the country, else write "Not in Draup".
- University data is graduate completions for the latest year shown, using US field names (non-US mapping can be off). Research-index rankings are indicative; never rank on them alone.
- People data is aggregate only; never output individuals' names or profiles. Gender is inferred, with an unknown share; never infer ethnicity, age or other protected traits. Splits are shares of Draup profiles, not of the talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Shortlist universities in [Place] with big STEM output and a high Draup gender diversity index (0–10), narrowed to [Role you hire graduates into] if given, plus women-only colleges; then compare women's share of early-career vs all [Job title for the early-career check] profiles there.
```

### Follow-ups

- Run "Where women in a role studied" for [Job title] in this place to see which of these campuses already feed the role.
- Repeat this for a second city we recruit from, including the early-career check, and merge the two shortlists.
- Draft a women-in-STEM campus event plan for the top 3 campuses, with timing around the placement season.
- Turn the shortlist into a one-page brief for our campus team. Check your Draup licence before publishing Draup data externally.

### Tips

- Women-only colleges often have small STEM intakes but very high women's representation; one or two can lift a campus mix noticeably.
- Large engineering campuses with an index near the local median can still supply more women in absolute numbers than a small high-index college.
- If the early-career pool is more balanced than the experienced one, retention and progression, not campus attraction, are often the bigger lever.
- Report gender as inferred and keep the unknown share visible when you share the results.

## Set a realistic representation goal

- **id:** `diversity-goal-setting`
- **What you get:** For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.
- **Use it when:** You are setting or defending a representation goal for a team's hiring plan over the next year, before it goes to leadership. Use "Is a balanced shortlist realistic here?" instead for one requisition and its slate, and "Gender mix of a talent pool" for a single market baseline. Use "Gender goal for our graduate intake" for a graduate or early-career intake: it uses the early-career pool and campus mix, which can change the verdict.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Hiring plan (e.g. 20 Software Development Engineer in Toronto; 15 Software Development Engineer in Austin); Proposed goal (optional) (e.g. 30% of these hires are women); Context (optional) (e.g. engineering is 18% women today; leadership wants a 2027 goal)

### Detailed prompt

```text
Act as my workforce planner for diversity. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Hiring plan: [up to 4 lines of role × place × hires, e.g. "20 Software Development Engineer in Toronto; 15 in Austin"]
- Proposed goal (optional): [women's share of these hires, e.g. 30%]
- Context (optional): [e.g. "engineering is 18% women" — skip if you ran the start-here prompt]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. First pass: up to 4 lines (editable default); list any left out.
2. For each line (one role, one place per pull), get Draup's gender split: % women, men, unknown. Pull each role worldwide once; a place split identical to it means the place wasn't applied: retry once.
3. For each place, pull Draup's talent estimate for its roles to get each line's profile count.
4. Per line: p = women among known = women ÷ (women + men); expected women hires = hires × p.
5. Whole plan: expected women hires and share, and an 80% range (10th–90th percentile, one binomial per line, combined; without code, use expected ± 1.28 × √(sum of hires × p × (1 − p)) and say so).
6. If a goal is given: goal hires (rounded up), the chance of reaching them, and the sourcing multiple = goal hires ÷ expected women hires.
7. Verdict, first match wins: "Within market" if goal hires are at or below expected women hires; "Realistic stretch" if the multiple is up to 1.25; "Stretch: needs a sourcing plan" if up to 1.5; "Beyond the market" above 1.5 (editable defaults). No goal: propose the expected share to 1.25× it.

OUTPUT
- Bottom line: 2 sentences: what a market-mirroring plan delivers (women hires, share, 80% range) and whether the goal is realistic.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Plan by line": Line | Hires | Women among known % | Expected women hires | Unknown %. Plus Total.
- "Goal check": Measure | Value. Rows: goal hires; expected women hires (80% range); chance of reaching the goal; sourcing multiple; verdict.
- "Where the gap closes": 2 bullets: where extra sourcing moves the total most (hires × points short of the goal share), and the line nearest it.
- Gaps: Draup can't see applicants, offers or exits: check those rates by gender, and local law and policy on goals.
- Detail: worldwide references, profile counts, formulas.

RULES
- A line under 200 profiles or above 15% unknown (editable defaults) is directional: mark it.
- A missing split is "Not in Draup": leave its hires out of the expected share and say how many.
- Word this as a planning range for sourcing effort, never a promise, quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "women hires, expected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For my hiring plan [Hiring plan], show expected women hires if hiring mirrors each market in Draup (inferred gender), an 80% range, and whether [Proposed goal] is within the market, a stretch or beyond it.
```

### Follow-ups

- Which line is cheapest to move? For the line with the biggest gap, run "Cities with more women in a role" and "Adjacent roles with more women".
- Re-run the plan with the same hires split 60/40 between the two places and show how the expected share changes.
- Turn the goal check into a one-page note for leadership explaining the range and the sourcing plan behind the goal. Check your Draup licence before publishing Draup data externally.
- For each line, run "Is a balanced shortlist realistic here?" with a final slate of 5 so recruiters know the longlist they need.

### Tips

- Set the goal as a range, not a point: hiring in small numbers swings a lot even when the process is fair.
- A goal well above the market usually needs new channels (other cities, adjacent roles, returners), not just more effort in the same pool.
- Track exits by gender alongside hires; representation often stalls because of attrition, not hiring.

## Gender goal for our graduate intake

- **id:** `diversity-graduate-intake-goal`
- **What you get:** For a graduate intake split across up to 3 cities, the women hires and share you can expect if each city's early-career pool is mirrored, an 80% range, a verdict on your proposed goal, and the campuses in each city that combine scale with gender balance.
- **Use it when:** Once a year, when the graduate intake and its cities are agreed and leadership wants a gender-balance goal for it. Use "Set a realistic representation goal" instead for experienced hiring plans, "Big STEM campuses with gender balance" for a deeper campus list in one place, and "Graduate job titles by country" first if you are unsure which titles juniors hold in each country. Use "Balance the intake across graduate tracks" when one country's intake is split across several graduate roles.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Graduate role (e.g. Software Development Engineer); Intake by city (e.g. Bengaluru 30; London 15; Austin 10); Graduate titles per city (optional) (e.g. India: associate software engineer, software engineer trainee; UK: graduate software engineer, junior software engineer); Proposed goal (optional) (e.g. 40% of the intake are women); Context (optional) (e.g. last year's intake was 28% women; Contoso Retail's graduate programme starts in September)

### Detailed prompt

```text
Act as my early-careers planner with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [e.g. Software Development Engineer]
- Intake by city: [up to 3, e.g. "Bengaluru 30; London 15; Austin 10"]
- Graduate titles per city (optional): [as on profiles, e.g. "India: associate software engineer"; blank = role name with junior, graduate, associate, trainee forms]
- Proposed goal (optional): [women's share of the intake, e.g. 40%]
- Context (optional): [e.g. "last intake was 28% women" — skip if you ran the start-here prompt]

STEPS
1. Resolve the role and cities to Draup's exact names; say which were used and the titles searched. Look up the role's job family. First pass: 3 cities (editable default).
2. Each city: Draup profiles holding those titles with 0–2 years' experience (editable default), by inferred gender (women, men, unknown). p = women ÷ (women + men).
3. Reference: Draup's all-experience gender split per city, and the gap in points.
4. Campus, one city per pull: job-family institutions, top 10 by STEM graduates, with gender diversity index and degrees offered. Mark those at or above the median index "balanced and big" (missing index = unknown; all within 0.3 = no meaningful difference); flag postgraduate-only, diploma-only, women-only and out-of-metro institutions.
5. Expected women hires = places × p per city; total, share and an 80% range of expected ± 1.28 × √(Σ places × p × (1 − p)), rounded.
6. With a goal: goal hires (rounded up), multiple = goal hires ÷ expected women hires, verdict (first match wins): "Within market" at 1.0 or below; "Realistic stretch" up to 1.25; "Stretch: needs a campus and sourcing plan" up to 1.5; "Beyond the market" above 1.5 (editable defaults). No goal: propose expected share to 1.25× it.
7. The city with the largest shortfall (places × (goal share − p); within 0.3 hires, name both), and the expected-share effect of moving 5 places (editable default) from the lowest-p to the highest-p city.

OUTPUT
- Bottom line: 2 sentences: what a market-mirroring intake delivers (women hires, share, range) and whether the goal is realistic.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Intake by city": City | Places | Women among known, 0–2 yrs (%) | Expected women hires | Gap to all-experience (pts). Plus Total.
- "Goal check": goal hires, expected (80% range), multiple, verdict.
- "Campus lever": per city, 2–3 balanced-and-big campuses (STEM graduates, index), plus any women-only college in the list.
- Gaps: no applicant, offer or acceptance data by gender; the gender index covers whole institutions, not the field. Check your funnel and local law on goals and positive action.
- Detail: titles, counts, splits, campus lists, formulas.

RULES
- Under 100 early-career profiles or over 15% unknown (editable defaults): directional; never sets the verdict alone.
- A missing split is "Not in Draup": exclude its places and say how many.
- The gender diversity index is a 0–10 score, not a percentage: never turn it into an expected share.
- If early-career and all-experience shares differ by 3+ points (editable default), say the verdict uses early-career.
- Frame it as a planning range for campus effort, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "% of known gender, profiles, 0–2 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Gender splits are shares of Draup profiles, not the talent pool; aggregate only, never individuals' names or profiles. Gender is inferred, with an unknown share; never infer ethnicity, nationality, age or other protected traits.
- University data is graduate completions for the latest year shown, using US field names (non-US mapping can be off).
- Phone-first: at most 2 tables up front (5 columns, 10 rows). About 500 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For a graduate intake of [Intake by city] as [Graduate role], show expected women hires from each city's early-career pool (inferred gender), an 80% range, whether [Proposed goal] is realistic, and balanced-and-big campuses per city.
```

### Follow-ups

- Re-run the plan with the intake moved towards the city with the highest early-career women's share and show the new expected share and verdict.
- For the city with the biggest shortfall, run "Big STEM campuses with gender balance" with our graduate role and a minimum of 300 STEM graduates.
- Turn the goal check into a half-page note for the early-careers steering group explaining the range, the verdict and the campus plan. Check your Draup licence before publishing Draup data externally.
- Run "Bootcamp and community routes into a role" for the weakest city to find non-degree routes that could add women to the intake.

### Tips

- Graduate pools are often more balanced than the experienced market in some countries and less in others, so a single global goal can hide very different city targets.
- Agree the title set per country before setting the goal: local entry titles can move the baseline by several points.
- Set the goal as a range; with small intakes, a fair process can still land several points either side of the expected share.
- Track offer acceptance by gender alongside hires; graduate goals often slip at the offer stage rather than at sourcing.

## Adjacent roles with more women

- **id:** `diversity-adjacent-roles`
- **What you get:** Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.
- **Use it when:** Your role's pool is heavily skewed and you want to widen the slate through people in neighbouring roles, internal moves or a bridge programme. Use "Adjacent titles to widen the search" (Recruiting and sourcing) instead when you only need more search titles for the same role, whatever the gender mix.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Toronto); Extra roles to test (optional) (e.g. Data Analyst); Context (optional) (e.g. we can fund a 12-week bridge programme for internal movers)

### Detailed prompt

```text
Act as my diversity sourcing and internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role you hire into, e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Toronto]
- Extra roles to test (optional): [up to 2 roles from other families, e.g. Data Analyst]
- Context (optional): [e.g. "we can fund a bridge programme"]

STEPS
1. Resolve Role, Place and any extra roles to Draup's exact names and say which were used.
2. From Draup's role definition take the responsibilities and peer roles (same family); ignore its skill list. Pick up to 5 peers (editable default) whose names suggest the closest work, skipping administration and management titles unless I ask, and add my extra roles (first pass: 7 roles including mine).
3. For my role and each candidate, one role per pull, get Draup's gender split in the place (% women, men, unknown). Pull my role worldwide once; a place split identical to it means the place wasn't applied: retry once.
4. In one pull, get Draup's talent-size estimate for all of them in the place, with the profile count.
5. Per role: women among known = women ÷ (women + men), and its gap in points to my role. Pull role definitions for the top 2 non-thin candidates to compare responsibilities.
6. Verdict for each candidate, first match wins:
   - "Thin" if under 200 profiles (editable default) or the size is only a band;
   - "Wider route" if 5+ points above my role and its pool is at least 10% of mine (editable defaults);
   - "Niche route" if 5+ points above but smaller than that;
   - "No diversity gain" otherwise.

OUTPUT
- Bottom line: 2 sentences: which adjacent roles hold a more balanced pool than mine here, and what that means for sourcing or reskilling.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Adjacent roles": Role | Women among known % | vs my role (pts) | Talent size (95% range) | Verdict. My role first, then by gap.
- "How to use the routes": up to 3 bullets: overlapping and missing responsibilities, and whether each suits external hiring, internal moves or a bridge programme.
- Gaps: Draup doesn't show how many people move between these roles or how long reskilling takes; check internal-mobility data; for the skills gap use "Reskilling path between two roles".
- Detail: men and unknown shares, growth, profile counts; why each peer was picked.

RULES
- A higher women's share doesn't make a role a fit: name overlapping and missing responsibilities; never suggest a route on share alone.
- A split with no unknown share or round figures often rests on few profiles: check the count first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "people, Draup estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Place], compare women's share (inferred) in the closest Draup peer roles and [Extra roles to test], with pool size, and flag which adjacent roles offer a wider, more balanced route into the role.
```

### Follow-ups

- For the best "Wider route", run "Reskilling path between two roles" from that role to mine.
- Which employers in this place have the most women in the best adjacent role? Use "Where women in a role work".
- Repeat this for [Second place] and show which routes hold in both places.
- Draft a one-paragraph proposal for a bridge programme from the top adjacent role, tied to the numbers above.

### Tips

- Roles one step away in the same family often reskill fastest; roles outside the family can still work when the core responsibilities overlap.
- Internal movers from an adjacent role usually ramp faster than external hires and support retention as well as representation.
- Very small roles can show striking shares; treat anything thin as a lead to check, not a finding.

## Pitch a client on a diverse slate

- **id:** `diversity-slate-pitch`
- **What you get:** For a staffing, RPO or search firm: the market evidence on whether a client's diverse-shortlist request is deliverable, the longlist it takes, and plain-language talking points that commit to process rather than outcomes, before you accept the brief.
- **Use it when:** A client asks your firm for a gender-balanced shortlist and you want to set honest expectations on effort, timeline and terms before signing the brief. In-house teams checking their own requisition should use "Is a balanced shortlist realistic here?" instead.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, DEI & Early Careers, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Client brief (e.g. Contoso Retail wants at least 2 women on a shortlist of 4); Role and job titles (e.g. Finance Director: finance director, director of finance); Place (e.g. London); Experience band (e.g. 12–25 years); Context (optional) (e.g. the client's last two searches ran over time)

### Detailed prompt

```text
Act as my search-firm market analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Client brief: [e.g. "Contoso Retail wants at least 2 women on a shortlist of 4"]
- Role and job titles: [Draup role, then up to 3 profile titles, e.g. Finance Director: finance director, director of finance]
- Place: [city, metro area or country, e.g. London]
- Experience band: [total years, e.g. 12–25 years]
- Context (optional): [e.g. "Tailspin Talent Partners; client's last search overran" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Count Draup profiles holding the job titles in the place within the band by inferred gender (women, men, unknown). Set p = women among known = women ÷ (women + men). An empty count means a name wasn't recognised, not zero.
3. Repeat with no band (whole pool); cross-check with Draup's role gender split in the place.
4. From the brief take n (shortlist size) and k (women wanted). Work out expected women on a shortlist (n × p); the chance of at least k if it mirrors the pool (binomial); and the longlist needed: k ÷ p rounded up to expect k women, and the smallest longlist with an 80% chance of at least k (editable default).
5. Verdict, first match wins: "Deliverable" if the chance is 60% or more; "Deliverable with a bigger longlist" at 30–59%; "Needs a wider brief" under 30% (editable defaults). If not "Deliverable", test one lever: band widened 2 years each side, or the whole country (Draup's exact country name).

OUTPUT
- Bottom line: 2 sentences: whether to take the brief as written and on what conditions.
- Recommended next step: one concrete action (e.g. agree a longlist size before signing) and the number behind it.
- "Market evidence": Measure | Value. Rows: profiles in band; women among known % (band); whole-pool share; expected women on a shortlist; chance of meeting the brief; longlist needed (expected / 80% chance); lever result.
- "What to tell the client": 3 plain-language bullets: what the market supports, what we commit to (longlist size, inclusive outreach, structured assessment), and what would change the odds.
- Gaps: Draup doesn't see availability or interest; check our placement history and local law on shortlist commitments.
- Detail: counts, cross-check, formula.

RULES
- Commit to process, never to the gender of who is shortlisted or hired; word nothing as a quota.
- Under 50 women profiles in the band (editable default) is thin: the brief may need relocation, remote or adjacent titles.
- If the cross-check differs from the band share by over 5 points (editable default), say the verdict uses the band share.
- Check our Draup licence before sharing Draup data with a client; summarise, don't share tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 12–25 years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band was applied.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
A client wants [Client brief] for [Role and job titles] in [Place] at [Experience band]. From Draup's inferred gender counts, show if it's deliverable, the longlist needed, and client talking points that commit to process, not outcomes.
```

### Follow-ups

- Draft the client email setting out the longlist we'll build, the check-in points and what we can and can't commit to. Check your Draup licence before publishing Draup data externally.
- Which employers in this place have the most women in this role? Use "Where women in a role work" to seed the longlist.
- Which cities in this country have more women in this role, in case the client accepts relocation or remote?
- Re-run with the band widened to [new band] and show how the verdict changes.

### Tips

- Agree the longlist size and the check-in point in the brief itself; it turns a diversity request into a shared, measurable process.
- If the brief needs a wider band or geography, raising it before you sign usually lands better than explaining a thin shortlist later.
- Keep your own placement history by role and band; over time it calibrates Draup's market odds to your funnel.

## Inclusion scores against peers

- **id:** `diversity-inclusion-scores`
- **What you get:** Your company's employee-review scores on inclusion-related themes (inclusivity and values, well-being and leave, flexibility, career advancement, recognition, leadership) next to up to two peers, with review counts and thin scores flagged, to answer "who does inclusion better than us?".
- **Use it when:** You are preparing a DEI review, refreshing your EVP or choosing inclusion messages for recruiting and want a peer comparison on inclusion themes only. Use "Employer brand vs three rivals" (Employer brand) instead for the full employer-brand comparison across every pillar.
- **Best for:** DEI & Early Careers, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. northwindhealth.com); Peers (e.g. northwindservices.com, contososervices.com); Place (optional) (e.g. United Kingdom); Context (optional) (e.g. we launched a new parental-leave policy in March)

### Detailed prompt

```text
Act as my DEI and employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. northwindservices.com, contososervices.com]
- Place (optional): [a country or metro area, e.g. United Kingdom; default: company-wide]
- Context (optional): [e.g. "we launched a new parental-leave policy in March"]

STEPS
1. Find each company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 companies including mine (each pull is large). Resolve the place, if given, to Draup's exact name.
2. For each company, one pull each and with the place if given, take the employer-brand score (0–10), the review count and six sub-pillar scores with their weights: Inclusivity & Values, Well-being & Leave, Work Design & Flexibility, Career Advancement, Recognition & Respect, Leadership & Management. Ignore the review samples entirely.
3. Per company, total weight = the sum of all its sub-pillar weights. A sub-pillar is "thin" if its weight is under 2% of that company's total (editable default) or missing.
4. Per sub-pillar, each peer's gap to my company in points; within 0.3 is a tie.
5. Inclusion average: the simple mean of the six sub-pillars, per company, over sub-pillars that are present and not thin for every company. If fewer than 4 qualify, don't compute it and say why.

OUTPUT
- Bottom line: 2 sentences: where we lead and trail our peers on inclusion themes, and what that means for our EVP and recruiting messages.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Inclusion scorecard": Theme | Us | Peer 1 | Peer 2 | Leader (or "tie"). Rows: the six sub-pillars, the inclusion average, the overall index, reviews (count). Mark thin scores.
- "Reading it": 3 bullets: our clearest lead, our biggest gap, and which scores are thin or tied (a thin Inclusivity & Values first: the average excludes it), each with its number and one implication.
- Gaps: scores come from public employee reviews, with no split by gender or other group and no policy detail. Check your engagement survey by demographic group and your policy benchmarks (leave, flexibility, pay equity).
- Detail: each sub-pillar's weight and thin flag per company; the five pillar scores.

RULES
- Under about 300 reviews, or with missing sub-pillars, call a company's scores directional (editable default).
- Never quote, paraphrase or summarise individual reviews, their job titles or places; use scores and weights only.
- Keep every company on the same level (all company-wide or all in the same place); never compare a place-level score with a company-wide one.
- Scores describe what reviewers say about the company as a whole: never claim how women or any group rate it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the unit and basis on every number (e.g. "0–10, employee reviews to date"; "reviews, count"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Scores within 0.3 points are a tie: say "no meaningful difference" rather than ranking.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Our company] with [Peers] on Draup's employee-review scores for inclusion themes (inclusivity, well-being and leave, flexibility, career advancement, recognition, leadership), with review counts, ties and thin scores flagged.
```

### Follow-ups

- Run the same scorecard for our two biggest sites (one place at a time) to see whether inclusion scores differ by location.
- Turn our strongest inclusion theme into three recruiting messages, each tied to its score. Check your Draup licence before publishing Draup data externally.
- Run "Benchmark gender mix against rivals" for the same peers to see whether the higher-scoring company also has a more balanced team.
- Draft three questions for our DEI council based on our biggest gap.

### Tips

- Inclusivity & Values is often a small share of what reviewers write about; check its weight before leading with it.
- Well-being & Leave and Work Design & Flexibility often say more about inclusion in practice than the inclusivity score itself.
- Compare like for like: a country-level view of a global peer can differ a lot from its company-wide score.

## Women's share by industry for a role

- **id:** `diversity-industry-mix`
- **What you get:** For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies.
- **Use it when:** You recruit a role that many industries employ (engineers, analysts, finance) and want to know where to point sourcing beyond your own industry. Use "Where women in a role work" instead to name the individual employers.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Software Development Engineer); Job titles (e.g. software engineer, software developer); Place (e.g. Toronto); Context (optional) (e.g. we are a bank and mostly recruit from other banks)

### Detailed prompt

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Software Development Engineer]
- Job titles: [up to 3, as written on profiles, e.g. software engineer, software developer]
- Place: [city, metro area or country, e.g. Toronto]
- Context (optional): [e.g. "we are a bank and mostly recruit from other banks"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Pull Draup's industry mix for the role in the place: each industry's share of the role's talent (%) and its talent size. Keep the top 6 by share (editable default), skipping any below Draup's threshold, plus my own industry from Context if outside them.
3. Market baseline: count Draup profiles holding the job titles in the place by inferred gender (women, men, unknown).
4. For each kept industry, one pull each, run the same count filtered to that industry, using the industry name exactly as the mix returned it. An empty count means the name wasn't recognised, not zero: retry with the mix's exact spelling.
5. Per industry and the market: women among known = women ÷ (women + men), the profile count, and the gap to the market in points.
6. Label each industry, first match wins:
   - "Thin" if under 200 profiles (editable default);
   - "More balanced" if 3+ points above the market (editable default);
   - "Less balanced" if 3+ points below;
   - "In line" otherwise.

OUTPUT
- Bottom line: 2 sentences: which industries hold a more balanced pool for this role here, and what that means for where I point sourcing.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Women's share by industry": Industry | Share of role's talent % | Profiles | Women among known % | vs market (pts). Market row first, then by share of talent.
- "Where to point sourcing": 3 bullets: the most balanced sizeable industry, the largest industry below the market, and my own industry (if given), each with its number and an implication.
- Gaps: industry follows each employer's main industry (a bank's engineers count as banking); Draup doesn't show openness to move by industry. Use "Where women in a role work" to name employers in the best industry.
- Detail: men and unknown shares per industry, titles used, industries skipped and why.

RULES
- Two bases: the industry's share of talent comes from Draup's talent estimate; women's share comes from profile counts. Show them side by side; never multiply one by the other or divide across them.
- Use the same titles and place for every row, including the market.
- Gaps under 3 points are "in line": don't rank industries within that band against each other.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of the role's talent, Draup estimate"; "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title, industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and industry breakdowns are shares of Draup profiles or of Draup's estimate as labelled; never mix profile counts with talent size.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] ([Job titles]) in [Place], show the top industries employing this talent and women's share (inferred) of the role in each against the market, and which industries to point diverse sourcing at.
```

### Follow-ups

- For the most balanced industry, which employers in this place have the most women in this role?
- Repeat this for [Second place] and show which industries are more balanced in both.
- Draft a pitch for candidates in the most balanced industry explaining why our team is worth the move. Check your Draup licence before publishing Draup data externally.
- Run "Adjacent roles with more women" for this role to add career-changer routes to the industry targets.

### Tips

- IT services and consulting employers often show a different gender mix from product companies hiring the same role; check both before narrowing the search.
- An industry with a slightly lower share but a much bigger pool can still hold more women in absolute terms.
- Use industries to pick target employers, then use your pitch to explain the move; industry alone doesn't tell you who is open to moving.

## Specialisms with more women in a role

- **id:** `diversity-specialisms`
- **What you get:** Women's share (inferred) across up to 5 specialisms inside one role in one place (for example compliance-focused vs testing-focused security analysts), against the role as a whole, so you know which specialism to lead sourcing and job ads with, or that the mix is much the same throughout.
- **Use it when:** You are writing a brief or job ad for one role and want to know whether some areas of work inside it hold a more balanced pool than others. Use "Adjacent roles with more women" instead to look at neighbouring roles, and "Gender mix of a talent pool" for the role as a whole. Use "Requirements that narrow the women's pool" to test a hiring manager's must-have list.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); Job title (e.g. cyber security analyst); Place (e.g. London); Specialisms (optional) (e.g. governance and compliance: ISO 27001, Auditing; penetration testing); Context (optional) (e.g. we hire 12 a year; the team is 18% women)

### Detailed prompt

```text
Act as my diversity sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Cyber Security Analyst]
- Job title: [as people write it on profiles, e.g. cyber security analyst]
- Place: [city, metro area or country, e.g. London]
- Specialisms (optional): [up to 5, each 1–3 skills, e.g. "compliance: ISO 27001, Auditing"; default: you pick]
- Context (optional): [e.g. "we hire 12 a year" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. Get Draup's skill list for the role (ordered).
2. Use my specialisms, or build up to 5 (editable default) distinct areas of work from the top 40 skills on that list, 1–3 skills each, skipping generic ones. Say which skills sit in each.
3. Baseline: count Draup profiles currently holding the job title in the place by inferred gender (women, men, unknown).
4. For each specialism, rerun the count with its skills added (any of them); retry an empty count once with Draup's closest skill name.
5. Per row: profiles, women among known = women ÷ (women + men), unknown share, gap to the baseline in points, and reach = profiles ÷ baseline profiles.
6. Verdict per specialism, first match wins:
   - "Thin" if under 100 profiles (editable default);
   - "More balanced" if 5+ points above the baseline (100–299 profiles) or 3+ points (300+) (editable defaults);
   - "Less balanced" if the same gaps below;
   - "In line" otherwise.
   Mark any row above 15% unknown as directional.

OUTPUT
- Bottom line: 2 sentences: whether any specialism holds a more balanced pool, and what that means for sourcing and the brief.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Specialisms": Specialism | Profiles | Women among known % | vs role (pts) | Verdict. The whole role first, then highest share first.
- "How to use it": up to 3 bullets: the specialism to lead sourcing and the ad with; any requirement that may narrow the pool needlessly (to check with the hiring manager); whether the mix is the same throughout.
- Gaps: skills are self-listed and unverified, and the role count includes profiles listing none of them; Draup doesn't show why shares differ. Check your team's mix and applicant data.
- Detail: skills in each group, men and unknown shares, reach.

RULES
- Rows overlap: never add them up or present them as a split of the role. If every row sits below the role, compare specialisms with each other.
- If every specialism is "In line" or "Thin", or the non-thin rows span under 5 points (editable default), say there is no meaningful difference and point to "Adjacent roles with more women" for bigger levers.
- Use this to widen sourcing and test requirements, never to steer anyone by gender.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by skill and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare women's share (inferred, among known gender) across up to 5 specialisms of [Role] titled [Job title] in [Place], using skill-filtered Draup profile counts against the whole role; say if there is no meaningful difference.
```

### Follow-ups

- Rewrite the job ad's requirements so the must-haves match the specialism we actually need and the rest move to nice-to-have. Check your Draup licence before publishing Draup data externally.
- Run the same specialisms for [Second place] and say whether the pattern holds there.
- For the most balanced specialism, which employers in this place have the most women with those skills?
- Run "Adjacent roles with more women" for this role and place to compare the specialism route with neighbouring roles.

### Tips

- Specialisms often differ less than people expect; a "no meaningful difference" answer is still useful because it moves attention to cities, adjacent roles or the job ad.
- Group two or three closely related skills per specialism; single niche skills often return too few profiles to compare.
- Long must-have lists can narrow any pool; test which requirements really need to be on day one.

## Where women in a role worked before

- **id:** `diversity-worked-before`
- **What you get:** The 10–15 earlier employers that women now in a role in one place most often came from (inferred gender, aggregate counts), grouped by type, so you can recruit from proven feeders and spot routes in from other industries.
- **Use it when:** You are building a diverse sourcing list and want feeder companies and routes from other industries rather than today's employers. Use "Where women in a role work" instead for current employers and their teams' share, and "Where women in a role studied" for schools.
- **Best for:** Recruiter & Sourcer, DEI & Early Careers, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. data analyst); Place (e.g. Kraków); Title variants (optional) (e.g. business intelligence analyst); Experience band (optional) (e.g. 0–5 years); Context (optional) (e.g. we want a returner track)

### Detailed prompt

```text
Act as my diversity sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data analyst]
- Place: [city or metro area, e.g. Kraków]
- Title variants (optional): [up to 2, e.g. business intelligence analyst]
- Experience band (optional): [total years, e.g. 0–5 years for early-career feeders; default: all]
- Context (optional): [e.g. "we want a returner track" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender; work out women among known = women ÷ (women + men).
3. Pull the earlier employers of women currently holding those titles in the place (with any band). Work from its top 100 rows. If it fails or times out, retry once with a band or a narrower place and say so.
4. Merge spelling variants and units of one group (note merges), then sort into types:
   - "Same field": employers that typically hire this role;
   - "Other industries": employers outside the role's usual industries (industry moves, not career changes);
   - "Education": universities, research institutes, student groups;
   - "Staffing and training": staffing, RPO, bootcamps and training firms;
   - "Other": self-employed, freelance and unclear names.
5. Keep the top 15 employers by women count, excluding Education and Other. Work out concentration = the top 10's combined count ÷ the sum of all rows in the same list.

OUTPUT
- Bottom line: 2 sentences: where women in this role came from and what it means for my sourcing list.
- Recommended next step: one concrete action (e.g. who approaches which 5 feeders, by when) and the single number that justifies it.
- "Feeder employers": Rank | Employer | Women (mentions) | Type | Note (merges, staffing). Top 10.
- "Routes in": 3 bullets: the strongest feeder type and its count, the clearest other-industry route, and what the Education and Staffing counts suggest (e.g. graduate entry, contractor-to-permanent).
- Gaps: one person can list several earlier employers, so counts are mentions, not people; Draup doesn't show earlier job titles, when or why people moved, or women's share at each feeder.
- Detail: employers 11–15; type totals; merges made; the context counts.

RULES
- If concentration is under 15% (editable default) or no employer has 5+ mentions, call the feeders fragmented: favour type-level routes (industries, communities, returner programmes) over named companies.
- Under 50 mentions in total: directional; suggest title variants or a wider place.
- Show all ties at rank 10; label types as my reading of employer names.
- Use this for outreach only, never to single out or profile individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "mentions in Draup profiles, current holders"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows, merge spelling variants, and never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
List the top 10 earlier employers of women (inferred) now titled [Job title] in [Place] from Draup profiles, grouped by type (same field, other industries, education, staffing), with a concentration check; aggregate counts only.
```

### Follow-ups

- Turn the top 5 feeders into a sourcing target list with one pitch angle each.
- Repeat for the 0–5 years band only, to see the early-career feeders.
- For the strongest other-industry route, run "Adjacent roles with more women" to see the skills gap.
- Combine these feeders with the top employers from "Where women in a role work" and the schools from "Where women in a role studied" into a 30-day recruiter plan.

### Tips

- Large shared-service and consulting centres often appear as feeders; they can be strong sources even when their current teams are not especially balanced.
- Feeders from other industries are often the quickest way to widen a pool: check which skills transfer before you write them off.
- City-level searches usually work better than a whole country, which can produce a list too long to read.

## Quarterly representation snapshot for key roles

- **id:** `diversity-quarterly-snapshot`
- **What you get:** One table of women's share (inferred) for up to 4 key roles in 1–2 sites, with movement since last quarter and your own figures against the market, ready for a DEI council pack.
- **Use it when:** You report to a DEI council or leadership team every quarter and want the external market view for your key roles in one table. Use "Compare gender mix across cities" instead for one role across up to 5 cities, and "Gender mix of a talent pool" for a deep look at one role in one place.
- **Best for:** DEI & Early Careers, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Data Engineer, Data Scientist, Product Manager); Sites (e.g. Toronto, Austin); Last quarter's figures (optional) (e.g. paste last quarter's table from this prompt); Our figures (optional) (e.g. Data Engineer Toronto 21%; Product Manager Toronto 35%); Context (optional) (e.g. for the Q1 DEI council pack)

### Detailed prompt

```text
Act as my DEI reporting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 Draup roles, e.g. Data Engineer, Data Scientist, Product Manager]
- Sites: [1–2 cities or metro areas, e.g. Toronto, Austin]
- Last quarter's figures (optional): [paste last quarter's table from this prompt; blank = first baseline]
- Our figures (optional): [our women % per role and site from HR data, e.g. "Data Engineer Toronto 21%"]
- Context (optional): [e.g. "Q1 DEI council pack" — skip if you ran the start-here prompt]

STEPS
1. Resolve roles (one search each) and sites to Draup's exact names; say which were used and keep any nearest-role substitute every quarter. First pass: 3 roles × 2 sites (editable default); offer the fourth.
2. For each role and site (one of each per pull), get Draup's gender split: % women, men, unknown. If two sites return an identical split for a role, pull it worldwide once: a match means the site wasn't applied; retry once.
3. For each site, pull Draup's talent estimate for all its roles in one request, for profile counts and refresh dates.
4. Per row: women among known = women ÷ (women + men), and the unknown share.
5. If last quarter's figures are pasted, movement per row in points, first match wins:
   - "Not comparable" if the row's role, site or measure changed, or either quarter is directional;
   - "Up" if +1.0 point or more; "Down" if −1.0 or less (editable defaults);
   - "Steady" otherwise.
6. If our figures are given: ours minus the market, in points.

OUTPUT
- Bottom line: 2 sentences: where the market is most and least balanced, what moved since last quarter (or "first baseline"), and what it means.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Snapshot": Role · Site | Women among known % | Unknown % | Change (pts) | Ours vs market (pts). "–" where an input is missing; * marks directional rows.
- "For the council": 3 bullets: the biggest site gap for one role, the largest move (first run: the least balanced row), and where we sit furthest below the market.
- Gaps: Draup describes the external market, not our workforce, and moves can come from Draup refreshing its profiles. Report our hires, exits and promotions from HR data.
- Detail: profile counts, men %, worldwide checks, refresh dates, and a paste-ready copy of this table.

RULES
- A row under 200 profiles or above 15% unknown (editable defaults) is directional: mark it and give it no movement verdict.
- Never attribute a market move to our programmes; if the refresh date is newer than last quarter's, say the move may partly reflect it.
- Keep the same roles, sites and order every quarter.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "points vs last quarter"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and site I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Sites], show women's share (inferred, among known gender) from Draup in one table, with change since [Last quarter's figures] and [Our figures] against the market; mark thin rows and data refreshes.
```

### Follow-ups

- Turn the snapshot into one slide for the DEI council with three talking points. Check your Draup licence before publishing Draup data externally.
- For the row where our figure sits furthest below the market, run "Set a realistic representation goal" for next year's hires.
- Add a third site, [Site], to the snapshot and keep the same roles.
- For the least balanced role, run "Women's share by career stage" to see where the share drops.

### Tips

- Save each quarter's table where the council can find it; pasting it back next quarter is what makes movement visible.
- Market shares usually move slowly; a steady market with a moving internal figure is often the more interesting story.
- Keep role names and sites identical each quarter; a renamed role breaks the comparison.

## Explain our gender figures to a manager

- **id:** `diversity-explain-figures`
- **What you get:** A plain-language note (about 200 words) a hiring manager can read in a minute: what Draup's gender figure for a role means, what the unknown share is, why it is a market benchmark rather than a quota or our headcount, and why a small team's outcome is a range.
- **Use it when:** A hiring manager or business leader asks what a gender figure means, why a goal is a range, or why Draup's number differs from HR data. Use "Gender mix of a talent pool" first if you don't have a figure yet, and "Set a realistic representation goal" to work out a goal for a hiring plan.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Figures to explain (e.g. Data Engineer in Toronto); Audience (e.g. a hiring manager for a 6-person data team); Our figure (optional) (e.g. our data team is 18% women); Hires or team size (optional) (e.g. 6 hires next year); Question to answer (optional) (e.g. why can't we promise 40% women on this team?)

### Detailed prompt

```text
Act as my DEI communications partner. Use Draup for Talent for every fact and its help centre for methods.

INPUTS (edit these)
- Figures to explain: [paste an answer from another prompt in this section, or give a role and place, e.g. Data Engineer in Toronto]
- Audience: [e.g. a hiring manager for a 6-person data team; default: a hiring manager]
- Our figure (optional): [our team's women % from HR data, e.g. 18%]
- Hires or team size (optional): [e.g. 6 hires next year]
- Question to answer (optional): [e.g. "why can't we promise 40% women on this team?"]

STEPS
1. If I pasted figures, use them as given; don't re-pull. If I gave a role and place: resolve them, pull Draup's gender split (% women, men, unknown) for the role in the place, and the profile count behind Draup's talent estimate for it.
2. Ask Draup's help centre how gender is determined for profiles, what the unknown share means, and how the talent estimate differs from profile counts. Use only what comes back; name the articles.
3. Main figure: women among known = women ÷ (women + men), with the unknown share beside it.
4. If hires or team size is given (N), expected women = N × p (p = women among known), and a likely range = expected ± 1.28 × √(N × p × (1 − p)), rounded to whole people, within 0 to N (an 80% range).
5. If our figure is given: the gap to the market in points; note that HR data covers our people, while Draup's figure is inferred from public profiles across the market.

OUTPUT
- Bottom line: 2 sentences in plain words: what the market figure is and the one thing the manager should do with it.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "The note" (about 200 words, ready to send): what the number is; what the unknown share is; why it is a market benchmark, not a quota or our headcount; why a small team's outcome swings (the range); and what we will do (e.g. widen sourcing, check every slate).
- "Questions they may ask": 3 short Q&As (e.g. "Is this our data?", "Why not 50%?", "Can we filter candidates by gender?": no; it is used to widen sourcing only).
- Gaps: Draup has no self-reported gender, non-binary identities, ethnicity, applicant or offer data; check local law and policy before stating goals.
- Detail: the figures used, the help-centre articles, the arithmetic.

RULES
- Plain language, no statistical jargon; at most 4 numbers in the note.
- Never describe the figure as a target, quota or selection rule, and never suggest using gender to screen, rank or select candidates.
- If the help centre gives an accuracy figure, attribute it to Draup ("Draup reports …"); add no accuracy claims of your own.
- Keep every number as Draup or the pasted answer gives it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "women hires, expected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size, and never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Keep to about 400 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Write a plain-language note for [Audience] explaining Draup's gender figure for [Figures to explain]: what it measures, the unknown share, benchmark not quota, and the likely range for [Hires or team size]; add 3 likely questions.
```

### Follow-ups

- Shorten the note to three sentences I can paste into a chat message.
- Rewrite the note for a leadership team, adding the goal range for our whole hiring plan from "Set a realistic representation goal".
- Draft a short FAQ for all hiring managers on how we use market gender data. Check your Draup licence before publishing Draup data externally.
- Suggest two sourcing actions the manager can take this month, each tied to a number from this answer.

### Tips

- Lead with what the number is for (widening the search), not with the method; managers engage more with the action than with the statistics.
- Showing a range for a small team often defuses the "why didn't we hit the goal?" conversation before it starts.
- Keep the unknown share visible; it signals the figure is honest about its limits.

## Slate odds for all open requisitions

- **id:** `diversity-slate-portfolio`
- **What you get:** One table of gender-balanced slate odds across up to 5 open requisitions (inferred gender, Draup profiles): women's share of each qualified pool, the chance a slate meets its target, the longlist needed, a feasible, stretch or unrealistic verdict, and one tested lever for the hardest requisitions.
- **Use it when:** You track several open requisitions with slate goals and want one view for a weekly TA review or a DEI council. Use "Is a balanced shortlist realistic here?" instead for a deep check of one requisition with a market cross-check and three levers, and "Set a realistic representation goal" for a target across a whole hiring plan.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Requisitions (e.g. Data Engineer · data engineer · Chicago · 7+ years · 2 women in 5; Product Manager · product manager, senior product manager · Bengaluru · 5–12 years · 2 women in 5); Default slate target (optional) (e.g. at least 2 women in a final slate of 5); Context (optional) (e.g. Q3 requisition review; 14 open)

### Detailed prompt

```text
Act as my talent-acquisition analyst for diverse slates. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Requisitions: [up to 5, one per line: name · titles as written on profiles (up to 3) · place · experience band · slate target, e.g. "Data Engineer · data engineer · Chicago · 7+ years · 2 women in 5"]
- Default slate target (optional): [for lines without one, e.g. 2 women in a slate of 5]
- Context (optional): [e.g. "Q3 requisition review" — skip if you ran the start-here prompt]

STEPS
1. Resolve all places to Draup's exact names in one lookup; say which were used. First pass: 5 requisitions (editable default); list any left out.
2. Per requisition, count Draup profiles holding its titles in its place and band by inferred gender. p = women among known = women ÷ (women + men). A missing unknown row means 0 unknown. An empty count means a name wasn't recognised, not zero: retry once with the closest title.
3. From each target take n (slate size) and k (women wanted): expected women per slate = n × p; chance of at least k women if candidates mirror the pool (binomial); longlist = the smallest number of qualified candidates giving an 80% chance (editable default) of k or more.
4. Verdict, first match wins: "Not in Draup" if still empty; "Thin" if under 50 women profiles (editable default), odds directional; "Feasible" at 60%+; "Stretch" at 30–59%; "Unrealistic" under 30% (editable defaults).
5. For up to 3 requisitions that are not Feasible (lowest chance first), test one lever each with one count: the band widened 2 years each side, or, without a band, the whole country (Draup's exact name). Report the new p, change in points and new chance; offer the rest.

OUTPUT
- Bottom line: 2 sentences: how many requisitions are feasible, stretch, unrealistic or thin, the hardest one, and what it means for slate commitments.
- Recommended next step: one concrete action (who changes what on which requisition, by when) and the single number that justifies it.
- "Slate odds": Requisition | Women among known % | Chance slate meets target % | Longlist (80%) | Verdict. Unrealistic, Thin, Stretch, Feasible, then lowest chance first; "Not in Draup" last.
- "Levers tested": one bullet each: lever, new women among known %, change (pts), new chance.
- Gaps: Draup doesn't see who applies or is open to a move; check pass-through rates by gender and local rules on slate goals.
- Detail: gender counts, n, k, expected women per slate, the formula with numbers, requisitions left out.

RULES
- Odds depend on slate size: say so when sizes differ.
- The odds assume candidates mirror the market; if my funnel loses women faster, real odds are lower.
- A lever can lower p (a country can be less balanced than a city): report it either way; recommend it only if p rises 3+ points (editable default).
- Word this as a sourcing-effort estimate, never a quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 7+ years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every requisition, title and place came back; a missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling or title, else write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band each row used.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For each open requisition [Requisitions] (role · titles · place · band · slate target), up to 5, show women's share (Draup, inferred), the chance a slate meets its target, the longlist needed, a verdict, and one lever for the hardest.
```

### Follow-ups

- For the hardest requisition, run "Is a balanced shortlist realistic here?" to test titles and geography as well as the band.
- Write a short note to each hiring manager whose requisition is a stretch or unrealistic, with the longlist we need and the lever we recommend.
- Add the next 5 requisitions and merge them into the same table.
- Turn this table into one slide for the DEI council. Check your Draup licence before publishing Draup data externally.

### Tips

- Paste requisitions in the same format every cycle so the table compares cleanly from one review to the next.
- A longlist far larger than your usual pipeline is often the clearest way to show a hiring manager why a band or location needs to change.
- Thin pools often move more with a wider geography or a remote option than with more sourcing hours in the same city.

## Requirements that narrow the women's pool

- **id:** `diversity-requirements-check`
- **What you get:** For one role in one place, women's share (inferred) among profiles that meet each must-have on its own (experience and up to 4 skills) and all of them together, against the whole pool, so you can show a hiring manager which requirement narrows the women's pool, which narrows everyone, and which make no difference.
- **Use it when:** A hiring manager hands you a long must-have list and you want evidence before the job ad or intake brief is signed off. Use "Specialisms with more women in a role" instead to compare areas of work inside a role (which one to lead the ad with), and "Is a balanced shortlist realistic here?" for slate odds on one requisition.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Job titles (e.g. data engineer); Place (e.g. Chicago); Experience must-have (e.g. 7+ years); Skill must-haves (e.g. Apache Spark, Apache Kafka, Snowflake or BigQuery, Python); Context (optional) (e.g. the last ad drew few women applicants)

### Detailed prompt

```text
Act as my inclusive-hiring analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Job titles: [up to 2, as written on profiles, e.g. data engineer]
- Place: [city, metro area or country, e.g. Chicago]
- Experience must-have: [total years, e.g. 7+ years; blank = none]
- Skill must-haves: [up to 4 (editable default); write "A or B" where either will do, e.g. Apache Spark, Apache Kafka, Snowflake or BigQuery, Python]
- Context (optional): [e.g. "the last ad drew few women applicants" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place and each skill to Draup's exact names; say which were used. Retry an unrecognised skill once with Draup's closest name, else mark it "Not in Draup". First pass: 4 skill requirements; list any left out.
2. Baseline: count Draup profiles holding the titles in the place by inferred gender (women, men, unknown), no requirements.
3. One count per requirement on its own: the band, then each skill requirement ("A or B" counts profiles listing either).
4. All together: the band plus every skill requirement, each required.
5. Per row: profiles, reach = profiles ÷ baseline profiles, women among known = women ÷ (women + men), unknown share, gap to the baseline in points.
6. Verdict per requirement and for all together, first match wins:
   - "Thin" if under 100 profiles (editable default);
   - "Narrows women's pool" if 3+ points below the baseline (300+ profiles) or 5+ points (100–299) (editable defaults);
   - "Widens women's pool" if the same gaps above;
   - "Neutral" otherwise.
   Separately mark "narrows everyone" where reach is under 30% (editable default).

OUTPUT
- Bottom line: 2 sentences: which requirement (if any) narrows the women's pool most, how far all together shrink the pool, and what it means for the brief.
- Recommended next step: one concrete action (e.g. which requirement the recruiter asks the hiring manager to make nice-to-have, by when) and the number behind it.
- "Requirement check": Requirement | Profiles (reach %) | Women among known % | vs baseline (pts) | Verdict. Baseline first, then each requirement, then "All together".
- "For the hiring manager": up to 3 bullets: the requirement that lowers women's share most, the one that narrows everyone most, and what the all-together pool means for the longlist; each framed as a question.
- Gaps: skills are self-listed, so a skill filter only finds people who list the skill; Draup can't say whether a requirement is truly needed or how applicants self-select. Compare applicant data by gender before and after changing the ad.
- Detail: gender counts per row, skill names used, anything left out.

RULES
- Rows overlap: never add them up or multiply shares to estimate a combined effect; use the all-together count.
- If every requirement is "Neutral" or "Thin", say no single requirement meaningfully changes women's share; the bigger levers are usually reach (pool size) and geography.
- Under 50 women profiles in the all-together row (editable default): say the final pool is thin whatever the share.
- Use this to test requirements, never to steer anyone by gender.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title, skill and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "points vs baseline"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every title, skill and place came back; a missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, else write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Say which filters each row used.
- People data is aggregate only: counts by skill and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Test [Job titles] in [Place]: women's share (inferred, among known) with each must-have ([Experience must-have], up to 4 [Skill must-haves]) alone and all together, against the whole pool; show which requirement narrows the women's pool or everyone.
```

### Follow-ups

- Rewrite the job ad's requirements, keeping as must-haves only those the hiring manager confirms are needed on day one. Check your Draup licence before publishing Draup data externally.
- Rerun the check with the experience must-have at [Shorter band] and show how the pool and women's share change.
- Run "Is a balanced shortlist realistic here?" using the all-together pool as the qualified pool.
- Run the same check for [Second place] and say whether the pattern holds there.

### Tips

- Experience bands often shrink a pool more than any single skill; test the band the job truly needs.
- Write closely related tools as one "A or B" requirement when the team would accept either.
- Requirements often move women's share by only a point or two; the reach column is usually the stronger argument with a hiring manager.

## Bootcamp and community routes into a role

- **id:** `diversity-nondegree-routes`
- **What you get:** The community and technical colleges, bootcamps, non-profit training programmes and certificate programmes that appear most on the profiles of women currently in a role in one place (inferred gender, aggregate counts), ranked as partner channels for routes in that don't need a four-year degree.
- **Use it when:** You want entry routes beyond universities: community-college partnerships, bootcamp or non-profit hiring pipelines, apprenticeship or returner programmes. Use "Where women in a role studied" instead for degree-granting institutions, and "Big STEM campuses with gender balance" to rank campuses by graduate output and gender mix.
- **Best for:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. data analyst); Place (e.g. Chicago); Title variants (optional) (e.g. reporting analyst); Experience band (optional) (e.g. 0–5 years for recent entrants)

### Detailed prompt

```text
Act as my early-careers and diversity partnerships lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as people write it on profiles, e.g. data analyst]
- Place: [city or metro area, e.g. Chicago]
- Title variants (optional): [up to 2, e.g. reporting analyst]
- Experience band (optional): [total years, e.g. 0–5 years for recent entrants; default: all]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Search the title and variants as written on profiles; say which.
2. For context, count profiles with those titles in the place by inferred gender; work out women among known = women ÷ (women + men).
3. Pull the schools listed by women with those titles in the place (with any band). Drop high schools, study-abroad providers and junk; set four-year institutions aside as one total. Sort the rest:
   - "Community and technical colleges": two-year public colleges, technical colleges, polytechnics and diploma institutes;
   - "Bootcamps": paid intensive coding, data or design programmes;
   - "Non-profit and workforce programmes": free or sponsored training, apprenticeship and returner programmes;
   - "Online platforms": course providers with no local campus.
   Merge campus and spelling variants (a college system's campuses become one row).
4. Pull the certifications listed by the same women. Merge variants and a certificate programme's course modules into the programme; drop unrelated licences and courses (first aid, general workplace courses). Keep the top 5.
5. Per type: total mentions, and non-degree share = non-degree mentions ÷ all cleaned school mentions in the same list. Rank channels by mentions.

OUTPUT
- Bottom line: 2 sentences: how much of the women's school list is non-degree routes, the strongest channel type, and what it means for partnerships.
- Recommended next step: one concrete action (e.g. which team approaches which 3 channels, by when) and the single number that justifies it.
- "Partner channels": Rank | Channel | Type | Women (mentions) | Note (local or online, campuses merged). Top 10.
- "Certificate programmes": up to 5 bullets: programme, mentions, and a partnership idea (e.g. sponsored seats, a capstone project, interviews for completers).
- Gaps: a programme on a profile doesn't show it led to the job; Draup doesn't show completion dates, cohort gender mix or placement rates. Check programme outcomes and where your hires trained.
- Detail: type totals, the four-year institution total, merges made, the context counts.

RULES
- One base: shares within the cleaned school list only; never divide by the role's profile count, and never across the school and certification lists.
- Under 20 non-degree mentions (editable default): call it thin; suggest title variants, the whole country or "Where women in a role studied".
- A list near 500 rows is cut short at the tail: one-off programmes may be missing and counts are lower bounds; say so.
- Describe programmes, never people: infer nothing about people from programme names, and don't rate programme quality.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "mentions in Draup profiles, current holders"; "% of the cleaned school list"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest title, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by school and certification. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
From Draup profiles of women (inferred) titled [Job title] in [Place], rank the community colleges, bootcamps, non-profit programmes and certificate programmes they list, merged and cleaned, as partner channels for non-degree routes in.
```

### Follow-ups

- Run this for the 0–5 years band only, to see which routes recent entrants used.
- Draft an outreach email to the top community college's career office proposing a pathway into this role. Check your Draup licence before publishing Draup data externally.
- Run "Where women in a role studied" for the same title and place to compare degree and non-degree routes.
- Which employers in this place have the most women in this role, so we can pair these channels with target employers?

### Tips

- College systems often list each campus separately; one partnership with the system can reach all of them.
- Non-profit and workforce programmes often welcome employer partners for mock interviews, capstones or hiring commitments; these cost little and build a steady pipeline.
- Certificate programmes show which skills entrants are building; matching junior job ads to them can widen the pool.

## Balance the intake across graduate tracks

- **id:** `diversity-graduate-track-mix`
- **What you get:** For a graduate intake split across several tracks in one place, the women's share a market-mirroring intake would deliver, a range, and whether shifting places between tracks or stronger campus work is the bigger lever for your goal.
- **Use it when:** Once a year when places per graduate track (software, data, design, test) are being set for one country or city and leadership wants a gender-balance goal. Use "Gender goal for our graduate intake" instead for one graduate role split across several cities, and "Adjacent roles with more women" to widen an experienced-hire search through neighbouring roles.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Place (e.g. London); Graduate tracks and places (e.g. Software Development Engineer 14; Data Analyst 4; UI/UX Designer 2); Entry titles per track (optional) (e.g. graduate software engineer, junior software engineer; junior data analyst; junior ux designer); Proposed goal (optional) (e.g. 35% of the intake are women); Context (optional) (e.g. Northwind Health can move 2 places between tracks)

### Detailed prompt

```text
Act as my early-careers planner with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one metro area or country, e.g. London]
- Graduate tracks and places: [up to 4 roles with places, e.g. "Software Development Engineer 14; Data Analyst 4; UI/UX Designer 2"]
- Entry titles per track (optional): [as on profiles, e.g. "graduate software engineer; junior data analyst"; blank = role name with graduate, junior, associate, trainee forms]
- Proposed goal (optional): [women's share of the intake, e.g. 35%]
- Context (optional): [e.g. "only 2 places can move" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place and tracks to Draup's exact names (nearest role where needed); say which names and titles were used. First pass: 3 tracks (editable default), about 13 lookups; offer the rest.
2. Per track: Draup profiles holding the entry titles in the place with 0–2 years' experience (editable default), by inferred gender (women, men, unknown). p = women ÷ (women + men).
3. Per track: Draup's all-experience gender split for the role there; gap to p in points.
4. Per track: postings for the role in the place asking for 0–2 years, last 12 complete months (sum all industries, including none).
5. Expected women hires = Σ places × p; intake share; 80% range = expected ± 1.28 × √(Σ places × p × (1 − p)), rounded.
6. Mix test: move 2 places (editable default) from the lowest-p track to the highest-p non-thin track; show the change in expected women hires and share.
7. Campus test: gain from lifting the largest track's p by 5 points (editable default) = its places × 0.05. With a goal, also the p that track needs to reach the goal with the mix unchanged, and its gap to today's p.
8. With a goal: goal hires (rounded up); multiple = goal hires ÷ expected. Verdict (editable defaults; first match wins): "Within market" at 1.0 or below; "Realistic stretch" up to 1.25; "Stretch: needs a campus and sourcing plan" up to 1.5; "Beyond the market" above.
9. Main lever: "Mix" if step 6 gains more expected women hires than step 7, "Campus" otherwise; within 0.2 hires is "Both, equally".

OUTPUT
- Bottom line: 2 sentences: the women's share a market-mirroring intake delivers and the main lever.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Intake by track": Track | Places | Women among known, 0–2 yrs (%) | Expected women hires | Entry postings, last 12 months. Plus Total.
- "Levers": goal check, mix test, campus test, main lever; one line each.
- Gaps: no applicant, offer or acceptance data by gender; figures reflect who holds those titles today, not who applies. Check your funnel and local law on goals and positive action.
- Detail: titles, counts, splits, formulas.

RULES
- Under 100 early-career profiles or over 15% unknown (editable defaults) is "Thin": directional, never the mix-test destination.
- Under 100 entry postings: extra places may be hard to fill; never the mix-test destination.
- Track sizes are a business decision: the mix test informs planning; it is never a reason to cut a track, a quota or a selection rule.
- A missing split is "Not in Draup": exclude its places and say how many.
- If p and the all-experience share differ by 3+ points, say the plan uses p.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data, not zero; retry once with the closest spelling or nearest role, then write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Gender figures are inferred shares of Draup profiles (with an unknown share), not of the talent pool. Aggregate counts only, never individuals; never infer ethnicity, age or other protected traits.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 420 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For a graduate intake in [Place] of [Graduate tracks and places], show each track's early-career women's share (inferred), expected women hires with a range, and whether moving places or campus work does more for [Proposed goal].
```

### Follow-ups

- Run "Big STEM campuses with gender balance" for the largest track in this place to plan the campus work the campus test assumes.
- Repeat the plan for our India intake with Indian entry titles and compare the main lever with this one.
- Show the result if the largest track's entry titles include apprentice and trainee forms.
- Turn the levers into a half-page note for the early-careers steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Moving places between tracks is often a smaller lever than it looks; campus and sourcing work in the biggest track usually matters more.
- Agree track sizes with the business first and use this as input to that conversation, not a substitute for it.
- Use the entry titles juniors actually hold in each country; generic titles can move a track's figure by several points.
- Small tracks with very balanced pools are worth protecting, but check their junior market is big enough to fill.

## Market context for our gender pay gap

- **id:** `diversity-pay-gap-context`
- **What you get:** For the 4–6 roles that make up most of your workforce in one place, Draup's median base pay beside women's share of each role's market, the point on the pay ladder where women's share drops most, whether the market mix tilts against women as pay rises, and where your own mix sits against market.
- **Use it when:** You are writing the narrative for a gender pay gap report or preparing for pay-transparency reporting and need to show how much of your gap reflects the market's occupational mix. Use "Women's share by career stage" to look at seniority within one role, and "Explain our gender figures to a manager" for a plain-language note on what the figures mean.
- **Best for:** Total Rewards & Compensation, DEI & Early Careers, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Place (e.g. United Kingdom); Roles (e.g. Shop Assistant, Store Manager, Buyer, Category Manager, eCommerce Manager); Our women's share (optional) (e.g. Shop Assistant 64%, Store Manager 38%, Category Manager 55%); Context (optional) (e.g. Contoso Retail, UK gap report narrative)

### Detailed prompt

```text
Act as my reward and inclusion analyst framing market context for our gender pay gap report. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one country or city, e.g. United Kingdom]
- Roles: [4–6 roles covering most of our workforce, e.g. Shop Assistant, Store Manager, Buyer, Category Manager, eCommerce Manager]
- Our women's share (optional): [your share of women in each role, e.g. "Shop Assistant 64%, Store Manager 38%, Category Manager 55%"]
- Context (optional): [e.g. "Contoso Retail, UK gap report narrative"]

STEPS
1. Resolve roles and place to Draup's exact names. In-house titles may not be Draup roles: use the nearest and say so.
2. One pay lookup for all Roles: median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled so.
3. Per role, one gender lookup in the Place: % women, % men, % unknown of Draup profiles.
4. Women's share of known = women ÷ (women + men). Show the unknown share beside it; if unknown is over 15% (editable default), mark "directional".
5. Order roles by Draup median, lowest first; placeholder-pay roles (see rules) stay out of steps 5–6 but keep their share row. Between neighbouring roles, the change in women's share of known (points); the largest drop is the "pinch point". If its two medians are under 10% apart (editable default), say the drop reflects occupation more than pay level.
6. Pattern, first match wins: under 3 usable roles = "too few roles"; women's share falls 10+ points from lowest- to highest-paid role (editable default) = "tilts against women as pay rises"; rises 10+ points = "tilts toward women"; otherwise "no clear tilt".
7. Our share given: ours − market share of known (points); 5+ above = "above market", 5+ below = "below market", else "in line".

OUTPUT
- Bottom line: 2 sentences: the market pattern, the pinch point and what it means for our narrative.
- Recommended next step: one action, owner and date, and the share behind it.
- "Role mix and pay" table: Role | Draup median (local) | Women, share of known (%) | Unknown (%) | Ours vs market. Lowest paid first; up to 6 rows.
- What it means: 3 bullets: whether the market mix may explain part of our gap, the pinch point, roles where we are below market.
- Gaps: Draup has no pay by gender, so no market gender pay gap or equal-pay view; gender shares come without profile counts, so thin roles cannot be flagged; your own gap needs payroll data, quartiles and job evaluation.
- Detail: 10th–90th, confidence, salaries, USD, % women / men / unknown per role.

RULES
- Never present the role mix as evidence that our gap is or is not fair; it is context only.
- Never estimate a market gender pay gap from these figures.
- One place per run; first pass 6 roles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the unit on every number (e.g. "% of Draup profiles, current"; "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup"; never silently drop an item.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last.
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never output individuals' names or profiles.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Place], show Draup's median base pay beside women's share of each role's market (of known gender), the pinch point where it drops most, whether the mix tilts against women, and how [Our women's share] compares.
```

### Follow-ups

- Run "Women's share by career stage" for the pinch-point role to see whether the drop happens with seniority inside it.
- Repeat this for [second country] so the group report uses the same method everywhere.
- Draft a 150-word market-context paragraph for our gap report, in neutral language. Check your Draup licence before publishing Draup data externally.
- Show which employers in [Place] have the highest women's share in the pinch-point role, as a recruiting lead.

### Tips

- Order your roles from lowest to highest paid in your own structure: the pinch point is easiest to read when the ladder matches your workforce.
- Market mix can explain part of a gap but never an unequal pay outcome within a role; keep the two messages separate in the report.
- Bring your own promotion and hiring rates by gender to the pinch-point role: that is usually where action plans start.

## Are we losing early-career women faster?

- **id:** `diversity-early-career-leavers`
- **What you get:** Women's share (inferred) among early-career people who have left your company in one place, set against your current early-career staff and the market, with a clear verdict and the types of employers women leavers work for now, so you know whether retention or intake is the bigger lever.
- **Use it when:** You run a graduate or early-careers programme and want an outside-in check on whether early-career women leave at a different mix than they stay, before a DEI council, a programme review or a retention fix. Use "Women's share by career stage" instead for a snapshot of the whole market by level, and "Where a rival's leavers go" for all-level talent moves at a company over the last 12 months.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. northwindhealth.com); Place (e.g. Bengaluru); Experience band (optional) (e.g. 0–4 years); Job title (optional) (e.g. software engineer)

### Detailed prompt

```text
Act as my DEI and early-careers analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Place: [city, metro area or country, e.g. Bengaluru]
- Experience band (optional): [total years; default 0–4 years (editable default)]
- Job title (optional): [as people write it on profiles, e.g. software engineer; blank = all roles]

STEPS
1. Resolve Place to Draup's exact name. Find my company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Current staff: count Draup profiles at my company now, in the place, with the band (and title), by inferred gender (women, men, unknown).
3. Early-career leavers: count profiles in the place, same band and title, that list my company as an earlier employer and work elsewhere now, by inferred gender. People back with us after an earlier stint (converted interns, returners) are excluded.
4. Market baseline: the same band and title in the place, all employers, by inferred gender.
5. Per group: women among known = women ÷ (women + men), and the unknown share. Gap = leavers' share minus current share, in points.
6. Verdict (first match wins; editable defaults): (a) either group under 30 known-gender profiles → "Too thin to read", counts only; (b) both 100+ known → gap +5 points or more "Watch: women over-represented among leavers", −5 or less "Women under-represented among leavers", else "In line"; (c) otherwise the same labels at ±8 points, marked "directional", else "No clear difference".
7. Pull the current employers of women leavers. Merge variants and a company's units; keep the top 15. Sort every row into a type: big tech and product; startups (include "stealth"); banks, finance and fintech; consulting, IT services and advisory; back to study (universities, student societies); other. Merge "X via agency" into X; blank employer = "unknown". If no employer has 3 or more (editable default), call the list fragmented and read types, not names.

OUTPUT
- Bottom line: 2 sentences: the verdict with both shares, and what it means for early-career retention or intake.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Staying vs left": Group | Profiles | Women among known % | Unknown % | Gap vs current (pts). Rows: current staff, leavers, market.
- "Where women leavers went": Type | Women leavers | Share % | Top names.
- Gaps: profiles carry no leaving date, so leavers are everyone who ever left, not a 12-month rate; earlier stints include internships, so many leavers may be unconverted interns; people who moved away are not counted; no exit reasons. Check exit and intern-conversion data by gender internally.
- Detail: raw counts, merged names, top 15 employers.

RULES
- Never divide leavers by current staff or call any figure an attrition rate: the groups cover different time spans.
- Use snapshot language about shares, never claims about why people left.
- If current staff sit 3+ points below the market (editable default), say intake may matter too. With no title, the market row mixes all occupations: rerun with our main graduate title before concluding.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the basis and unit on every number (e.g. "% of known gender, Draup profiles, 0–4 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve the place and company to Draup's exact names and say which were used. Check both came back in each answer: a missing row means Draup didn't recognise the name or has no data there, not zero; retry once with the closest spelling, then write "Not in Draup"; never silently drop an item.
- Shares are of Draup profiles, not official headcount or the estimated talent pool. People data is aggregate only. Never output individuals' names, profiles or contact details. Gender is inferred and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Our company] in [Place], compare women's share (inferred, among known) of current staff with 0–4 years' experience against early-career people who left us, and the market; give a verdict and where women leavers work now, grouped by type.
```

### Follow-ups

- Run the same check for [Rival website] in the same place and band so we can see whether our pattern is unusual.
- Repeat it with the job title [Job title, e.g. software engineer] so we compare like with like inside our biggest graduate track.
- Run it for our other graduate cities, [City 2] and [City 3] (e.g. Greater London and Austin), and put the three verdicts in one table.
- Draft a one-paragraph note for our DEI council on what this does and doesn't show. Check your Draup licence before publishing Draup data externally.

### Tips

- The job title filter matches people's current titles, so leavers who changed field drop out; run it once with and once without a title.
- A large 'back to study' group often means interns and placement students returning to university, not early-career exits; read it alongside your intern-conversion numbers.
- Small graduate programmes often land in 'directional' or 'too thin'; widening the band to 0–6 years or using the whole country usually gives a firmer read.
- Pair it with your HR system's exit data by gender: Draup shows where people went, your data shows when and why.
