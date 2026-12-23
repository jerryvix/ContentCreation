# Onboarding Checklist: Day 0 to Day 14

**Use when:** a client says yes to the Founding ChatGPT Growth Pilot.
**Operator:** Jerry, First Answer Studio [TODO: confirm agency name].
**Goal:** profile, agent, tracking and first campaign ready to launch within 14 days of the deposit clearing.

**Labels used in every fulfillment SOP**

- VERIFIED: stated on an official OpenAI or Shopify page, see `research/openai-chatgpt-ads-verification.md`.
- ESTIMATE / HYPOTHESIS: our working assumption. Not a platform fact.
- [VERIFY IN PRODUCT]: the exact screen, label or option was not confirmed in our research. Look at the live product before telling the client anything specific.
- [TODO: ...]: Jerry must fill this in.

We are independent. Not affiliated with, endorsed by, or certified by OpenAI, Shopify or HubSpot.

---

## Gate 0: nothing starts until these three are true

- [ ] Signed agreement received (PDF saved in the client folder). Not legal advice, have a qualified attorney review the agreement template before first use.
- [ ] Deposit of $1,250 (50% of the $2,500 setup fee) has **cleared**, not just "been sent". Check the bank or payment processor, not the client's screenshot.
- [ ] Client confirmed in writing who the decision maker is and who the day-to-day contact is.

If the deposit has not cleared: reply "Thanks, we start the day the deposit lands. I have the kickoff slot held for [date]." Do no access requests and no build work before then. Prep work on public information (their site, their public catalog) is fine.

**Deposit confirmation message (copy and paste)**

```
Subject: Deposit received, we are live. Kickoff [day, date, time]

Hi [First name],

Deposit received today, thank you. Your 14-day setup clock starts now, so the target launch-ready date is [date + 14 days].

Three things before our kickoff call on [date/time]:
1. Fill in the intake form: [link]
2. Follow the access steps in the next email. It takes about 15 minutes. I will never ask for a password, a 2FA code or card details.
3. Start OpenAI's identity verification if Business Hub asks you for it. Only you can do that step, and it is the most common cause of delay.

Jerry
First Answer Studio
usgrantsandconsulting@gmail.com
```

---

## What the client must provide

Send this list with the deposit confirmation. Track each item in the client folder.

| # | Item | Why | Due |
|---|---|---|---|
| 1 | Access per `access-request-checklist.md` | We work only through official invitations and roles | Day 2 |
| 2 | Owner or authorized person completes business verification and identity verification (Persona) | VERIFIED: OpenAI requires the person's own verification. We cannot do it for them | Start Day 1 |
| 3 | Legal business name, as registered | VERIFIED: the Ads billing profile needs the registered legal business name | Day 2 |
| 4 | Client adds their own payment card in Ads Manager | Client pays OpenAI directly. We never see or hold card details | Day 7 |
| 5 | Top 10 products by revenue and by margin, plus any products to exclude | Campaign and agent focus | Kickoff |
| 6 | Average order value, gross margin range, target or break-even CPA | Decision rules in `weekly-optimization.md` | Kickoff |
| 7 | Shipping, returns, warranty and discount policies (links are fine) | Agent knowledge base, feed QA | Day 3 |
| 8 | Top 20 customer questions from support inbox or chat (anonymized, no customer names or emails) | Agent knowledge and acceptance tests | Day 3 |
| 9 | Brand voice notes, words to avoid, claims legal has banned | Brand voice sheet and guardrails | Day 3 |
| 10 | Human escalation contact: support email, hours, phone if any | Agent escalation rules | Day 3 |
| 11 | Product images cleared for ads (square, 1200 x 1200 preferred) | VERIFIED: compact single image format is 1:1, 1200 x 1200 | Day 7 |
| 12 | Monthly ad test budget confirmed, minimum recommended $750 | VERIFIED: $25/day US minimum per campaign | Kickoff |
| 13 | Named approver for agent content and ad copy, with a 1 business day turnaround | Keeps the 14 days realistic | Kickoff |

---

## Kickoff call agenda (45 minutes)

Send the agenda the day before. Record only with consent.

1. **Goal and definition of done (5 min).** Read back the deliverables. Say out loud: "I guarantee the deliverables, launch readiness, honest reporting and a defined test plan. I do not guarantee sales, ROAS or that ChatGPT will recommend you. OpenAI says claiming a profile does not guarantee more visibility and that ads do not influence its answers."
2. **Business basics (10 min).** Best sellers, margin, AOV, who buys and why, what customers ask before buying, seasonality, stock constraints.
3. **Ownership and access (5 min).** Client owns the ad account, profile, data and card. Walk through the access steps. Confirm who the Global Admin of their OpenAI organization is. Confirm no agency ad account will ever be linked to their profile.
4. **Identity verification (3 min).** Confirm who will do it and by when. Flag it as the critical path.
5. **Agent scope (7 min).** What the agent should and should not answer. Prohibited claims. Escalation contact. Explain the 3-day auto-publish behavior and that we keep it off until sign-off.
6. **Measurement (5 min).** What we can track, what we cannot (no chat transcripts, totals will not match Shopify exactly). Agree on the source of truth: Shopify orders.
7. **Budget and billing (5 min).** $25/day is a weekly average and one day can bill up to 2x. Client's card, client's account. Mention that OpenAI advertises a new-advertiser credit offer on its ads page and that they should confirm the terms on OpenAI's page themselves.
8. **Timeline and approvals (5 min).** Walk the Day 0 to 14 plan. Confirm approver and turnaround. Book the Day 7 check-in and the Day 13 launch sign-off call now.

**After the call (same day):** send a recap email with decisions, owners and dates.

---

## Day 0 to Day 14 plan

| Day | Jerry does | Client does | SOP |
|---|---|---|---|
| 0 | Confirm deposit cleared. Send confirmation, intake form, access email. Create client folder. | Pays deposit, signs agreement | this file, `access-request-checklist.md` |
| 1 | Kickoff call. Send recap. Capture baseline screenshots of how ChatGPT answers 10 buyer questions in the category (date stamped). | Attends kickoff. Starts identity verification. | this file |
| 2 | Accept ad account share and Business Hub invite. Confirm Shopify and analytics access. Log every access grant. | Grants access | `access-request-checklist.md` |
| 3 | Business Hub claim check, profile audit, insights baseline. **Check that "Publish automatically" is off.** | Sends policies, top questions, voice notes | `business-hub-setup.md` |
| 4 | Product feed QA. Send recommendations. | Reviews feed fixes | `product-feed-qa.md` |
| 5 to 6 | Draft agent knowledge base, voice sheet, guardrails, escalation rules. | Answers open questions | `business-agent-build.md` |
| 7 | Day 7 check-in call (20 min). Pixel and conversion event setup or QA. | Adds payment card in Ads Manager. Applies feed fixes. | `tracking-and-measurement.md` |
| 8 to 9 | Load agent content. Run the 30-question acceptance test. Fix and retest. | Reviews agent draft | `agent-acceptance-tests.md` |
| 10 | Test-order QA on tracking. Reconcile against Shopify. | Places or approves the test order | `tracking-and-measurement.md` |
| 11 to 12 | Build campaign structure, ad copy, context hints, destination. | Approves ad copy and images | `campaign-launch-checklist.md` |
| 13 | Launch sign-off call (20 min). Walk the launch QA checklist. Invoice remaining $1,250. | Signs off on agent and campaign in writing | `campaign-launch-checklist.md` |
| 14 | On payment of the balance: publish agent (client clicks or approves), enable campaign. Send launch note. Start the 30-day pilot clock. | Pays balance. Approves go-live. | `campaign-launch-checklist.md` |

**Billing checkpoints**

- [ ] 50% ($1,250) cleared before Day 1 work.
- [ ] Remaining 50% ($1,250) invoiced when profile, agent, tracking and first campaign are ready to launch. Campaign is not enabled until it clears.
- [ ] $1,000/month management begins with the 30-day pilot at launch. [VERIFY against the signed agreement: exact invoice date for month 1.]

---

## If things slip

| Blocker | What to do |
|---|---|
| Identity verification not done by Day 5 | Send one reminder with OpenAI's help article link. Continue everything that does not depend on it. Tell the client in writing the 14-day target moves day for day. |
| Agent not eligible or declined | VERIFIED: OpenAI reviews case by case and may decline. Launch with profile, feed, tracking and a website-destination campaign. Tell the client plainly. |
| No Sponsored Agent option in the ad account | VERIFIED: only eligible ad accounts have it. Use a website destination. Ask the client to contact OpenAI Ads support about eligibility if they want it. |
| Client slow on approvals | After 2 business days, send the "paused clock" note: "Setup is paused on our side until we have [item]. The 14-day target is now [new date]." |
| Access never arrives | Do not accept a password as a shortcut. Offer a 15-minute screen share where the client clicks through the invitation steps. |

## Day 14 launch note (copy and paste)

```
Subject: You are live in ChatGPT: what is running and what happens next

Hi [First name],

Launched today:
- Business profile: [claimed / optimized, changes under OpenAI review if any]
- Business Agent: [published / pending review / not eligible, with reason]
- Tracking: [pixel connected, purchase event verified on test order #____]
- Campaign: [name], $[25]/day, destination: [Sponsored Agent / website]

Reminders:
- The daily budget is a weekly average. A single day can bill up to 2x.
- Early numbers will be noisy. OpenAI says there are no performance benchmarks yet.
- First weekly snapshot arrives [date]. 30-day review is booked for [date].

Jerry
```
