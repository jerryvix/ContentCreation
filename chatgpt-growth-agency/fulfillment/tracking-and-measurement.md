# Tracking and Measurement

**Use when:** Day 7 to 10 of setup, and again before every new campaign.
**Output:** a connected OpenAI Pixel for Shopify, verified purchase events, a UTM convention in use, a test-order QA record, and a reconciliation method the client has agreed to.
**Source of truth for revenue:** Shopify orders. Ads Manager numbers are the platform's view.

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. [VERIFY IN PRODUCT] = exact screen, event name or setting not confirmed, look before you rely on it.

**What is verified**

- VERIFIED: you create a data source in Ads Manager and send events with the OpenAI Pixel, the Conversions API, or both. With both, use the same event ID so OpenAI can deduplicate.
- VERIFIED: a click reference called `oppref` is appended to the landing URL. The pixel stores it in a first-party cookie.
- VERIFIED: automatic advanced matching hashes detected customer info (SHA-256) in the browser and is on by default for web pixels outside Japan. Modeled conversions may be included in totals.
- VERIFIED: Shopify path, inside the ChatGPT app for Shopify: Connect Account, choose or create an Ads Manager account, select or create "OpenAI Pixel for Shopify", connect it so commerce events flow to Ads Manager.
- VERIFIED: UTM parameters persist on clicks. Reporting includes impressions, clicks, spend, CTR, average CPC, average CPM, conversions. Impressions and clicks refresh about every 15 minutes. Spend can lag 7 to 8 hours.
- VERIFIED: totals can differ from Shopify or GA4 because of attribution windows, consent, deduplication and modeling. A difference is not necessarily an error.
- COULD NOT VERIFY: attribution window lengths. Do not state a window to the client. [VERIFY IN PRODUCT]

---

## Step 1: Pixel setup or QA on Shopify

The client owns the pixel and the data source. The client clicks the connect steps, or approves on a screen share.

- [ ] OpenAI's free "ChatGPT" app is installed on the client's Shopify store (installed by the client).
- [ ] In the app: Connect Account. The Ads Manager account selected is the **client's own**. Check the organization name on screen. See the ownership trap in `access-request-checklist.md`.
- [ ] "OpenAI Pixel for Shopify" is selected or created, and connected.
- [ ] In Ads Manager, the data source exists and shows recent activity. [VERIFY IN PRODUCT: where data sources and event activity are shown.]
- [ ] Only **one** OpenAI pixel is firing. If the client or a past agency also added a manual pixel through the theme or a tag manager, there is a double-count risk. Check the theme, Shopify customer events, and GTM. Remove duplicates or confirm event IDs deduplicate.
- [ ] Consent: the store's cookie banner and Shopify customer privacy settings are respected by the pixel. Note the client's settings. Tracking will undercount visitors who decline. This is expected.
- [ ] Privacy note for the client: advanced matching is on by default and sends hashed customer info to OpenAI. Their privacy policy should cover advertising pixels. Not legal advice, have a qualified attorney review. SECONDARY SOURCE ONLY: one Shopify app review says the built-in pixel's data-sale setting cannot be changed. Unconfirmed. If the client has strict privacy requirements, check the setting in the product first.
- [ ] Conversions API: on Shopify, check whether the app already sends server-side events. [VERIFY IN PRODUCT] If the client uses Stape/GTM or a measurement partner (VERIFIED options: GA4, Northbeam, Rockerbox, Triple Whale, Stape), do not add a second server-side source without confirming deduplication. For a $25/day test, the Shopify app pixel alone is enough. Do not over-build.

## Step 2: Event checklist

Event names below are generic. [VERIFY IN PRODUCT: the exact event names the OpenAI Pixel for Shopify sends and which can be chosen as a campaign's optimization event.]

| Event (generic) | Fires on | Parameters to check | Seen in Ads Manager | Priority |
|---|---|---|---|---|
| Page view | Every page | URL | [ ] | Required |
| View product | Product page | Product ID, price, currency | [ ] | Required |
| Add to cart | Add-to-cart click | Product ID, quantity, value | [ ] | Required |
| Begin checkout | Checkout start | Value, currency | [ ] | Required |
| Purchase | Order confirmation | Order value, currency, order ID / event ID | [ ] | **Required, launch blocker** |
| Search | On-site search | Query | [ ] | Nice to have |
| Lead / sign-up | Email capture | none | [ ] | Nice to have |

Checks:

- [ ] Purchase value equals the Shopify order total you intend to report on. Decide and write down: with or without tax and shipping. [VERIFY IN PRODUCT: what the Shopify pixel sends.]
- [ ] Currency is USD.
- [ ] Purchase fires once per order. Reload the thank-you page and confirm no second purchase is counted.
- [ ] Product IDs in events match the product feed IDs (needed for product-feed ads).

## Step 3: Click ID `oppref`

- [ ] Understand the flow: ad click, landing URL has `oppref=...` appended, pixel stores it in a first-party cookie, later events are tied to the click.
- [ ] Confirm the site **keeps** the parameter. Test: open `https://[client-site]/products/[handle]?oppref=TEST123&utm_source=chatgpt` and check:
  - [ ] The page loads normally. No 404, no stripped query string after redirects.
  - [ ] Redirect apps, geo-redirect or currency popups, and link shorteners do not drop the parameters.
  - [ ] The final URL in the address bar still shows `oppref` and the UTMs.
- [ ] A fake `oppref` value will not attribute a real conversion. This test only checks that the parameter survives. [VERIFY IN PRODUCT: cookie name, if you want to confirm it in browser dev tools.]
- [ ] Never add `oppref` manually to ad URLs. OpenAI appends it.
- [ ] Sponsored Agent destination: the customer chats before reaching the site. [VERIFY IN PRODUCT: whether and how `oppref` and UTMs carry from an agent chat to the site.] Until confirmed, treat agent-destination conversion tracking as less certain and say so in reports.

## Step 4: UTM convention

Use on every ad URL. Lowercase, hyphens inside values, no spaces.

```
utm_source=chatgpt
utm_medium=paid
utm_campaign=[campaign name, lowercase, from the naming convention]
utm_content=[ad name, lowercase]
utm_term=[ad group theme, lowercase]
```

Example:

```
https://brand.com/products/trail-pack-30?utm_source=chatgpt&utm_medium=paid&utm_campaign=acme_us_clk_web_packs_20270112&utm_content=ad1-fit-question&utm_term=hiking-packs
```

- [ ] `utm_medium=paid` is what separates our ads from unpaid ChatGPT referrals in Shopify and GA4. HYPOTHESIS: unpaid ChatGPT links arrive with their own source tag or a chatgpt.com referrer. [VERIFY IN PRODUCT: look at the client's existing data for the exact strings before building report filters.]
- [ ] If the Shopify app builds campaigns and adds its own UTMs [VERIFY IN PRODUCT], record what it uses and adapt the filters. Do not fight the app.
- [ ] Keep a UTM log: one row per ad with the full URL. Paste from the log, never retype.

## Step 5: Test-order QA

Goal: prove that a purchase on the live store produces one correct purchase event in Ads Manager.

- [ ] Get the client's written OK for a test order. The client places it, or approves Jerry placing it. Use a low-cost product.
- [ ] Do not switch the live store into a test payment mode. That can break real checkouts. Use a real order, then refund and cancel it, or a client-created 100% discount code.
- [ ] Use a clean browser profile with no ad blocker. Accept cookies on the banner.
- [ ] Start from a tagged URL from the UTM log (Step 4).
- [ ] Walk the funnel: product page, add to cart, checkout, purchase.
- [ ] Record the time of each step and the Shopify order number.
- [ ] In Ads Manager, confirm each event arrived, once, with the right value and currency. [VERIFY IN PRODUCT: whether a test-events or diagnostics view exists, and how long events take to appear.]
- [ ] Repeat once with cookies **declined** and note what is and is not recorded. This is the client's undercount explained in one screenshot.
- [ ] Client refunds and cancels the test order and tags it "TEST" in Shopify so it is excluded from reports.
- [ ] Note: a test order that did not start from a real ad click will show as an event but will not be attributed to a campaign. Attribution can only be confirmed after launch, on the first real conversions.

**Test-order record**

| Field | Value |
|---|---|
| Date / time | |
| Shopify order # | |
| Order total (and tax/shipping treatment) | |
| URL used | |
| Page view / view product / add to cart / begin checkout / purchase seen (Y/N each) | |
| Purchase value in Ads Manager | |
| Duplicate purchase on reload? | |
| Consent-declined run result | |
| Refunded and tagged TEST on | |
| Screenshots saved at | |

**Launch gate:** no campaign with a purchase goal goes live until the purchase event passes this test.

## Step 6: Reconciliation with Shopify reporting

Do this weekly (see `weekly-optimization.md`) and show it in every report.

1. **Ads Manager view.** Conversions and conversion value by campaign for the week (Sunday to Saturday, to match OpenAI's budget week).
2. **Shopify view.** Orders and sales for the same dates where UTM source is `chatgpt` and medium is `paid`. [VERIFY IN PRODUCT: which Shopify report exposes UTM parameters on this client's plan.] The Shopify app's Analytics tab also shows campaign results (VERIFIED).
3. **Unpaid ChatGPT view.** Shopify orders with a ChatGPT referrer or AI-channel attribution that are not `utm_medium=paid`. Report separately. Never add these to ad results.
4. **Compare.**

| Week | Ads Manager conversions | Ads Manager value | Shopify orders (chatgpt / paid) | Shopify sales | Gap % | Likely reason |
|---|---|---|---|---|---|---|
| | | | | | | |

5. **Interpret.** Starting heuristics (ESTIMATE, ours, not OpenAI's):
   - Gap within about 20%: normal. Report both numbers.
   - Ads Manager much higher than Shopify: check duplicate pixels, modeled conversions, purchase firing twice, test orders not excluded.
   - Shopify much higher than Ads Manager: check consent rates, pixel missing on some templates, checkout extensions.
   - With fewer than about 20 conversions, percentage gaps mean little. Compare order by order instead.
6. **Report rule.** CPA and ROAS in client reports are calculated on **Shopify-confirmed** orders, with the Ads Manager number shown next to it. If they disagree, say so. Do not pick the flattering one.

## What we cannot measure (tell the client at kickoff and in every report)

- **Chat content.** No prompts, conversations or agent transcripts. Aggregate patterns only. Deeper Sponsored Agent insights appear only after more than 25 conversations (VERIFIED).
- **Organic influence.** Whether the profile, feed or agent changed what ChatGPT says on its own. OpenAI says claiming does not guarantee visibility and ads do not influence answers. Our dated before/after screenshots are observations, not proof of cause.
- **Low-volume insights.** Business Hub insights have thresholds. Blank does not mean zero.
- **People who decline cookies**, use ad blockers, or switch devices before buying.
- **View-through effect.** Someone who saw the ad, did not click, and bought later through another channel.
- **Exact attribution window.** Not confirmed.
- **Modeled versus observed conversions.** Ads Manager totals may include modeled conversions. [VERIFY IN PRODUCT: whether they can be separated.]
- **Plus, Pro, Business, Enterprise and Edu users.** They do not see ads (VERIFIED), so paid results describe Free and Go users only.
- **Incrementality.** At $25/day there is not enough volume for a holdout test. We report what happened, not what would have happened without ads.
- **Benchmarks.** OpenAI says no performance benchmarks exist yet. We cannot tell the client whether a number is "good" against the market. We can only compare against their own break-even and their other channels.

## Done when

- [ ] Pixel connected to the client's own ad account, one pixel only.
- [ ] Purchase event verified on a real test order, value correct, no duplicate.
- [ ] `oppref` and UTMs survive the landing page.
- [ ] UTM log started.
- [ ] Reconciliation table set up and the Shopify filter confirmed.
- [ ] "What we cannot measure" sent to the client in writing.
