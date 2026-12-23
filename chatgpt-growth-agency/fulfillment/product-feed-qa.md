# Product Feed and Catalog QA

**Use when:** Day 4 of setup, and monthly after launch.
**Scope:** review and recommendations. The client (or their developer) makes the changes in Shopify unless they ask us to and grant edit permission in writing.
**Output:** a scored QA sheet and a recommendations document the client can act on in under an hour.

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. [VERIFY IN PRODUCT] = check the live product or OpenAI's spec before stating it as fact.

**What is verified about feeds**

- VERIFIED: Shopify merchants use their existing Shopify catalog with the Business Profile. No separate feed is needed. Non-Shopify businesses upload a CSV or hosted feed URL following OpenAI's product feed spec: https://developers.openai.com/commerce/specs/file-upload/products
- VERIFIED: for ads, the Shopify app syncs inventory and catalog into an Ads Manager product feed. Changes to **title, price or availability** trigger updates. Some other edits can be skipped. So after changing descriptions or images, confirm the change actually arrived.
- VERIFIED: Shopify's **Vendor field is not copied into Brand**. Check how Brand appears in the feed.
- VERIFIED: "Connecting a feed doesn't publish an agent or guarantee that ChatGPT recommends your products." Say this to the client. Feed work is about accuracy and eligibility, not a ranking promise.
- [VERIFY IN PRODUCT]: required versus optional fields, character limits, and identifier rules. Read the spec page above before the first client and note the real requirements here. Do not quote limits from memory or from other ad platforms.

---

## Step 1: Pull the sample

- [ ] Export or view the catalog in Shopify (view access is enough).
- [ ] QA **all** of the top 20 products by revenue, plus every product planned for ads.
- [ ] Spot check 20 more at random, including at least 3 with variants and 3 that are out of stock or on sale.
- [ ] For each sampled product, open three views side by side: Shopify admin, the live product page, and the feed/product view in Business Hub or Ads Manager [VERIFY IN PRODUCT: where synced products can be inspected].

## Step 2: Checklist

Mark each row Pass / Fail / N/A per product in the QA sheet. Severity codes are defined in Step 3.

### Titles

- [ ] States what the product is in plain words (brand + product type + key attribute). A stranger could tell what it is from the title alone. (S2)
- [ ] No promo text ("SALE", "FREE SHIPPING", "Best Seller"), no ALL CAPS, no emoji. (S2)
- [ ] No internal codes or SKU strings as the title. (S2)
- [ ] Variant-level titles distinguish size, color or pack count where the feed exposes variants. (S3)
- [ ] No claims in titles (health, "guaranteed", "#1"). (S1)

### Descriptions

- [ ] Present and not a duplicate of the title. (S2)
- [ ] Answers the questions buyers ask: what it is, who it is for, materials, dimensions or sizing, what is included, care, compatibility. (S2)
- [ ] No unsupported medical, outcome or comparative claims. No competitor names. (S1)
- [ ] No leftover HTML junk, template placeholders, or supplier boilerplate. (S3)
- [ ] Matches what the agent will say. Conflicts with the knowledge base are logged. (S2)

### Variants

- [ ] Every sellable variant exists with its own price, availability and identifier. (S2)
- [ ] Option names are consistent across the catalog ("Size" not a mix of "Size", "Sizes", "size"). (S3)
- [ ] Option values are consistent ("Small/Medium/Large" or "S/M/L", not both). (S3)
- [ ] Variant images match the variant (the blue one shows blue). (S2)
- [ ] No orphan or test variants ("Default Title" on multi-variant products, "TEST"). (S2)

### Pricing

- [ ] Feed price equals live product page price equals checkout price, including currency. (S1)
- [ ] Sale price and compare-at price are both correct. Compare-at is a real former price. (S1)
- [ ] No $0.00 or placeholder prices on live products. (S1)
- [ ] Subscription, bundle or tiered pricing is described accurately, not shown as the single price. (S2)
- [ ] Discounts that need a code are not shown as the product price. (S1)

### Availability

- [ ] In-stock status in the feed matches the live site for every sampled product. (S1)
- [ ] Out-of-stock, discontinued and draft products are not offered as available. (S1)
- [ ] Preorder and backorder items are labeled as such with a ship date on the page. (S2)
- [ ] Inventory tracking is on for products that can sell out. (S2)

### Images

- [ ] Primary image shows the product clearly, on its own, no text overlays, watermarks or promo badges. (S2)
- [ ] At least 1200 x 1200 available for products going into ads. VERIFIED: compact single image ads are 1:1, 1200 x 1200. (S2 for ad products, S3 otherwise)
- [ ] No broken image links. (S1)
- [ ] Images are not sexualized. VERIFIED: apparel including swimwear and underwear is allowed in a standard retail context only. (S1)
- [ ] Alt text present and descriptive. (S3)

### Identifiers (where applicable)

- [ ] SKU present and unique per variant. (S2)
- [ ] GTIN/UPC/EAN (Shopify "Barcode") filled in where the product actually has one. Never invent or reuse a GTIN. (S2 if the product has one and it is missing, N/A for custom or handmade goods) [VERIFY IN PRODUCT: whether OpenAI's spec requires GTIN or MPN for any category.]
- [ ] Brand populated correctly in the feed. VERIFIED: Vendor is not copied into Brand. (S2)
- [ ] Product type / category filled in and specific. (S3)

### Policies and consistency

- [ ] Shipping cost, regions and delivery times are the same in: Shopify store policies, the shipping page, product pages, the Business Hub profile, and the agent knowledge base. (S1 if they conflict on cost or timeframe)
- [ ] Returns window, condition and who pays are the same in all five places. (S1 if they conflict)
- [ ] Final-sale or non-returnable items are flagged on the product page. (S2)
- [ ] Shopify store policies are complete (refund, shipping, privacy, terms). VERIFIED (Shopify): required for Agentic Storefronts eligibility. (S1)
- [ ] Warranty terms on product pages match the warranty page. (S2)

### Ad policy screen (products going into ads)

- [ ] Product is not in a disallowed category: alcohol over 0.5% ABV, tobacco, vape, nicotine, cannabis/THC, adult or sexual health, weapons, gambling, counterfeit. (S1, exclude from ads)
- [ ] Supplements or health-adjacent products make no medical or health claims on the product page. VERIFIED: ads, images and landing pages are reviewed together. (S1)
- [ ] Landing page does not link to Instagram or directly to messaging chats. VERIFIED: stated in ad policy v1.8. [VERIFY IN PRODUCT: whether a footer social icon counts. Read the current policy wording and ask OpenAI Ads support if unclear. Flag to the client, do not guess.] (S2 until clarified)
- [ ] OpenAI's crawlers are not blocked from product pages (robots.txt, bot protection, password pages). (S1)

## Step 3: Severity rubric

| Code | Name | Definition | Examples | Action | Launch impact |
|---|---|---|---|---|---|
| S1 | Blocker | Wrong fact a buyer would rely on, a policy violation, or something that can get an ad or agent rejected | Price mismatch, out-of-stock shown as available, health claim, conflicting return window, blocked crawler | Fix before launch. Affected products are excluded from ads and from agent recommendations until fixed | Blocks launch for affected products |
| S2 | Major | Hurts clarity or trust, but not a wrong fact or violation | Vague title, missing description, wrong variant image, missing brand, missing barcode where one exists | Fix within 7 days of launch | Launch allowed. Listed in the launch note |
| S3 | Minor | Polish | Inconsistent option naming, missing alt text, HTML leftovers | Batch into the monthly update | None |

**Scoring.** For each sampled product: count S1, S2, S3 fails.

- Product is **ad-ready** only with zero S1 and no more than two S2.
- Catalog health score = % of sampled products that are ad-ready. Report the number with the sample size. It is a sample, not a census.
- ESTIMATE, starting heuristic: under 70% ad-ready means feed cleanup comes before any catalog-wide product ads. Launch with a short hand-picked product list instead.

## Step 4: QA sheet columns

Create as a spreadsheet, one row per product or variant.

```
Product | URL | Top-20? | In ads? | Title | Description | Variants | Price match | Availability match | Image | Identifiers | Brand | Policy consistency | Ad policy | S1 count | S2 count | S3 count | Ad-ready (Y/N) | Fix owner | Fixed on | Re-checked on
```

## Step 5: Recommendations template for the client

```
# Product Feed Review: [Client]
Prepared by Jerry, First Answer Studio. Reviewed [date]. Sample: [n] products ([top 20 by revenue] + [n] random).

## Summary
- Ad-ready products in sample: [n] of [n] ([x]%)
- Blockers (fix before launch): [n]
- Major (fix within 7 days of launch): [n]
- Minor (monthly batch): [n]

What this does and does not do: fixing these makes your product facts accurate and consistent wherever ChatGPT, your agent or your ads show them. OpenAI states that connecting a feed does not guarantee ChatGPT recommends your products.

## Blockers (S1)
| # | Product | Issue | Where seen | Fix | Est. time | Owner |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## Major (S2)
| # | Product(s) | Issue | Fix | Owner |
|---|---|---|---|---|

## Minor (S3)
- [grouped list]

## Patterns (fix once, applies to many)
1. [e.g. Brand is empty across the catalog because Vendor is not carried into Brand. Fix: ...]
2. [e.g. Returns window says 30 days on the policy page and 14 days on 6 product pages.]

## Rewrite examples
Before: "[current title]"
After:  "[proposed title]"
(3 to 5 examples so your team can follow the pattern)

## Products we recommend for the first campaign
[list, all zero S1]

## Products to hold out of ads for now, and why
[list]

## Next check
I will re-check fixed items on [date] and confirm the changes reached the feed. Title, price and availability changes sync automatically. Other edits may not, so I verify each one.
```

## Step 6: Re-check

- [ ] After the client reports fixes, re-open each S1 and S2 item in all three views.
- [ ] Confirm the change is visible in the synced feed, not only in Shopify.
- [ ] Update "Fixed on" and "Re-checked on". Recalculate the ad-ready percentage.
- [ ] Monthly: repeat on the top 20 and all products in ads. Check for new products, price changes and stockouts.
