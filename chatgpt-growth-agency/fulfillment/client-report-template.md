# Client Report Templates: Weekly Snapshot and Monthly Report

**Use when:** weekly snapshot every Monday after launch, monthly report in the first week of each month and at day 30.
**Rules for every report**

- Revenue, CPA and ROAS are calculated on **Shopify-confirmed orders**. The Ads Manager figure is shown next to it. If they differ, show both and say why.
- Never write 0 where Business Hub shows blank. Write "below reporting threshold". VERIFIED: thresholds apply and blank does not mean zero.
- No market benchmarks. VERIFIED: OpenAI says none exist yet. Compare only against the client's own break-even and their own other channels.
- With fewer than 5 orders, call it an "early signal". Do not call anything a winner.
- Unpaid ChatGPT referral orders are reported in their own line and never added to ad results.
- No claim that our work caused a change in ChatGPT's organic answers. OpenAI states claiming a profile does not guarantee visibility and ads do not influence answers.
- Bad news goes in the first three lines, not at the bottom.
- "If reported" columns: fill in only if Ads Manager actually shows the metric for this account. [VERIFY IN PRODUCT] Otherwise write "not reported by OpenAI".

Definitions used in both templates:

```
CPA  = ad spend / Shopify-confirmed orders from utm_source=chatgpt, utm_medium=paid
ROAS = Shopify-confirmed revenue from those orders / ad spend
Week = Sunday to Saturday (matches OpenAI's budget averaging)
```

---

## Template 1: Weekly snapshot (email, under 200 words plus the table)

```
Subject: [Client] ChatGPT weekly snapshot: week of [Sun date] to [Sat date]

Hi [First name],

Headline: [one honest sentence. e.g. "Spend delivered in full, clicks came in at $[x] each, no orders yet, which is expected at this volume." or "Two orders at a $[x] CPA, under your $[y] target, small sample."]

| Metric | This week | Last week | Since launch |
|---|---|---|---|
| Spend | $ | $ | $ |
| Impressions | | | |
| Clicks | | | |
| CTR | % | % | % |
| Avg CPC | $ | $ | $ |
| Agent chats (if reported) | | | |
| Conversions: Shopify-confirmed | | | |
| Conversions: Ads Manager | | | |
| Revenue (Shopify-confirmed) | $ | $ | $ |
| CPA | $ | $ | $ |
| ROAS | | | |

Your break-even CPA: $[x]. Target CPA: $[y].

What we changed this week:
1. [change, test ID]

What we learned:
1. [one sentence, with the number behind it]

Next week:
1. [one or two planned actions]

Need from you:
- [approval / asset / nothing]

Caveats: [e.g. "Spend can lag a few hours in OpenAI's reporting, so the week's total may move slightly." / "Ads Manager and Shopify differ by [n] orders. Shopify is what I report on."]

Jerry
```

Snapshot checklist before sending:

- [ ] Dates are a full Sunday to Saturday week.
- [ ] Shopify numbers exclude TEST orders.
- [ ] Every number matches the test log.
- [ ] The headline would still be fair if the client read nothing else.

---

## Template 2: Monthly report (document, 2 to 3 pages)

```
# [Client]: ChatGPT Growth Pilot Report
Period: [start date] to [end date] (pilot day [n] of 30 / month [n])
Prepared by Jerry, First Answer Studio. [date]

First Answer Studio is independent and not affiliated with, endorsed by, or certified by OpenAI or Shopify.

## 1. Summary (read this if nothing else)

- Result: [one sentence with spend, orders, revenue, ROAS against break-even]
- What worked: [one sentence]
- What did not: [one sentence]
- Recommendation: [continue / change X / pause paid]. Reason: [one sentence]

## 2. Paid results: ChatGPT Ads

| Metric | This period | Prior period | Change | Notes |
|---|---|---|---|---|
| Spend | $ | $ | | Paid by you directly to OpenAI |
| Impressions | | | | |
| Clicks | | | | |
| CTR | % | % | | |
| Avg CPC | $ | $ | | |
| Avg CPM | $ | $ | | |
| Agent chats (if reported) | | | | Aggregate count only. No transcripts are available |
| Conversions: Shopify-confirmed orders | | | | Source of truth |
| Conversions: Ads Manager | | | | May include modeled conversions |
| Revenue (Shopify-confirmed) | $ | $ | | [incl. / excl.] tax and shipping |
| CPA | $ | $ | | Break-even: $[x]. Target: $[y] |
| ROAS | | | | Break-even: [x] |

Budget check: daily budget $[25]. Highest single-day spend $[x] (limit 2x = $[50]). Highest week $[x] (limit 7x = $[175]).

### By ad group

| Ad group | Spend | Impr. | Clicks | CTR | CPC | Orders | CPA | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | keep / paused / iterating |

### By ad

| Ad | Angle | Impr. | Clicks | CTR | Status |
|---|---|---|---|---|---|
| | | | | | |

## 3. Measurement reconciliation

| | Ads Manager | Shopify (chatgpt / paid) | Gap |
|---|---|---|---|
| Orders | | | |
| Revenue | $ | $ | |

Explanation of the gap: [consent declines, attribution timing, modeling, duplicates checked on (date)].

## 4. Business profile and organic context (not caused by ads)

| Business Hub insight | 28 days at baseline ([date]) | 28 days now | Notes |
|---|---|---|---|
| Mentions | | | A mention counts only when ChatGPT links to or cites your site or shows a store offer |
| Website clicks | | | |
| Top discovery topics | | | |

Unpaid ChatGPT referral orders in Shopify this period: [n], $[revenue]. Reported separately from ads.

Profile changes this period: [list, with OpenAI review status].
Feed: [x]% of sampled products ad-ready (sample of [n]). Open blockers: [n].

## 5. Business Agent

- Status: [live since (date) / draft / not eligible]
- Acceptance test this month: [x]/30, critical tests [x]/10. Failures and fixes: [list]
- Knowledge updates made: [list]
- Aggregate patterns shown by OpenAI, if any: [list, or "not enough conversations for insights yet"]

## 6. What we tested and learned

| Test ID | Hypothesis | Result | Decision | Learning |
|---|---|---|---|---|
| | | win / loss / inconclusive | | |

Top 3 learnings in plain words:
1. 
2. 
3. 

## 7. Next tests (next 30 days)

| Priority | Test | Why | Metric | Decision rule set in advance |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

Budget recommendation: [hold at $25/day / step to $50/day / pause]. Reason: [one sentence].

## 8. Honest caveats

Keep the ones that apply. Add any specific to this period. Do not delete this section.

- Sample size: [n] orders in the period. Results at this volume can swing on one or two orders.
- ChatGPT Ads is in beta. OpenAI says delivery can fluctuate and that it has no performance benchmarks yet, so we cannot say how these numbers compare to other advertisers.
- OpenAI does not share prompts, conversations or agent chat transcripts. Agent quality is checked with our 30-question test, not by reading chats.
- Ads Manager and Shopify totals differ because of consent, attribution timing, deduplication and modeling. We report on Shopify-confirmed orders.
- We do not know OpenAI's exact attribution window.
- Ads are shown to Free and Go plan users only. These results say nothing about paid-plan ChatGPT users.
- Changes in mentions or organic referrals are observations. OpenAI states that a claimed profile does not guarantee visibility and that ads do not influence ChatGPT's answers, so we do not claim our work caused them.
- People who saw an ad and bought later through another channel are not counted. People who declined cookies may not be counted.
- [Any tracking outage, stockout, site change, promo or seasonal effect during the period, with dates.]

## 9. Needed from you

- [ ] 
- [ ] 

## Appendix

- Test log (link)
- Change log (link)
- Acceptance test sheet (link)
- Screenshots: Ads Manager summary, Business Hub insights, Shopify report (dated)
```

Monthly report checklist before sending:

- [ ] Every number traces to a dated screenshot or export saved in the client folder.
- [ ] CPA and ROAS use Shopify-confirmed orders.
- [ ] Summary states the recommendation, including "pause paid" if that is the honest call.
- [ ] Caveats section present and specific.
- [ ] No benchmark, no guarantee, no organic causation claim, no words like "winner" on fewer than 5 orders.
- [ ] No customer personal data in the report or appendix.
- [ ] Sent 2 days before the review call so the client can read it first.
