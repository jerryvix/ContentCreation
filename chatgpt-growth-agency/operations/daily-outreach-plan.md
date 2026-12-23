# Daily Outreach Plan and 14-Day Sprint

For one person doing personalized, audit-led outreach by hand. Agency working name: First Answer Studio [TODO: confirm agency name].

Goal of the sprint: one paid founding client ($2,500 setup + $1,000 a month). Nothing here is sent automatically. Jerry sends every message himself.

## Daily target (normal working day)

| Activity | Target | Time |
|---|---|---|
| New first touches (all cold channels combined) | 10 to 15 | 2 to 2.5 hours |
| Follow-ups due today (touch 2 and 3) | All of them, usually 5 to 15 | 30 to 45 minutes |
| Warm-network or referral-partner messages | 2 to 3 | 20 minutes |
| Replies | Same day, within 2 hours during work hours | As needed |
| Audit prep for tomorrow's first touches | 10 to 15 short audits | 1.5 to 2 hours |
| CRM update | Every touch logged before closing the laptop | 10 minutes |

Why 10 to 15 and not 50: each first touch needs a real first line and a real finding from the brand's public site. Above 15 a day the personalization gets thin and the reply rate falls with it. This is a HYPOTHESIS to test against the numbers below.

Suggested channel mix for the 10 to 15 new first touches:

- Email: 6 to 9 (primary, when a named business email is public)
- LinkedIn connection notes: 3 to 5
- Instagram DMs: 0 to 5 (founder-led brands only, hard cap 5 a day)
- Contact forms: 0 to 2 (last resort, one per company ever)

One channel per prospect at a time. Don't email and DM the same person in the same week.

## Daily routine

- [ ] Morning (30 min): answer replies, confirm calls, check the `do_not_contact` list
- [ ] Block 1 (2 to 2.5 hours): send today's first touches, one at a time
- [ ] Block 2 (45 min): send follow-ups due today
- [ ] Block 3 (20 min): warm and partner messages
- [ ] Block 4 (1.5 to 2 hours): pick tomorrow's prospects from `prospects/` and prep their audits in `audits/`
- [ ] Close (10 min): update `operations/crm-tracker.csv` and set `next_action_date` on every open row

## Follow-up cadence

| Channel | Touch 1 | Touch 2 | Touch 3 | Then |
|---|---|---|---|---|
| Email | Day 0 | Day 3 to 4 | Day 8 to 10 (breakup) | Stop. Mark `no_response` |
| LinkedIn | Connection note day 0, first message on acceptance | 4 to 5 days later | 5 to 7 days after that | Stop |
| Instagram | Day 0 | Day 4 to 5 | Day 9 to 10 | Stop |
| Contact form | Day 0 | None | None | Stop |
| Warm network | Day 0 | Day 3 | None | Stop, try a different route in |

- Any reply stops the sequence and moves the prospect to a personal conversation
- Any opt-out is honored the same day on every channel
- Holiday adjustment: a follow-up that lands on Dec 24, 25, 31 or Jan 1 moves to the next working day
- No re-contact for at least 90 days after a completed sequence with no reply

## 14-day sprint calendar

Starts Wed Dec 23, 2026. Holiday weeks mean slower replies, so the plan leans on warm-network work and prep on Dec 24 to 25 and Dec 31 to Jan 1 and pushes the heavy cold volume to Dec 28 to 30 and Jan 4 to 5.

| Day | Date | Mode | New cold first touches | Main work |
|---|---|---|---|---|
| 1 | Wed Dec 23 | Launch | 10 (the top 10) | Finish the [TODO] fill-ins. Text the acquaintance (warm-network A). Send the top 10 with their audits. Send 3 warm messages. Build the warm list of 20 names |
| 2 | Thu Dec 24 | Light (Christmas Eve) | 0 to 5, morning only | 5 warm messages before noon. Prep audits for prospects 11 to 40. No cold sends after noon |
| 3 | Fri Dec 25 | Off (Christmas Day) | 0 | No outreach. Optional: 1 hour of audit prep |
| 4 | Sat Dec 26 | Prep | 0 | Prep audits for prospects 41 to 60. Record a 3-minute Loom walkthrough of one sample audit. Practice the sales call script out loud twice |
| 5 | Sun Dec 27 | Prep | 0 | Queue Monday's 15 first touches as drafts. Update the CRM. Rest |
| 6 | Mon Dec 28 | Full | 15 | Touch 2 to the Dec 23 top 10. 3 partner messages (warm-network E) |
| 7 | Tue Dec 29 | Full | 15 | Follow-ups due. Advice call with the acquaintance if booked. 2 warm messages |
| 8 | Wed Dec 30 | Full | 15 | Follow-ups due. First weekly review (see metrics). Ask for intros (warm-network C) if the advice call happened |
| 9 | Thu Dec 31 | Light (New Year's Eve) | 0 to 5, morning only | Touch 3 to any Dec 23 prospects due. Prep audits for next week. No sends after noon |
| 10 | Fri Jan 1 | Off (New Year's Day) | 0 | No outreach |
| 11 | Sat Jan 2 | Prep | 0 | Prep 30 audits for Jan 4 to 5. Review which first lines and findings got replies |
| 12 | Sun Jan 3 | Prep | 0 | Queue Monday's drafts. Draft "new year" versions of any first lines that mention holidays |
| 13 | Mon Jan 4 | Full | 15 | Follow-ups due (a big batch from Dec 28 to 30). 3 partner messages |
| 14 | Tue Jan 5 | Full | 15 | Follow-ups due. Second weekly review. Apply the decision rules below |

Sprint totals (if the plan is followed):

- New cold first touches: 85 to 95
- Warm and partner messages: 20 to 25
- Any call a prospect asks for on a light or off day still happens. The lighter days limit sending, not selling

After day 14 keep the same full-day rhythm (15 a day, five days a week) until the first client signs.

## Weekly metrics

Review every Wednesday (Dec 30, Jan 6) and at day 14. Pull the numbers from `operations/crm-tracker.csv`.

| Metric | How to count | Healthy range (ESTIMATE) |
|---|---|---|
| First touches sent | Rows with a `date_contacted` this week | 60 to 75 in a full week |
| Bounce rate (email) | Bounced / emails sent | Under 5% |
| Reply rate | Any reply / prospects with a completed touch 1 | 8% to 15% for personalized cold. Higher for warm |
| Positive reply rate | Positive replies / prospects contacted | 3% to 6% |
| Calls booked | `call_booked` = yes | 2 to 4 a full week |
| Show rate | Calls held / calls booked | 70% or more |
| Qualified rate | `qualified` = yes / calls held | 50% or more |
| Proposals sent | `proposal_sent` = yes | 1 to 2 a week once calls start |
| Close rate | Won / proposals sent | 20% to 35% |
| Opt-outs and negative replies | Count | Under 3% of contacted |
| Reply rate by channel and by first-line type | Split the above | Used for the message decisions below |

Every range in this table is an ESTIMATE for a new, unproven offer in a holiday period. None comes from a verified benchmark. Replace them with Jerry's own numbers after week 2.

## Pipeline target

All figures are ESTIMATES built on stated assumptions. They exist to show how much activity one client probably takes.

Assumptions:

- 10% of cold prospects reply after the full three-touch sequence
- 40% of replies turn into a held call
- 50% of held calls are qualified and receive a proposal
- 25% to 30% of proposals close
- Warm intros convert to calls at roughly 3 to 5 times the cold rate (HYPOTHESIS)

| Stage | Cold math | Count |
|---|---|---|
| Prospects contacted (full sequence) | | 200 |
| Replies | 200 x 10% | 20 |
| Calls held | 20 x 40% | 8 |
| Proposals | 8 x 50% | 4 |
| Paid pilots | 4 x 25% to 30% | 1 |

What this means:

- Cold alone needs about 200 prospects for one client. At 15 a day that is 13 to 14 full working days, which runs past this sprint into mid-January
- The 14-day plan sends about 90 cold first touches, which by this math yields 9 replies, 3 to 4 calls and 1 to 2 proposals
- The gap is closed by warm intros and partners. Two or three warm introductions can equal 50 to 100 cold touches. This is why day 1 starts with the acquaintance
- Honest read: landing the client inside 14 days is possible and landing it within 3 to 4 weeks is more likely, given the holidays

Sprint targets to hold yourself to:

- [ ] 85+ cold first touches sent
- [ ] 20+ warm or partner messages sent
- [ ] 8+ replies
- [ ] 4+ calls held
- [ ] 2+ proposals sent
- [ ] 1 paid pilot, or 2 proposals still open at day 14

## Decision rules

Change one thing at a time so the cause of any improvement is clear. Don't judge anything on fewer contacts than the trigger says. Replies during Dec 24 to Jan 1 run slow, so count a prospect only after its full sequence finishes.

### Change the message (first line, subject, hook)

- Trigger: 50 prospects have finished the sequence and the reply rate is under 5%
- Also trigger: opt-outs plus negative replies exceed 5% of contacted
- Action: rewrite the subject and first line. Lead with the single finding instead of the intro. Test the new version on the next 30 prospects against the old one
- Channel rule: if one channel's reply rate is under half of another's after 30 touches each, move its share to the better channel

### Change the call or qualification

- Trigger: 5 or more calls held and fewer than 2 qualified
- Action: the list is the problem. Tighten the prospect filters (order value, ad activity, decision-maker reachable) before sending more
- Trigger: show rate under 60% after 5 booked calls
- Action: send a confirmation with the audit attached the day before and offer shorter notice slots

### Change the price or terms

- Trigger: 4 or more proposals sent, 0 closed and at least 3 of the "no" answers name price or the upfront payment
- Action, in this order and one at a time:
  1. Keep the price and change the terms: $1,250 to start and $1,250 at launch is already the structure, so offer to start the $1,000 monthly fee only after the campaign is live
  2. Offer a smaller first step: a paid audit and setup plan at $500 that is credited toward the pilot
  3. Only then lower setup to $1,500 for the first client in exchange for a case study and a reference call
- Never drop below a price that covers the hours. Never work for free or for a share of revenue on an unproven channel
- Reverse trigger: 2 of the first 3 proposals close with no price pushback → raise setup to $3,500 for client three

### Change the offer

- Trigger: 6 or more calls held and 4 or more prospects say some version of "I only want [one part]" (only the agent, only the ads, only the profile)
- Action: split out that part as an entry offer priced in line with what the market charges (profile setup $100 to $499, agent build about $1,000, ads management $800 to $1,500 a month on vendor pages) and keep the full pilot as the upsell
- Trigger: 3 or more prospects say "we'll do it ourselves with the Shopify app"
- Action: lead with the parts the app doesn't do for them: agent knowledge base and guardrails, the 30-question acceptance test, tracking QA, weekly optimization and reporting

### Change the niche

- Trigger: 150 prospects have finished the sequence, fewer than 5 positive replies and fewer than 3 calls held, after at least one message change
- Also trigger: 5 or more qualified prospects decline for the same niche-level reason (for example "our customers don't use ChatGPT" or "our category can't advertise there")
- Action: test the secondary niche, high-value online-service businesses with trackable leads, on 50 prospects while continuing Shopify at half volume. Compare reply and call rates before switching fully
- Sub-niche rule: if one product category produces more than half of all positive replies, point the next 100 prospects at that category

### Stop or pause

- Trigger: 300 prospects through the full sequence, two message versions tested, one price or terms change tested and still no paid client
- Action: pause cold outreach for a week. Do 10 short customer-discovery calls with founders (no pitch) to learn what they would pay for, then rebuild the offer

## Rules that never change regardless of the numbers

- No guarantees of sales, ROAS, rankings or organic recommendations in ChatGPT
- No fake urgency. The three founding spots are a real capacity limit for one operator
- No claim of affiliation with OpenAI, Shopify or HubSpot
- The client owns the ad account, profile, data and payment method. Jerry never fronts ad spend and never asks for a password
- OpenAI's $500 ad credit can be mentioned as a headline with "confirm terms on OpenAI's page". It is never the reason to buy now
