## Reading the data well

These notes come from testing the prompts against live Draup data. The detailed prompts already apply them for you; they're here so you can read answers with confidence.

| Topic | What to know |
|---|---|
| Names | Draup matches its own names for roles, skills, cities and companies. A name it doesn't recognise quietly drops out of the answer, so the prompts check that everything came back and retry with Draup's spelling or the nearest role. |
| Talent size | A modelled estimate with a 95% range, built from profiles, job postings and official statistics. Skill or experience filters shrink the pool and remove the growth figure. |
| Supply growth | Projected yearly average over the next 3 years. A forecast, not history. |
| Profiles | Experience, gender, employer and school breakdowns are shares of Draup's profiles, not of the estimated pool. Never mix the two numbers. |
| Hiring difficulty | A relative 0–10 score, checked one place at a time. Scores within 0.3 points are a tie. |
| Pay | Annual base pay in local currency, with Draup's exchange rate for USD, a 10th–90th percentile range and a confidence level. Pay by experience band is a modelled median. Employer-level pay often rests on very few salaries. |
| Job postings | About the last 12 months. Employer lists include job boards and staffing firms, which the prompts remove or flag. Remote and hybrid shares are under-recorded; education requirements are not reliable. |
| Talent flow | Job moves, not people, over the 12 months ending about 3 months ago. The prompts remove the company's own subsidiaries and flag one-way bulk transfers. Coverage varies by company. |
| Employer brand | A 0–10 index from employee reviews. With few reviews, treat it as directional. The prompts use scores only, never individual reviews. |
| Gender | Inferred from profiles, with an unknown share. The library never infers ethnicity or other protected traits. |
| Locations | Governance, inflation and tax are country figures even for a city. Some cities have no city-level data; the prompts fall back to the country and say so. |
| News | 90 days by default, up to 365. Job-cut numbers are "as reported". |
| Universities | Graduate completions use US field-of-study names worldwide and usually carry no year; treat rankings as indicative. |
| Company headcount | Reported headcount and the people Draup tracks are different numbers; the prompts say which one they show. |
