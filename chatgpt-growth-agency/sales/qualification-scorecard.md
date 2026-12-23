# Qualification Scorecard (100 points)

Score every prospect within 10 minutes of the discovery call, using the note-taking grid from `discovery-call-script.md`. The thresholds below are starting ESTIMATES, not tested rules. Adjust after the first five calls.

## Step 1: Hard disqualifiers

Any one of these is a no, whatever the score. Check these first.

- [ ] **Disallowed ad category.** Alcohol, tobacco, vape or nicotine, cannabis or THC, adult or sexual products, dating, weapons, gambling, political, counterfeit goods (VERIFIED: OpenAI ad policy v1.8)
- [ ] **Restricted category with claims.** Supplements or other products whose site makes health claims. Treat as a no for a founding client
- [ ] **No working site, checkout or tracking**, and no willingness to fix it before launch
- [ ] **Cannot fund the test.** Cannot commit to at least $750 a month in ad spend on top of fees
- [ ] **Wants a guarantee.** Insists on guaranteed revenue, ROAS, rankings or recommendations after you have explained why not
- [ ] **Won't own the accounts.** Wants you to open the ad account or profile in your name, front the ad spend or share a password
- [ ] **No reachable decision-maker.** The person who signs will not join a call or reply
- [ ] **Local-only business, marketplace seller with no own store, or enterprise** with a procurement process longer than the sprint
- [ ] **Not on Shopify and not a trackable online-service business** (secondary niche)

Note for non-US Shopify stores: OpenAI's Shopify ads integration is for US merchants. A non-US store is not an automatic no but it loses the simple install path. Treat as a maybe at best.

## Step 2: Score

| # | Criterion | Max | How to score |
|---|---|---|---|
| 1 | **Order value** | 15 | AOV $150+ → 15 · $100 to $149 → 12 · $75 to $99 → 9 · $50 to $74 → 4 · under $50 → 0 |
| 2 | **Margin and allowable CAC** | 15 | Knows allowable CAC and it is $40+ → 15 · knows it, $20 to $39 → 10 · doesn't know it but margin is 50%+ → 8 · thin margin or no idea → 3 |
| 3 | **Current growth spend** | 15 | $10k+ a month paid → 15 · $3k to $10k → 11 · $1k to $3k → 6 · under $1k or organic only → 2 |
| 4 | **Catalog and Shopify readiness** | 10 | US Shopify, clean product data, reviews, policies in place → 10 · US Shopify, messy data → 6 · other platform or non-US → 2 |
| 5 | **Tracking quality** | 10 | Trusts their numbers, uses GA4 or a measurement tool, named owner for pixel installs → 10 · basic Shopify analytics only → 6 · doesn't trust numbers but will fix → 3 |
| 6 | **Decision-maker and speed** | 10 | Signer was on the call and can decide within 2 weeks → 10 · signer on the call, slower → 7 · one more person to convince → 4 · unclear → 0 |
| 7 | **Product fit for conversation** | 10 | Shoppers research and ask questions (fit, sizing, compatibility, ingredients, comparisons) → 10 · some research → 6 · impulse or commodity buy → 2 |
| 8 | **Realistic success definition** | 5 | Wants to learn whether the channel works at their CAC → 5 · hopeful but accepts no guarantee → 3 · expects a specific return → 0 |
| 9 | **Case study and referral willingness** | 5 | Yes to both → 5 · yes to one or "probably" → 3 · no → 0 |
| 10 | **Working relationship** | 5 | Responsive, shares numbers freely, respectful of time → 5 · mixed → 3 · evasive, late, combative → 0 |
| | **Total** | **100** | |

## Step 3: Decide

| Score | Decision | What to do |
|---|---|---|
| **75 to 100** | **Go** | Send recap today. Send proposal within 24 hours. Book the proposal review call |
| **55 to 74** | **Maybe** | Name the one or two gaps. Ask for what's missing (numbers, decision-maker, tracking fix). Re-score once. If still under 75 after that, move to nurture |
| **0 to 54** | **No** | Send the graceful-exit note with one useful suggestion. Add to nurture with a 90-day check-in |

Override rules:
- Any hard disqualifier → No, regardless of score
- Score 75+ but criterion 2 (margin and CAC) scored 3 → treat as Maybe. A test they cannot afford to lose is a bad first case study
- Score 75+ but criterion 9 scored 0 → still Go, but note that this client will not produce public proof. Don't give all three founding spots to clients like this

## Blank scorecard

```
Prospect:                         Date:            Scored by: Jerry

HARD DISQUALIFIERS (any checked = No)
[ ] Disallowed category     [ ] Restricted category with claims
[ ] No working site/checkout/tracking     [ ] Cannot fund $750/mo test
[ ] Demands a guarantee     [ ] Won't own accounts / wants password sharing
[ ] No decision-maker       [ ] Local-only / marketplace-only / enterprise
[ ] Not Shopify and not trackable online service

SCORES
 1. Order value                    __ / 15
 2. Margin and allowable CAC       __ / 15
 3. Current growth spend           __ / 15
 4. Catalog and Shopify readiness  __ / 10
 5. Tracking quality               __ / 10
 6. Decision-maker and speed       __ / 10
 7. Product fit for conversation   __ / 10
 8. Realistic success definition   __ /  5
 9. Case study and referral        __ /  5
10. Working relationship           __ /  5
                           TOTAL   __ / 100

DECISION:  Go / Maybe / No
Gaps to close (if Maybe):
Next step and date:
```

## Filled example

**This is an invented brand for illustration only. It is not a real prospect, client or result.**

```
Prospect: "Example Trail Co." (fictional outdoor-gear brand)
Date: 2027-01-08            Scored by: Jerry

HARD DISQUALIFIERS: none checked

SCORES
 1. Order value                    12 / 15   AOV $128
 2. Margin and allowable CAC       15 / 15   58% margin, target CAC $45
 3. Current growth spend           11 / 15   About $7k/mo on Meta and Google
 4. Catalog and Shopify readiness   6 / 10   US Shopify, 140 SKUs, variant titles inconsistent
 5. Tracking quality               10 / 10   GA4 plus Triple Whale, founder approves installs
 6. Decision-maker and speed        7 / 10   Founder on call, wants to start in February
 7. Product fit for conversation   10 / 10   Constant questions on sizing and pack compatibility
 8. Realistic success definition    5 /  5   "I want to know if it can hit our CAC"
 9. Case study and referral         3 /  5   Yes to case study, "maybe" on intros
10. Working relationship            5 /  5   Shared numbers without being asked
                           TOTAL   84 / 100

DECISION: Go
Gaps to close: feed cleanup goes in the proposal as a client task in week 1
Next step and date: recap today, proposal by Jan 9, review call Jan 12
```

How to read it: the 84 comes mostly from economics and tracking (criteria 1, 2, 3, 5), which decide whether a small test can produce a readable answer. The messy feed costs 4 points and becomes a line in the proposal.
