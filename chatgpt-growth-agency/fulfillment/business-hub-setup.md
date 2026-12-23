# Business Hub Setup: Claim, Verify, Optimize, Baseline

**Use when:** access is in place (Day 2 to 3).
**Output:** a claimed and verified profile with accurate details, a saved insights baseline, and a short change log the client approved.

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. [VERIFY IN PRODUCT] = look at the live screen before instructing the client.

**Say this to the client before starting (VERIFIED, OpenAI's own position):** claiming a business does not guarantee increased visibility or give direct control over ChatGPT's independent recommendations. Claiming or disputing a profile does not change its visibility. ChatGPT may use the profile information to answer questions and may also use other sources. We are doing this for accuracy, control of the facts, access to insights, and to enable the agent and ads.

---

## Step 1: Pre-flight (15 minutes)

- [ ] Confirm the business fits. VERIFIED: agents are listed for ecommerce and online-service businesses with a website. Local-only businesses are profile-only.
- [ ] Check the category against OpenAI's ad policy (section 9 of the verification doc). Disallowed: alcohol, tobacco/vape, THC, adult, gambling, weapons, political. Restricted: supplements with health claims. If the client is in a gray area, tell them now that OpenAI may decline.
- [ ] Confirm who will be the profile **owner**: the business owner or an authorized employee using their own ChatGPT account. Not Jerry.
- [ ] Capture "before" evidence: ask ChatGPT 10 real buyer questions in the category (from the audit) and save dated screenshots. Note where the brand is linked, cited or shown as a store offer, and any wrong facts.

## Step 2: Claim (client does this, Jerry guides)

- [ ] Client opens Business Hub signed in to **their own** ChatGPT account. [VERIFY IN PRODUCT: entry point and exact claim button labels.]
- [ ] Client searches for an existing listing for the business or starts a new one where Business Hub offers it.
- [ ] Shopify path (preferred for our niche). VERIFIED: Shopify merchants can connect the store from Business Hub or the Shopify admin to streamline verification, and Shopify is one of the claim verification methods. The client installs OpenAI's free "ChatGPT" app and follows the connect prompts.
- [ ] Record in the client log: date claimed, who claimed, which ChatGPT account email owns it.
- [ ] VERIFIED: OpenAI must approve the claim. "Not every business can create or claim a profile." If declined, save the message, tell the client, and move to the website-destination ads path only.

## Step 3: Verify

VERIFIED methods. Pick the first one that works:

| Method | Who does it | Notes |
|---|---|---|
| Shopify connection | Client, in the app | Fastest for our niche |
| Website domain: DNS TXT, HTML meta tag, HTML file, or Cloudflare | Client or their developer | We send the exact value shown on screen. We do not need registrar or theme access |
| Business email | Client | Must be on the business domain [VERIFY IN PRODUCT] |
| Business phone | Client | |

- [ ] Business verification complete. Date: ____
- [ ] Identity verification (Persona) requested? If yes, **the client completes it personally**. VERIFIED: it may ask for registration details, proof of authority, or the person's own government ID, and OpenAI Support cannot complete it for anyone. We never see the documents.
- [ ] Persona status checked on Day 3 and Day 5. VERIFIED: editing agent instructions requires Persona verification before publishing.
- [ ] Jerry added via Admins, then Add member (see `access-request-checklist.md`).

## Step 4: Switch off auto-publish before anything else

- [ ] Open the agent area of Business Hub. VERIFIED: Business Hub drafts an agent from the website and feed, and if "Publish automatically" is on, an eligible agent is scheduled to go live **three days after it is ready**.
- [ ] Turn "Publish automatically" **off**, or cancel the scheduled launch. [VERIFY IN PRODUCT: where the toggle sits.]
- [ ] Screenshot the off state. Tell the client: "Your agent will not go live until you sign off."

Full handling in `business-agent-build.md`.

## Step 5: Profile optimization checklist

VERIFIED editable fields can include: website, description, category, delivery and return policy, and name. Fill in what the live product actually shows. [VERIFY IN PRODUCT: full field list and character limits.]

| Field | Check | Done |
|---|---|---|
| Business name | Matches the storefront and legal/DBA usage. **VERIFIED: name can change only once per 60 days.** Get written client approval before any name edit | [ ] |
| Website | Canonical URL, https, no tracking parameters, resolves without redirect chains | [ ] |
| Category | Most specific accurate option. Do not stretch into a category that does not fit to chase visibility | [ ] |
| Description | Plain statement of what they sell, for whom, and what makes it different. Factual. No superlatives that cannot be proven, no health or outcome claims, no competitor names | [ ] |
| Delivery policy | Matches the site's shipping page word for word on regions, costs, free-shipping threshold and timeframes | [ ] |
| Return policy | Matches the site's returns page on window, condition, who pays return shipping, exclusions | [ ] |
| Contact / support details | Current support email and hours, if the field exists [VERIFY IN PRODUCT] | [ ] |
| Logo | VERIFIED: the logo cannot be updated right now. If it is wrong, note it in the report and recheck monthly | [ ] |
| Product feed | Connected through Shopify catalog. See `product-feed-qa.md` | [ ] |

**Description template (edit, do not paste blindly)**

```
[Brand] makes [product type] for [specific customer]. [One factual differentiator: material, process, sizing range, warranty length]. Ships from [location] to [regions]. [Returns window] returns. Founded [year] in [city].
```

Consistency pass (the real work):

- [ ] Name, description, shipping and returns say the same thing on: Business Hub profile, site footer, policy pages, product pages, Shopify store policies.
- [ ] Shopify store policies are completed (refund, shipping, privacy, terms). VERIFIED (Shopify): Agentic Storefronts requires completed store policies and Shopify Catalog eligibility.
- [ ] Any conflict found is listed in the change log with the client's chosen "true" version.

- [ ] VERIFIED: OpenAI reviews changes before they publish. Log each submission date and each approval date. Do not tell the client a change is live until you see it live.

## Step 6: Insights baseline capture

VERIFIED: Business Hub shows aggregated insights: mentions, website clicks and discovery topics, over 7 or 28 day ranges. For an online business, a mention counts only when ChatGPT links to or cites the site or shows a store offer. The brand name alone does not count. Thresholds apply, so **blank does not mean zero**. No prompts or conversations are shared.

- [ ] On the day access is granted, screenshot the insights view at 7 days and at 28 days.
- [ ] Fill in the baseline table. Write "below threshold / blank" where nothing shows. Never write 0.

| Metric | 7-day | 28-day | Captured on | Notes |
|---|---|---|---|---|
| Mentions | | | | |
| Website clicks | | | | |
| Discovery topics (list as shown) | | | | |

- [ ] Also capture from Shopify or GA4 for the same 28 days: sessions and orders where the referrer or UTM source is ChatGPT. VERIFIED (Shopify): AI-channel orders show channel or referrer attribution in Shopify admin. [VERIFY IN PRODUCT: exact referrer and UTM strings seen in this client's data.]
- [ ] Save everything in `clients/[client]/baseline/` with the date in the filename.
- [ ] Calendar a repeat capture every Monday. See `weekly-optimization.md`.

Baseline caveat to write in the client's file: the profile was claimed on [date]. Insights history before the claim may be limited or absent, so before/after comparisons start at the baseline date. [VERIFY IN PRODUCT: whether insights are backfilled.]

## Step 7: Hand-off note to client

```
Subject: Business Hub: claimed, verified, and what we changed

Hi [First name],

Status as of [date]:
- Claim: [approved / pending OpenAI review]
- Business verification: [method], done [date]
- Identity verification: [done / waiting on you]
- Auto-publish for the agent: OFF until you sign off

Changes submitted (OpenAI reviews changes before they show):
1. [Field]: [old] > [new]
2. ...

Baseline (28 days to [date]): mentions [n or "below threshold"], website clicks [n or "below threshold"], top discovery topics: [list].

A reminder from OpenAI's own docs: a claimed profile does not guarantee more visibility. What it gives you is accurate facts, insights, and the base for your agent and ads.

Next: product feed review by [date].

Jerry
```

## Done when

- [ ] Claim approved and business verified, or the blocker is documented and the client told.
- [ ] Jerry has Member access through Add member.
- [ ] "Publish automatically" confirmed off, screenshot saved.
- [ ] Profile fields checked, changes submitted, change log approved by the client.
- [ ] Baseline screenshots and table saved.
