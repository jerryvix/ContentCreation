# Weekly Optimization Routine

**Use when:** every week after launch. One client takes about 90 minutes a week.
**Week definition:** Sunday to Saturday, to match how OpenAI averages daily budgets (VERIFIED). Do the review on Monday.
**Output:** updated test log, one or two changes at most, and a weekly snapshot to the client (`client-report-template.md`).

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. ESTIMATE = our starting heuristic. [VERIFY IN PRODUCT] = look before you rely on it.

**Read this first.** Every threshold below is a **starting heuristic** (ESTIMATE). OpenAI says no performance benchmarks exist yet and delivery can fluctuate. At $25/day the numbers are small, so most weeks the right decision is "keep running, change one thing". Replace these thresholds with the client's own data as it builds up. Never present them to a client as platform benchmarks.

---

## Client numbers to fill in once (from kickoff)

```
Average order value (AOV):            $______
Gross margin %:                        ______%
Break-even CPA = AOV x margin:        $______
Target CPA (client's choice):         $______   (default: 70% of break-even)
Break-even ROAS = 1 / margin:          ______
Site conversion rate, paid traffic:    ______%   (from Shopify/GA4, last 90 days)
Expected clicks per purchase = 1 / conversion rate:  ______
```

Example: AOV $120, margin 60%. Break-even CPA $72. Target CPA $50. Break-even ROAS 1.67. Site conversion rate 2%, so about 50 clicks per purchase.

---

## Monday routine (90 minutes)

**1. Pull the numbers (20 min)**

- [ ] Ads Manager, last full week, by campaign, ad group and ad: spend, impressions, clicks, CTR, average CPC, average CPM, conversions. VERIFIED: these are the reported metrics. Spend can lag 7 to 8 hours, so pull Monday, not Sunday.
- [ ] Agent chats or agent insights, if a Sponsored Agent is running and Ads Manager reports them. [VERIFY IN PRODUCT] VERIFIED: aggregate only, deeper insights after more than 25 conversations.
- [ ] Shopify: orders and sales for `utm_source=chatgpt`, `utm_medium=paid`, same dates. Exclude orders tagged TEST.
- [ ] Shopify or GA4: sessions, add-to-cart rate, checkout rate and bounce or engagement for the same traffic.
- [ ] Business Hub insights: mentions, website clicks, discovery topics, 7-day and 28-day. Screenshot. Blank means below threshold, not zero.
- [ ] Unpaid ChatGPT referral orders, reported separately.

**2. Health checks (15 min)**

- [ ] Spend for the week is at or under 7 x daily budget ($175 at $25/day). No single day over 2x.
- [ ] All ads still approved. No new policy rejections.
- [ ] Landing pages load, products in stock, prices and promos in ads still true.
- [ ] Pixel still receiving purchase events. Reconciliation gap noted (`tracking-and-measurement.md`, Step 6).
- [ ] Agent: "Publish automatically" state unchanged. Expiring facts in the knowledge base reviewed. Run 5 acceptance questions (rotate through the 30), and all CRITICAL ones after any change.
- [ ] Feed: any new, repriced or out-of-stock products in the campaign?

**3. Decide (25 min).** Apply the decision rules below. Maximum two changes a week so results stay readable.

**4. Act (15 min).** Make the changes. Name new ads and groups by the convention. Update the UTM log.

**5. Log and report (15 min).** Update the test log. Send the weekly snapshot.

---

## Metrics and what each is for

| Metric | Formula | Use it to judge | Minimum data before judging (ESTIMATE) |
|---|---|---|---|
| Impressions | from Ads Manager | Whether the ad group is getting delivery at all | 7 days |
| CTR | clicks / impressions | Ad angle and hint relevance | 1,000 impressions per ad |
| Avg CPC | spend / clicks | Bid level, competition | 30 clicks |
| Landing engagement | add-to-cart rate, bounce | Whether the page matches the promise | 50 sessions |
| Conversions | Shopify-confirmed orders (Ads Manager shown alongside) | Whether the offer sells | Spend of 2x target CPA |
| CPA | spend / Shopify-confirmed orders | Profit per order | 3 or more orders |
| ROAS | Shopify-confirmed revenue / spend | Overall return | 5 or more orders |
| Agent chats | from Ads Manager, if reported | Whether people engage with the agent | 25 conversations |
| Mentions, website clicks | Business Hub | Organic context only. Not caused by ads | 28 days |

---

## Decision rules (starting heuristics)

Work top to bottom. Stop at the first rule that applies to each item.

### A. Delivery

| Condition | Decision | Action |
|---|---|---|
| Ads approved, fewer than 100 impressions in an ad group after 7 days | **Iterate** | Rewrite context hints to be broader and closer to the landing page wording. If manual bid, raise max CPC by $0.50 to $1.00, staying inside the client's comfort. Do not touch creative yet |
| Still under 100 impressions after 14 days and one hint rewrite | **Kill** the ad group | Move the theme to the backlog. Try a different buyer situation |
| Week's spend is under 50% of budget for 2 weeks running | **Iterate** | Same as above. Tell the client the budget is under-delivering. Do not describe unspent budget as savings |
| Any day over 2x daily budget, or week over 7x | **Escalate** | Screenshot. Client contacts OpenAI Ads support. This should not happen per OpenAI's documented rules |

### B. Ad level (compare ads inside the same ad group only)

| Condition | Decision | Action |
|---|---|---|
| Ad has 1,000 or more impressions and its CTR is less than half of the other ad's CTR in the same group | **Pause** | Replace with a new angle. Log the losing angle |
| Both ads have 1,000 or more impressions and CTRs are within 20% of each other | **Keep both** | No winner. Test a bigger difference next (different question, different product benefit), not a word swap |
| Ad has under 1,000 impressions | **Wait** | No decision |
| Ad rejected | **Fix** | Read the reason, fix the cause in copy, image or landing page, resubmit once. Log it |
| Promo in the ad ends within 3 days | **Pause before it expires** | Swap to the evergreen version |

### C. Ad group level

| Condition | Decision | Action |
|---|---|---|
| 50 or more clicks, add-to-cart rate under half the site's normal rate for paid traffic | **Iterate** landing or destination | Hints or ad are attracting the wrong intent, or the page does not answer the question. Change the landing page to a better-matched one, or tighten hints |
| Spend reaches 2x target CPA with zero Shopify-confirmed orders | **Iterate** once | Check tracking first (test URL, pixel). Then change one thing: landing page, offer shown, or hint set |
| Spend reaches 3x break-even CPA with zero Shopify-confirmed orders, tracking confirmed working | **Pause** the ad group | Move budget to the other group. Log as "no purchase signal" |
| CPA at or under target with 3 or more orders | **Keep**, do not touch | Protect what works. Add a second ad angle in the same group only |
| CPA between target and break-even with 3 or more orders | **Iterate** | One change aimed at conversion rate (landing page) or CPC (bid, hints) |
| CPA above break-even with 5 or more orders | **Pause** | It is losing money with enough data to say so |

### D. Whole test (the 30-day call)

| Condition at day 30 | Decision | What to tell the client |
|---|---|---|
| ROAS at or above break-even on Shopify-confirmed orders, 5 or more orders | **Continue**, consider a budget step to $50/day | "It is paying for itself on a small sample. Next step is to see if it holds at twice the spend" |
| 1 to 4 orders, CPA near break-even | **Continue one more 30-day cycle** with a changed variable (destination, product, or objective) | "There is a signal but not enough to call it. Here is the single change for month 2" |
| Zero orders after spend of 5x break-even CPA or the full month's budget, whichever is lower, with tracking verified and at least two iterations made | **Kill the paid test** | "Paid is not working for this product at this budget right now. I recommend pausing ad spend. Profile, feed and agent stay live and cost nothing in media" |
| Delivery never reached 50% of budget despite hint and bid changes | **Pause paid**, revisit in 60 days | "The platform is not finding enough matching conversations for this category yet" |

Kill rule in plain words: we stop a paid test when the client has spent about five times what one sale is worth to them and has no sales to show for it, and we have already tried at least two real changes. We say it first. The client should never have to ask.

### E. Agent

| Condition | Decision | Action |
|---|---|---|
| Any CRITICAL acceptance test fails on the live agent | **Fix same day** | Correct the knowledge or instructions, retest, tell the client |
| Policy, price, promo or catalog change on the site | **Update within 2 business days** | Update knowledge base, re-run affected test categories |
| Aggregate insights show a recurring topic the knowledge base does not cover | **Iterate** | Add the facts (client-approved), add a test question |
| Sponsored Agent has 25 or more conversations and agent-destination CPA is worse than website CPA from a prior period | **Test the other destination** next cycle | One variable at a time |

### F. Rules about the rules

- [ ] One or two changes a week. Each change gets a row in the test log before it is made.
- [ ] Let a change run a full Sunday to Saturday week before judging it.
- [ ] Never raise budget in the first 30 days without the client's written OK.
- [ ] Never judge on Ads Manager conversions alone. Use Shopify-confirmed orders.
- [ ] With fewer than 5 orders, say "early signal", not "winner".
- [ ] When unsure, do nothing this week and write down why.

---

## Test log template

One row per test. Keep it in a spreadsheet in the client folder. This log becomes the case study.

```
Test ID | Start date | End date | Level (campaign / ad group / ad / agent / landing) | Name (per convention) | Hypothesis ("We believe [change] will improve [metric] because [reason]") | Variable changed | Control | Primary metric | Decision threshold set in advance | Impressions | Clicks | CTR | Spend | Shopify orders | Revenue | CPA | ROAS | Result (win / loss / inconclusive) | Decision (keep / pause / iterate / kill) | What we learned (one sentence) | Next test
```

Example row:

```
T-003 | 2027-01-19 | 2027-02-01 | ad | IMG-warranty-v1 vs IMG-fit-v1 | We believe leading with the lifetime warranty will lift CTR because support says it is the top pre-purchase question | Headline angle | IMG-fit-v1 | CTR | Pause the loser if under half the other's CTR at 1,000+ impressions each | [n] | [n] | [x]% | $[n] | [n] | $[n] | $[n] | [x] | [result] | [decision] | [learning] | T-004
```

(The example shows the format only. The bracketed fields are blanks, not results.)

## Change log (separate tab)

```
Date | What changed | Where (Ads Manager / Business Hub / agent / Shopify) | Why (test ID) | Who approved | Reverted? 
```

## Monthly additions (first Monday of the month)

- [ ] Full 30-question agent acceptance test.
- [ ] Feed QA re-check on top 20 and all advertised products.
- [ ] Re-read OpenAI's ad policy page and the daily-budget help article for changes. Note the policy version.
- [ ] Re-run the 10 baseline buyer questions in ChatGPT and save dated screenshots (observation only, no causal claim).
- [ ] Monthly report (`client-report-template.md`).
- [ ] Review access log. Remove anything no longer needed.
