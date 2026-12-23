# Prospect QA report

Generated 2026-12-23.

## Counts

- Rows in `prospects-2000.csv`: **2000** (target 2,000)
- Columns: 48 (all 48 required fields present: yes)
- Duplicate root domains: 0
- Duplicate normalized company names: 0
- Tier distribution: A 162, B 1714, C 124; rows scoring under 50: 0
- Score arithmetic check (four sub-scores sum to overall): 2000/2000 rows pass
- Tier matches score band: 2000/2000 rows pass
- Evidence confidence: high 1121, medium 778, low 101
- Eligibility confidence: high 1554, medium 417, low 29

## Missing-field count

Fields that are legitimately blank or 'unknown' for many rows:

- `likely_decision_maker_name` = unknown: 1974 rows (named only where publicly listed and hand-vetted)
- `public_business_email` blank: 435 rows (filled only when the brand prints a role address on its own site)
- `linkedin_url` blank: 1642; `instagram_url` blank: 77; `contact_url` blank: 104
- `last_contacted_date` blank: 2000 (nothing has been contacted)

Required fields with any blanks:

- none

## Source coverage

- Rows with at least one source URL: 2000/2000
- Rows with an AOV source URL: 2000/2000
- Rows with two money signals and two spend signals recorded: 2000/2000
- Rows hand-vetted with external sources: 29

## Spot-check of 25 random rows against their sources

Method: each sampled row's homepage was fetched again (one request plus the contact page) after the list was built, and the fresh reading was compared with what the CSV records. 'Tags' compares the ad/attribution/email tools named in the row's spend signals.

| # | Company | Site loads | Shopify matches | Price estimate matches | Spend tags still present | Verdict |
|---|---|---|---|---|---|---|
| 1 | QALO (qalo.com) | yes | yes | yes | 2/2 | consistent |
| 2 | Tyrol Pickleball Shoes (tyrolpickleball.com) | yes | yes | yes | 3/3 | consistent |
| 3 | Newtral (newtralchair.com) | yes | yes | yes | 2/2 | consistent |
| 4 | Christy Dawn (christydawn.com) | yes | yes | yes | 6/6 | consistent |
| 5 | Crap Eyewear (crapeyewear.com) | yes | yes | yes | 8/8 | consistent |
| 6 | Thrive Causemetics (thrivecausemetics.com) | yes | yes | yes | 5/5 | consistent |
| 7 | Besame Cosmetics (besamecosmetics.com) | yes | yes | yes | 8/8 | consistent |
| 8 | MZ Skin (mzskin.com) | yes | yes | yes | 3/3 | consistent |
| 9 | Outdoor Research (outdoorresearch.com) | yes | yes | yes | 4/4 | consistent |
| 10 | Krimson Klover (krimsonklover.com) | yes | yes | yes | 5/5 | consistent |
| 11 | Versa Gripps (versagripps.com) | yes | yes | yes | 6/6 | consistent |
| 12 | Rishi Tea & Botanicals (rishi-tea.com) | yes | yes | yes | 5/5 | consistent |
| 13 | Chargeasap (chargeasap.com) | yes | yes | yes | 3/3 | consistent |
| 14 | JK Boots (jkboots.com) | yes | yes | yes | 4/4 | consistent |
| 15 | MDSolarSciences (mdsolarsciences.com) | yes | yes | yes | 7/7 | consistent |
| 16 | Hanks Belts (hanksbelts.com) | yes | yes | yes | 5/5 | consistent |
| 17 | Margaret O'Leary (margaretoleary.com) | yes | yes | yes | 5/5 | consistent |
| 18 | Liforme (liforme.com) | yes | yes | yes | 6/6 | consistent |
| 19 | Beekman 1802 (beekman1802.com) | yes | yes | yes | 6/6 | consistent |
| 20 | Pelagic (pelagicgear.com) | yes | yes | n/a | 4/4 | consistent |
| 21 | REP Fitness (repfitness.com) | yes | yes | yes | 8/8 | consistent |
| 22 | Euphree (euphree.com) | yes | yes | yes | 4/4 | consistent |
| 23 | Feltman Brothers (feltmanbrothers.com) | yes | NO | yes | 5/5 | re-check before use |
| 24 | Caitlin Wilson (caitlinwilson.com) | yes | yes | yes | 5/5 | consistent |
| 25 | PERRIN Performance (perrin.com) | yes | yes | yes | 2/2 | consistent |

Result: 24 of 25 sampled rows fully consistent on re-check.

## Limits of this QA

- The re-check confirms the CSV reflects what the sites publish. It does not confirm revenue, ad spend levels, ownership or ChatGPT eligibility.
- Price estimates come from prices printed on the homepage, so sale banners and featured products move them.
- Company names for rows sourced from analyst knowledge were matched to the live site by domain; confirm the brand name on the site before writing to them.