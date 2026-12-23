# ICP and Niche

Agency working name: First Answer Studio [TODO: confirm agency name]
Last updated: 2026-12-23. Platform facts trace to `research/openai-chatgpt-ads-verification.md`.

Labels used in this file: **VERIFIED** (official source in the verification doc), **ESTIMATE** (my arithmetic on stated assumptions), **HYPOTHESIS** (a belief to test, not a fact), **[TODO]** (Jerry must fill in).

---

## 1. The niche in one sentence

Independent US Shopify brands with a $75+ typical order, real margin, an existing catalog with reviews, and a growth budget already in motion, selling products people ask questions about before they buy.

## 2. Primary ICP checklist

A prospect is a fit when every box is true. Use this on the fit call and when scoring the prospect list.

- [ ] Independent brand (not a marketplace seller only, not an enterprise, not a reseller of other people's brands)
- [ ] US based, store runs on Shopify
- [ ] Typical order value $75 or more. Sweet spot is $150+ (see the math in section 6)
- [ ] Gross margin that leaves room to test at least $750 a month in ad spend
- [ ] Existing catalog with product reviews on the site
- [ ] Already spending on growth: Meta or Google ads, affiliates, email or SMS
- [ ] Considered purchase: buyers compare, research and ask questions first (sizing, materials, compatibility, fit for a use case, "which one is right for me")
- [ ] Working site, checkout and analytics
- [ ] A founder, growth lead or ecommerce lead who can approve about $4,250 of total first-month cost without a committee
- [ ] Category is allowed under OpenAI's ad policy (section 3)

**Secondary ICP, only if the primary stalls:** high-value online-service businesses with trackable leads (booked calls, form fills, trials). The HubSpot integration for ChatGPT Ads is relevant here and nowhere else (VERIFIED). Do not split focus until 50+ primary prospects have been contacted without traction.

### Why "considered purchase" matters

A Business Agent answers questions. A $20 impulse product has no questions to answer and no margin to pay for the click. A $180 standing-desk mat, a $240 espresso grinder or a $130 pair of barefoot shoes has both. Categories that fit well (all inside OpenAI's stated focus on household and consumer goods and lifestyle, VERIFIED): home and kitchen, furniture and decor, outdoor and travel gear, fitness equipment, apparel and footwear with fit questions, baby and kids gear, pet gear, hobby and craft equipment, non-medical personal care tools.

## 3. Disqualifiers

Hard no. Do not pitch, do not put in Tier A.

| Disqualifier | Why |
|---|---|
| Local-only business (restaurant, salon, single store) | Profile only. The help article lists agents under ecommerce and online services with a website (VERIFIED). No agent, no ads story. |
| Marketplace or enterprise | Slow yes, procurement, in-house teams or a big agency already. |
| Typical order under $75 or thin margin | Cannot absorb click costs at a $25/day minimum. See section 6. |
| Alcohol, tobacco, vape, nicotine, THC, cannabis, adult or sexual health, dating, gambling, weapons, political, replicas | Disallowed under OpenAI ad policy v1.8 (VERIFIED). |
| Supplements making health claims, diet pills, detox programs | Restricted or disallowed (VERIFIED). Landing-page claims count, not only ad copy. |
| Financial, healthcare or legal services | Restricted, pre-approval required (VERIFIED). |
| Not on Shopify | The one free OpenAI app (claim, catalog, pixel, campaigns) is the fast path and the ads part is for US Shopify merchants (VERIFIED). Off Shopify means custom feed and pixel work that breaks the 14-day target. |
| Broken site, checkout or tracking | Nothing to measure. We would be fixing basics, not testing a channel. |
| No current growth spend | A brand that has never paid for acquisition will not make ChatGPT its first experiment at $3,500 in fees. |
| Decision needs 3+ approvers or a formal RFP | Too slow for a validation sprint. |
| Wants a revenue or ROAS guarantee | We cannot give one and will not. Walk away politely. |
| Landing pages block OpenAI's crawlers and they will not change it | Ads and landing pages are reviewed together and OpenAI's crawlers must reach the page (VERIFIED). |

Soft flags (qualify harder, do not auto-reject):

- CBD topicals with no THC: "may be permitted" (VERIFIED). Uncertain. Not a first client.
- Supplements with no medical claims, widely sold at major retailers: "may be permitted" (VERIFIED). Only if the site is clean of health claims.
- Lingerie, underwear, swimwear: allowed in a standard retail context (VERIFIED). Creative needs care.
- Health-adjacent products: ads do not appear next to sensitive conversations such as personal health (VERIFIED), so reachable volume may be small.

## 4. Buying triggers

These are signals to look for in research and to ask about on the call. They are HYPOTHESES about what makes a brand ready. None is proof of intent.

| Trigger | Where to see it | What to say |
|---|---|---|
| Rising paid-social cost, founder says so publicly | LinkedIn posts, podcasts, X | "You have said Meta is getting more expensive. This is a small, bounded test of a second channel." |
| ChatGPT already shows up as a referrer | Ask on the call: "Do you see chatgpt.com in Shopify or GA4 referrers?" | "Customers are already arriving from there. Right now you have no say in what they see." |
| A competitor has a Business Agent or runs ChatGPT ads | Our audit (test prompts in the category) | Show the screenshot. Do not exaggerate what it means. |
| They installed OpenAI's Shopify app and stopped | Ask on the call | "Most people stall at verification or the agent. That is the part I do." |
| Agent could auto-publish untested | Ask: "Is Publish automatically on?" Agents go live 3 days after "ready" unless switched off (VERIFIED) | "An agent speaking for your brand should pass a test first." |
| New year planning, Q1 test budgets | Late December to February | "Is there a line for new-channel tests in Q1?" |
| Hiring a growth or performance marketer | Job posts | Capacity gap. Offer the pilot as a contained project. |
| New product line or relaunch | Site, email list, press | New products need accurate feed data and answers. |
| OpenAI's new-advertiser credit | OpenAI's ads page advertises a $500 ad credit when a new advertiser spends $500, "Offer ends December 31" (VERIFIED, headline only) | Mention once. Tell them to confirm terms on OpenAI's page. Never use it as a deadline. |

## 5. Decision-maker titles

Contact in this order. Stop at the first person who can say yes.

1. Founder, Co-founder, CEO, Owner (brands under about 25 people: always start here)
2. Head of Growth, VP Growth, Growth Lead
3. Head of Ecommerce, Director of Ecommerce, Head of DTC
4. CMO, VP Marketing, Director of Marketing
5. Performance Marketing Manager, Paid Media Lead, Acquisition Lead (strong champion, rarely holds budget)
6. COO or Chief of Staff at founder-led brands (often controls vendor spend)

Avoid as first contact: customer support leads, social media managers, generic info@ inboxes, outside agencies working for the brand.

Who must be involved after the yes (VERIFIED process facts):

- A person who owns or is authorized to represent the business, to claim the profile and complete Persona identity verification themselves. I cannot do this step for them.
- A Global Admin of their OpenAI organization, to share the ad account to my organization's Tenant ID with a role.
- Whoever controls the Shopify admin, to install the free OpenAI app.

Ask on the fit call: "Who would do the identity verification and who has Shopify admin?" If the answer is unclear, the 14-day target is at risk.

## 6. Why this niche can pay

### 6a. Worked example (ESTIMATE)

All numbers below are my arithmetic on stated assumptions. They are not benchmarks. OpenAI says no performance benchmarks exist yet (VERIFIED).

**The brand:** $120 average order value, 60% gross margin.

| Line | Math | Result |
|---|---|---|
| Gross profit per order | $120 x 60% | $72 |
| Break-even CPA on the first order | Equal to gross profit | $72 |
| Break-even ROAS | 1 / 0.60 | 1.67x |
| Target CPA if they want to keep a third of the margin | $72 x 2/3 | $48 |

**What the pilot costs in total for the first 30 days after launch:**

| Item | Amount | Paid to |
|---|---|---|
| Setup | $2,500 | First Answer Studio |
| Month 1 management | $1,000 | First Answer Studio |
| Ad spend (recommended minimum test) | $750 | OpenAI, from the client's card |
| **Total** | **$4,250** | |

**What $750 can buy (ESTIMATE on a HYPOTHESIS):** OpenAI recommends starting manual max CPC bids at $3 to $5 (VERIFIED as a bid recommendation, not as a market price). If clicks actually cost that much:

| Assumed CPC | Clicks from $750 | Orders at 2% conversion | Orders at 4% conversion | CPA at 2% | CPA at 4% |
|---|---|---|---|---|---|
| $3 | 250 | 5 | 10 | $150 | $75 |
| $5 | 150 | 3 | 6 | $250 | $125 |

The 2% and 4% conversion rates are placeholders. Use the client's own paid-traffic conversion rate on the call.

**What that means, stated honestly:**

- Orders needed to cover ad spend alone at $72 profit each: $750 / $72 = 10.4, so 11 orders.
- Orders needed to cover the full $4,250 on first-order profit: $4,250 / $72 = 59.03, so 60 orders. That will not happen on $750 of spend. **The pilot is not designed to pay for itself in month one.** Never say or imply it will.
- To hit the $72 break-even CPA, the brand needs about a 4.2% click-to-order rate at a $3 CPC ($3 / $72) or about 6.9% at $5 ($5 / $72). That is a high bar at $120 AOV.
- At $250 AOV and 60% margin, break-even CPA is $150. That needs 2.0% at a $3 CPC and 3.3% at $5. Much more realistic.

**Conclusion for prospecting:** $75 is the floor. Rank $150+ AOV brands higher. Rank brands with repeat purchase or strong LTV higher again, because they can tolerate a CPA above first-order profit. If a $120 AOV customer is worth 1.5 orders over a year, profit per customer is $108 and tolerable CPA rises to $108 (ESTIMATE).

### 6b. So why would they pay $3,500 in fees?

Because what they buy in month one is not profit. It is three things:

1. **Assets that persist.** A claimed and optimized profile, a reviewed feed, a tested agent, working conversion tracking and a campaign structure. These stay with the client whether or not they keep me.
2. **A real answer.** After 30 days they have their own CPC, CTR, conversion rate and CPA on a channel where no one has public numbers for brands their size.
3. **Saved founder time.** Verification, agent testing, pixel QA and campaign setup across Business Hub, Ads Manager, Admin Console and the Shopify app is a multi-week distraction for a small team.

Affordability check (ESTIMATE): a brand doing $1M a year at 60% margin has $600,000 of gross profit. $4,250 is about 0.7% of that. My assumption (HYPOTHESIS, confirm on each call) is that a brand that size already spends well over $4,250 a month on acquisition, so a bounded test is a small line. A brand doing $150,000 a year cannot justify it. Qualify on current monthly ad spend: ask for it on the call. Under about $5,000 a month in existing paid spend, steer to the setup-only fallback in `offer-and-pricing.md`.

### 6c. Why it works for a one-person agency (ESTIMATE)

- Three founding clients: $7,500 in setup fees plus $3,000 a month.
- Expected effort: about 25 to 35 hours per setup, about 6 to 10 hours a month per client after launch. To be measured on client one.
- I never front ad spend, so there is no working-capital risk.
- One niche and one platform (Shopify) means every setup after the first reuses the same checklists.

## 7. Why now (THESIS, not fact)

What is VERIFIED:

- Businesses in ChatGPT launched in beta on November 10, 2026. It is six weeks old.
- ChatGPT Ads and Ads Manager are in beta. Self-serve onboarding followed a February to April 2026 pilot.
- OpenAI cites 1.2 billion weekly users, and says US product-search activity on ChatGPT rose 52% in the 2025 holiday season (OpenAI internal data).
- The US minimum is $25 a day per campaign with no upfront commitment, so a small brand can test.

What is my THESIS:

- Most independent Shopify brands have not claimed a profile, tested an agent or run an ad here yet. Not measured. The prospect audits will tell us brand by brand.
- Early in a new ad channel, attention tends to be cheaper and the operators who learn first build an advantage. That happened on Meta. It may not repeat here.
- Few agencies have a repeatable small-brand system yet. Counter-evidence: the verification doc already lists more than ten vendors with published prices, and one roundup compared 28 agencies. The window is real but it is not empty. The edge is niche focus and a bundled system, not being alone.

How to say it to a prospect: "It is new, it is cheap to test, and nobody has benchmarks for brands your size. I think early movers learn the most. That is a bet, and the pilot is sized so the bet is small."

## 8. Risks and how to qualify around them

| # | Risk | Status | What can go wrong | How to qualify or mitigate |
|---|---|---|---|---|
| 1 | Sponsored Agent eligibility is not guaranteed | VERIFIED: available to "eligible ad accounts" only. Only "some eligible advertisers" can reuse the Business Hub agent in Ads Manager | Client expects ads that open their agent and the account does not have it | Never sell the Sponsored Agent as certain. The offer says "where the account is eligible, otherwise a website destination". Day 1 of setup: check for "Business agent" in the client's Ads Manager sidebar. If absent, ask Ads support and proceed with the website destination. The agent still gets built and published in Business Hub. |
| 2 | No benchmarks | VERIFIED: OpenAI says none exist and delivery can fluctuate. Published ROAS figures are large-advertiser case studies | Client anchors on Newegg or Loop numbers, or on Meta ROAS | Say it first, on the call and in writing. Frame the pilot as buying their own benchmark. Agree the day-30 decision rule before launch (what CPA or what signal means continue, change or stop). |
| 3 | Ads only reach Free and Go plan users | VERIFIED: no ads on Plus, Pro, Business, Enterprise, Edu, or under-18 accounts. Free users can opt into an ads-free mode | The brand's best customers may be paying ChatGPT users who never see an ad | Tell them. Ask who their buyer is. HYPOTHESIS: very high-ticket brands may see a weaker match. The organic side (profile, feed, agent) is not limited to those plans, which is one reason the bundle includes it. |
| 4 | Category review | VERIFIED: no public eligible-category list for agents, OpenAI reviews case by case and "may decline access". Ad policy restricts or disallows categories | Profile, agent or ads get declined after the client has paid | Screen against section 3 before the call. Read their landing pages for claims. Put the "if OpenAI declines" clause in the agreement (see `offer-and-pricing.md`). Split setup 50/50 so half is only due at launch-ready. |
| 5 | Tracking quality | VERIFIED: pixel plus Conversions API exist, totals can differ from Shopify or GA4, attribution window lengths not confirmed | Client distrusts the numbers, or conversions do not record | Report three views side by side: Ads Manager, Shopify (channel or referrer) and GA4 with UTMs. Run a test purchase before launch. Ask on the call whether they have a custom checkout, a headless build or strict consent tooling. Any of those adds risk. |
| 6 | Identity verification stalls | VERIFIED: client must complete Persona themselves, within 30 days if the agent auto-publishes first | 14-day target slips for reasons outside my control | Name the person on the fit call. Put it in the kickoff checklist as a day 1 client task. Timeline wording is "target", never "guarantee". |
| 7 | Ownership trap | VERIFIED: linking a profile to an ad account permanently assigns the profile to that ad account's organization | Profile ends up tied to the wrong organization | The profile is only ever linked to the client's own ad account. Never mine. This is a launch-QA line item. |
| 8 | Spend runs hot | VERIFIED: daily budget is a weekly average, one day can bill up to 2x, a week at most 7x | Client sees a $50 day on a $25 budget and loses trust | Explain it before launch, in writing. $25 a day is at most $175 a week. |
| 9 | Platform changes | VERIFIED: everything is in beta | A feature, policy or price changes mid-pilot | Re-check the official pages before each kickoff. Keep claims hedged ("eligible", "may", "beta"). |
| 10 | Reviews of OpenAI's Shopify app are poor | VERIFIED: 2.9 rating from 296 reviews when accessed | Client has read the reviews or hit the same bugs | Acknowledge it. That friction is part of why setup help has value. Do not promise the app will behave. |

## 9. Fit-call qualifying questions (copy and use)

1. "What is your typical order value and rough gross margin?"
2. "What do you spend on paid acquisition in a normal month, and on what?"
3. "What conversion rate do you see on paid traffic?"
4. "Do you see chatgpt.com in your Shopify or GA4 referrers today?"
5. "Have you installed OpenAI's Shopify app or claimed your business in Business Hub?"
6. "Who would complete the identity verification, and who has Shopify admin?"
7. "Does anything on your product pages make a health or medical claim?"
8. "If this test showed a CPA of X, would you keep spending? What is X?"
9. "Who else needs to say yes to a $2,500 setup and $1,000 a month?"
10. "If we agreed today, could you start this week?"

Scoring: disqualify on any hard no in section 3. Otherwise prioritize by AOV ($150+ first), current paid spend ($5,000+ a month first), and speed of decision (founder on the call first).
