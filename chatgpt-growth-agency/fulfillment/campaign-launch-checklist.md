# Campaign Launch Checklist

**Use when:** Day 11 to 14 of setup, and for every new campaign after.
**Output:** one clean, named, tracked $25/day test campaign in the **client's** ad account, approved by the client in writing before it is enabled.

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. ESTIMATE / HYPOTHESIS = our starting assumption. [VERIFY IN PRODUCT] = exact screen, option or eligibility not confirmed, look before you rely on it.

**What is verified**

- VERIFIED: ChatGPT Ads and Ads Manager are in beta. OpenAI says no performance benchmarks exist yet and delivery can fluctuate.
- VERIFIED: ads appear below a ChatGPT response, labeled and separate from the answer, to Free and Go plan users.
- VERIFIED: objectives are Views (CPM), Clicks (CPC), and Conversions (for eligible advertisers, never billed per conversion). Bidding: automatic, Target CPC or Target CPA for eligible advertisers, or manual max bids where available. OpenAI recommends starting manual max CPC at $3 to $5.
- VERIFIED: targeting is countries, platforms, custom audiences from customer lists, and ad-group "context hints". Context hints describe relevant conversations, topics or keywords but are **not exact-match keywords and do not guarantee delivery**. Negative phrases only for qualifying advertisers.
- VERIFIED formats: compact single image (1:1, 1200 x 1200), hero image (16:9, still rolling out), image carousel (4 to 6 square images), product-feed ads. Headline up to 50 characters, description up to 100.
- VERIFIED: campaigns can be created in the Shopify app (name, budget in $25 increments, optimization event, targeting, all products / single product / website). More controls are in Ads Manager.

---

## 1. Pre-launch gates

- [ ] Tracking passed: purchase event verified on a test order (`tracking-and-measurement.md`).
- [ ] Feed: every product in the campaign has zero S1 issues (`product-feed-qa.md`).
- [ ] Agent: passed acceptance tests and client signed off, if a Sponsored Agent destination is planned.
- [ ] Client's own card is on the client's own ad account. Billing profile shows the client's legal business name.
- [ ] Category re-check against the ad policy. Nothing disallowed on the landing pages.
- [ ] Client has been told about the new-advertiser credit OpenAI advertises on its ads page, and that they must confirm terms and claim it themselves on OpenAI's page. We do not quote terms or deadlines.

## 2. Naming convention

Pattern, underscores between fields, no spaces:

```
Campaign:  [CLIENT]_[GEO]_[OBJ]_[DEST]_[THEME]_[YYYYMMDD]
Ad group:  [THEME]-[HINTSET]
Ad:        [FORMAT]-[ANGLE]-v[N]
```

| Field | Values |
|---|---|
| CLIENT | Short code, 3 to 6 letters, e.g. `ACME` |
| GEO | `US` |
| OBJ | `CLK` (Clicks/CPC), `CNV` (Conversions), `VW` (Views/CPM) |
| DEST | `WEB` (website), `AGT` (Sponsored Agent), `PF` (product feed) |
| THEME | Product line or use case, one word, e.g. `PACKS` |
| YYYYMMDD | Launch date |
| HINTSET | `A`, `B`... one per distinct set of context hints |
| FORMAT | `IMG` (compact single image), `HERO`, `CAR` (carousel), `PROD` (product card) |
| ANGLE | The idea being tested, one or two words, e.g. `fit`, `warranty`, `gift` |

Examples:

```
Campaign:  ACME_US_CLK_WEB_PACKS_20270112
Ad group:  PACKS-A            (hints about choosing a day-hiking pack)
Ad group:  PACKS-B            (hints about travel and carry-on packs)
Ad:        IMG-fit-v1
Ad:        IMG-warranty-v1

Campaign:  ACME_US_CNV_AGT_PACKS_20270210
Ad group:  PACKS-A
Ad:        IMG-askus-v1
```

- [ ] UTM `utm_campaign` is the campaign name in lowercase. `utm_term` is the ad group. `utm_content` is the ad name.
- [ ] Every name is logged in the test log (`weekly-optimization.md`) on the day it is created.

## 3. Structure for a $25/day test

VERIFIED: the $25/day minimum is **per campaign**. So at a $750/month test budget, run **one campaign**. Two campaigns means $50/day.

ESTIMATE: at OpenAI's suggested $3 to $5 starting max CPC, $25/day buys roughly 5 to 8 clicks a day, about 150 to 250 clicks in 30 days if the budget fully delivers. That is enough to compare ad angles on click-through. It is usually **not** enough to compare ads on purchases. Design the test around that.

| Level | Setup | Why |
|---|---|---|
| Campaign | 1 campaign, $25/day, United States, all platforms | One budget. Do not split by platform at this volume |
| Objective | Start with Clicks (`CLK`) and a manual max CPC in the $3 to $5 range if manual bidding is available [VERIFY IN PRODUCT]. Otherwise automatic | Conversions objective is for eligible advertisers and needs conversion volume we do not have yet |
| Ad groups | 2, each with a distinct theme and hint set | Fewer groups means each gets enough delivery to read |
| Ads | 2 per ad group, each a different angle, same format | 4 ads total. More than that starves each one |
| Format | Compact single image (1:1), or product card if the feed is clean | Simplest, verified, available |
| Audiences | None at launch. Optional: exclude existing customers with a list the **client** uploads | Keep it simple. We do not handle customer lists |
| Products | 1 hero product or one tight product line | Clear read on one offer |

- [ ] If the account is eligible for Conversions and the client wants a Sponsored Agent destination, see section 6. VERIFIED: OpenAI's example for agent chats is a Conversions objective with a conversion event.
- [ ] Do not add a second campaign in the first 30 days unless the client raises the budget in writing.

## 4. Context hints

Hints are descriptions of relevant conversations, not keywords. They do not guarantee delivery.

- [ ] Write hints as the situations a buyer is in, using the buyer questions from the audit and the client's support inbox.
- [ ] One theme per ad group. Do not mix "choosing a pack" with "gift ideas".
- [ ] Include: the problem, the product category, the comparison the buyer is making, the use case. [VERIFY IN PRODUCT: how many hints an ad group accepts and any length limit.]
- [ ] No competitor brand names unless the client approves and the ad policy allows it. [VERIFY IN PRODUCT: current policy on competitor terms.]
- [ ] No sensitive topics. VERIFIED: ads do not appear next to sensitive conversations (personal health, mental health, serious legal or financial hardship, politics and others). Hints aimed at them waste the ad group.
- [ ] Hints, ad copy and landing page all describe the same thing. VERIFIED: the system matches on conversation context, landing page, copy and hints.

Worksheet:

```
Ad group: [THEME]-[A]
Buyer situation: ______________________________
Hints:
1. people comparing [category] options for [use case]
2. questions about how to choose a [product type] for [constraint]
3. [product type] recommendations for [audience]
4. conversations about [problem the product solves]
5. [material / feature] versus [alternative] for [use case]
Landing page: [URL from UTM log]
```

- [ ] Never tell the client we are "targeting keywords" or that a hint means the ad will show for that question.

## 5. Ad copy QA against OpenAI ad policy

Source: OpenAI ad policy v1.8, section 9 of the verification doc. Re-read the live policy page before each launch. It changes.

Format:

- [ ] Headline is 50 characters or fewer. Description is 100 or fewer. Count them.
- [ ] Image is 1:1, 1200 x 1200, product clearly shown, no misleading text overlay.

Claims:

- [ ] No misleading claims about pricing, outcomes or affiliations.
- [ ] Any price or discount in the ad matches the landing page and the feed right now. Promo has an end date in the test log.
- [ ] No health or medical claims. No "guaranteed", "cure", "#1", "best" without proof on the page.
- [ ] No fake urgency or scarcity.
- [ ] No use of OpenAI's or ChatGPT's name or logo to imply endorsement or certification.
- [ ] No competitor disparagement.
- [ ] Apparel imagery is standard retail context, not sexualized.

Landing page (reviewed together with the ad):

- [ ] Page matches the ad: same product, same price, same offer.
- [ ] No disallowed products featured on the page.
- [ ] Page does not link to Instagram or directly to messaging chats (policy v1.8). [VERIFY IN PRODUCT: whether a footer Instagram icon triggers this. Read the current wording, and have the client ask OpenAI Ads support if unclear. Flag it to the client before launch, do not guess.]
- [ ] OpenAI's crawlers can reach the page: not blocked in robots.txt, no password page, no bot wall.
- [ ] Page loads fast on mobile, product in stock, add to cart works.
- [ ] URL comes from the UTM log and resolves without stripping parameters.

Voice:

- [ ] Reads like the brand voice sheet. Plain. Answers a buyer question.
- [ ] Client approved the exact copy and images in writing.

Copy sheet (one per ad):

```
Ad name: IMG-[angle]-v1
Headline (__/50): 
Description (__/100): 
Image file: 
Landing URL (with UTMs): 
Claim check: price [ ] promo [ ] no health claim [ ] no guarantee [ ] no endorsement [ ]
Client approved by / date: 
```

- [ ] After submitting, record the review status and any rejection reason. [VERIFY IN PRODUCT: where review status shows and typical review time.] If rejected, fix the cause. Do not resubmit unchanged.

## 6. Destination choice

Decision rule: **Sponsored Agent if eligible, otherwise website.**

1. [ ] Open the client's Ads Manager. VERIFIED: check for "Business agent" in the sidebar. If it is absent, the account is not currently eligible.
2. [ ] If absent: use a **website** destination (the product or collection page). Tell the client plainly. If they want the agent option, they contact OpenAI Ads support or their OpenAI rep. We cannot get it for them.
3. [ ] If present: check whether the Business Hub agent can be used. VERIFIED: only some eligible advertisers can use the same agent in Business Hub and Ads Manager. Linking needs approved Business Verification plus admin access to both the profile and the ad account. Otherwise the agent is built in Ads Manager's Agent builder.
4. [ ] **Ownership trap.** Linking a profile to an ad account can permanently assign the profile to that ad account's organization. Link only to the client's own ad account. The client clicks. Screenshot the organization name first.
5. [ ] If the agent is rebuilt in Ads Manager, re-run the 30-question acceptance test on that version and get sign-off again.
6. [ ] VERIFIED: publishing alone does not start delivery. Turn on "Enable agent chats" on an eligible campaign.
7. [ ] Explain to the client: no separate charge per chat (normal campaign billing applies), no transcripts, aggregate patterns only, deeper insights after more than 25 conversations.

HYPOTHESIS to test, not a promise: for products people ask questions about before buying, an agent destination may convert better than a product page. With one campaign at $25/day we cannot A/B test destinations at the same time. Pick one for the first 30 days and test the other next.

Default if in doubt: website destination, `CLK` objective. It has the fewest eligibility unknowns and the cleanest tracking.

## 7. Budget note (send to the client before launch)

```
Before we switch on, three things about spend:

1. Your campaign is set to $25/day. OpenAI treats that as a weekly average (Sunday to Saturday). A single day can spend up to 2x, so up to $50, and a week never more than 7x, so at most $175.
2. Plan on roughly $750 for a 30-day month, with the weekly ceiling of $175 as the hard limit. You pay OpenAI directly on your card, after the spend. I never touch the money.
3. Spend reporting in Ads Manager can lag by several hours, so "today" is not final until tomorrow.

Reply "OK to launch at $25/day" and I will enable it once the setup balance has cleared.
```

- [ ] Client's written OK saved.
- [ ] Optional: campaign end date or total budget set as a safety limit. VERIFIED: a campaign-total budget has a separate minimum shown in Ads Manager. [VERIFY IN PRODUCT]
- [ ] Calendar reminder on day 3 and day 7 to check actual spend against expected.

## 8. Launch QA sign-off

Run on the launch call with the client watching. Every box ticked or launch waits.

**Account**
- [ ] Ad account belongs to the client's organization. Client card on file.
- [ ] Jerry's access is through the shared role, logged.

**Campaign**
- [ ] Name follows the convention.
- [ ] Budget is $25/day. Geography is United States.
- [ ] Objective and bid match the plan.
- [ ] Start date correct. End date or none, as agreed.

**Ad groups**
- [ ] 2 ad groups, one theme each, hints entered and saved.

**Ads**
- [ ] 4 ads, character counts within limits, images correct.
- [ ] Each landing URL opened from the ad preview: correct page, UTMs intact, product in stock, price matches.
- [ ] Policy QA in section 5 complete.

**Tracking**
- [ ] Pixel connected, purchase event verified, optimization event selected if applicable.

**Destination**
- [ ] Website, or Sponsored Agent with "Enable agent chats" on and agent signed off.

**Client**
- [ ] Ad copy approved in writing.
- [ ] Budget note acknowledged in writing.
- [ ] Setup balance ($1,250) cleared.

**Sign-off**

```
Launch approved for [campaign name] at $25/day.
Client: ______________  Date: ________
Operator: Jerry         Date: ________
```

## 9. After enabling

- [ ] Hour 1: campaign status is active or in review. No errors.
- [ ] Day 1: ads approved? Any impressions? If zero after 48 hours with approved ads, check bid, hints and budget before changing creative.
- [ ] Day 3: spend check against the 2x daily rule. First real click arrives with `oppref` and UTMs in Shopify or GA4.
- [ ] Day 7: first weekly snapshot (`client-report-template.md`). Start the weekly routine (`weekly-optimization.md`).
- [ ] Send the Day 14 launch note in `onboarding-checklist.md`.
