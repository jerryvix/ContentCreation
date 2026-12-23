# Prospect source map

All sources accessed 2026-12-23. Nothing here required a login, a paid tool, or getting around a block.

## How the universe was built (three layers)

| Layer | What it did | Output |
|---|---|---|
| 1. Candidate sourcing | 21 research passes by category and by directory produced about 7,750 brand leads (name + root domain). | Leads only. Not trusted until layer 2. |
| 2. Live-site verification | One normal request to each brand's own homepage, then one to its contact page. Recorded only what the brand publishes: platform, currency, listed prices, marketing tags in the page source, programme links, social links, printed business emails. | The evidence in every CSV row. |
| 3. Hand vetting | The top-scoring 36 were researched one at a time with web search and the brand's public pages: ownership, scale, named decision-maker, external spend evidence. | Rows whose notes start "Hand-vetted". |

## Candidate sources (layer 1)

| Source | Type | Used for | Limitations |
|---|---|---|---|
| Analyst knowledge (model background knowledge of DTC brands) | Recall | The majority of leads. Marked `analyst-knowledge` during sourcing. | Not evidence. Some domains were wrong, dead, re-used or acquired; layer 2 rejected those. Skews toward brands with press coverage. |
| 1800dtc.com brand directory and category pages | DTC directory | Leads across all categories | Directory listing proves existence, not size. Not every page was opened. |
| dtcetc.com sub-category and brand pages | DTC directory | Round-two long-tail leads | Includes very small brands. |
| usalovelist.com Made-in-USA guides | Editorial lists | Round-two leads (apparel, home, leather) | Many small makers, often below the money bar. |
| thingtesting.com category pages | Brand directory | Home, jewelry, accessories, eyewear | Partial coverage. |
| ringly.io/discover lists | Roundups | Bedding, mattress, home | Editorial, unverified. |
| Shopify case-study sitemap (shopify.com/sitemap/case-studies) | Vendor customer list | Round-two leads; also a growth-investment hint | A case study shows the brand is a customer, nothing about spend level. Brand-to-domain mapping needed live confirmation. |
| Klaviyo, Attentive, Yotpo, Postscript, Gorgias, Rebuy, Loop Returns, Tapcart, AfterSell, PostPilot, Aspire case-study pages | Vendor customer lists | Leads plus "uses paid marketing tools" hint | Same as above. Okendo, Recharge, Triple Whale and Stamped pages refused the fetch and were skipped. |
| Agency client pages (Structured, Barrel, Pilothouse, Common Thread Collective) | Agency credits | Leads plus agency-credit hint | MuteSix, Hawke, Tinuiti and Fermat refused the fetch and were skipped. |
| Primer, Modern Fellows, Todd Shelton, The Modest Man, Stridewise lists | Editorial roundups | Men's apparel and footwear | Editorial opinion. |
| Trade press found by search (TechCrunch, Modern Retail, Retail Brew, Retail Dive, Glossy, Beauty Independent, SGB, GeekWire, Front Office Sports, Business of Home, Pet Food Industry) | Press | A small number of funding or growth notes | Several notes came from search-result summaries and are marked "verify before citing". |

## Verification sources (layer 2)

| Source | What was read | Limitations |
|---|---|---|
| Brand homepage (public HTML) | Shopify markers, storefront currency, prices printed on the page, tags for ad platforms (Meta, Google Ads, TikTok, Pinterest, Snap, Microsoft, Reddit, AppLovin), attribution tools (Triple Whale, Northbeam, Elevar, Rockerbox), email/SMS (Klaviyo, Attentive, Postscript), affiliate networks, reviews, loyalty, subscriptions, CRO tools; links to affiliate, wholesale, store-locator, careers, press pages; social links; self-stated review or customer counts | A tag shows tooling is installed, not how much is spent. Homepage prices are an estimate of order value, not AOV. Self-stated review counts are the brand's own claim. |
| Brand contact page | Contact route and any role email the brand prints (hello@, support@ and similar) | Personal-looking addresses were dropped. No email was guessed or patterned. |

Sources deliberately not used: `/products.json` and collection pages (they rate-limited this server, so they were left alone), Meta Ad Library and LinkedIn (both need a login or block automated reads), paid databases (BuiltWith, SimilarWeb, Store Leads, Crunchbase Pro), and any scraping of people data.

## Blocks and limits

- Sites that answered 403 or 429 were recorded as unverifiable and rejected. No retries with different identities, no CAPTCHA work, no proxies.
- Request pacing was kept low (a handful of sites in parallel, never two requests to one site at once, a pause before the contact page).
- No revenue, traffic or ad-spend numbers were estimated. Where a scale figure appears it is quoted from a named public source in the row.

## Search strategies for the next pass

1. Meta Ad Library, by hand, for Tier A brands: confirms live ad volume. Add the result to `growth_investment_evidence`.
2. LinkedIn company pages, by hand: head of growth or ecommerce names for Tier A rows still marked unknown.
3. Job boards (the brand's careers page, LinkedIn Jobs): open paid-media, growth or ecommerce roles are the strongest buying trigger.
4. Re-add rejected brands whose homepage simply shows no prices, by reading one product page each.
5. Paid option after the first client: a Shopify store database (Store Leads or similar) filtered by app stack and estimated sales.

## Leads not yet checked

`unchecked-leads-1800dtc.csv` holds directory leads from 1800dtc.com that arrived after the master file was built. They have not been live-checked or scored and are not prospects yet. To add them: run `tools/enrich.py` on that file, then `tools/build_master.py`.
