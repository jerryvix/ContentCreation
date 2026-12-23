# Cold Email Sequence

Drafts only. Jerry sends each email by hand from his own inbox. No automation tool, no mail merge without reading every line. Agency working name: First Answer Studio [TODO: confirm agency name].

## How the sequence works

| Touch | Day | Purpose | Body length |
|---|---|---|---|
| 1 | Day 0 | Personal first line, audit hook, one ask | Under 110 words |
| 2 | Day 3 to 4 | One concrete finding from the audit | Under 100 words |
| 3 | Day 8 to 10 | Breakup, leaves the door open | Under 70 words |

- One CTA in every email: a 20-minute fit call
- The hook is a free short audit with a mock Business Agent concept that Jerry prepared from the brand's public site
- Three touches then stop. No fourth email unless they reply
- Stop the sequence the moment someone replies, opts out or bounces

## What Jerry can and cannot say

Can say:

- "I prepared a short audit from your public site"
- "I drafted a mock Business Agent concept on paper"
- "I'm an AI business consultant. I help businesses use AI to run leaner and make more money"
- "OpenAI's business tools launched in November so the channel is new for everyone"

Cannot say:

- Client names, client counts, numbers or testimonials
- Any result from ChatGPT Ads or Business Agents
- That he built, claimed, accessed or tested their live OpenAI profile or agent
- That ChatGPT will recommend them, rank them or send sales
- That he is a partner of or certified by OpenAI, Shopify or HubSpot
- Anything about what ChatGPT "says about them" unless he ran that exact prompt himself and saved a dated screenshot. Even then present it as one answer on one day, as answers vary

## Fill-ins

- [TODO: landing page URL] [TODO: business mailing address]
- Sender email is usgrantsandconsulting@gmail.com
- Calls get booked by reply. No booking link goes in a cold email
- [First name], [Brand], [Product] and the first-line brackets are per-prospect and come from `prospects/` and `audits/`

---

## Subject lines

Lowercase and plain. Pick one per prospect. Never use "Re:" or "Fwd:" on a first email.

Touch 1:

- a ChatGPT agent concept for [Brand]
- [Brand] on ChatGPT: short audit
- question about [Brand] and ChatGPT
- mock Business Agent for [Brand]
- [First name], a 20-minute idea for [Brand]

Touch 2 (send as a reply in the same thread so the subject stays):

- (same thread)
- one finding from the [Brand] audit

Touch 3:

- (same thread)
- closing the loop on [Brand]

---

## Personalized first-line bank

Each line uses a public fact Jerry has seen himself and can point to. If no line fits honestly, skip the first line and start with the intro. Never fake familiarity or claim to be a customer unless he is one.

Product and catalog:

- "I was reading the [Product] page and the [specific detail: sizing guide / materials section / comparison chart] answers a lot of questions before a shopper asks them."
- "[Brand] carries [number] [category] products and the difference between [Product A] and [Product B] is the kind of question people now ask ChatGPT."
- "Your [Product] has [number] reviews on your site and several mention [specific theme from public reviews]."

Buying questions:

- "Your FAQ covers [specific question]. Shoppers ask that same question in ChatGPT before they ever reach a product page."
- "At around $[price] for [Product], I'd guess most buyers research before they order."

Growth activity (public only):

- "I saw [Brand] is running ads in the Meta Ad Library right now, including one about [ad theme]."
- "I noticed [Brand] launched [new product or collection] on [date or month]."
- "I saw [Brand] featured in [publication] for [reason]."
- "I heard [First name] on [podcast name] talking about [topic]."

Founder-led:

- "I read the founder story on your About page and [specific detail] stood out."
- "Your post on [platform] about [topic] is what led me to the site."

Shopify and tech (public only):

- "Your store runs on Shopify so the ChatGPT setup path is shorter for you than for most brands."

Lines to never use:

- "I love what you're doing at [Brand]"
- "I'm a big fan" (unless true and specific)
- "I was browsing your site and was impressed"
- Anything about their revenue, ad spend or results that is not published by them

---

## Touch 1: Day 0

```
Subject: a ChatGPT agent concept for [Brand]

Hi [First name],

It's a pleasure to e-meet you. [Personalized first line from the bank.]

I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money.

I prepared a short audit of [Brand] from your public site with a mock ChatGPT Business Agent concept: the questions shoppers ask about [Product] and how an agent could answer them. It's on paper only. I haven't accessed any account of yours.

Worth 20 minutes to walk through it? Reply here and I'll send over a few times.

Thanks,
Jerry

[Compliance footer]
```

Body length without the footer: about 85 words plus the first line. Keep the first line under 20 words so the total stays under 110.

### Touch 1, shorter variant (for founders who clearly prefer brevity)

```
Subject: [Brand] on ChatGPT: short audit

Hi [First name],

It's a pleasure to e-meet you. [Personalized first line from the bank.]

I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money.

I prepared a short audit of [Brand] from your public site with a mock ChatGPT Business Agent concept. I haven't accessed any account of yours.

Worth 20 minutes? Reply here and I'll send over a few times.

Thanks,
Jerry

[Compliance footer]
```

---

## Touch 2: Day 3 to 4 (reply in the same thread)

Lead with one real finding from that brand's audit file in `audits/`. Pick the finding that is easiest to verify by looking at their own site.

```
Hi [First name],

One thing from the [Brand] audit: [specific finding, for example "your return policy lives in a PDF so an agent would have nothing to quote when a shopper asks about returns on [Product]"].

It's a small fix and it matters more now that OpenAI lets brands publish their own Business Agent. I mapped [number] shopper questions like this for [Brand].

Worth 20 minutes to go through it? Reply here and I'll send over a few times.

Thanks,
Jerry

[Compliance footer]
```

Finding patterns to pull from each audit:

- A common buying question the site doesn't answer in plain text
- Policy details (shipping, returns, warranty) that are hard to find or locked in images or PDFs
- Product titles or descriptions missing size, material or compatibility details a feed would need
- Variants with unclear names
- Pricing or availability shown only after selecting options

State only what Jerry saw on the public site with the date he looked.

---

## Touch 3: Day 8 to 10 (breakup)

```
Hi [First name],

Last note from me on this. I know the timing over the holidays is rough.

The [Brand] audit and mock agent concept are yours if you want them, with or without working together. If ChatGPT is on your list for Q1, reply here and I'll send over a few times for a 20-minute call.

If not, no reply needed and I won't email again.

Cheers,
Jerry

[Compliance footer]
```

After touch 3 with no reply: set `close_status` to `no_response` in the CRM and do not contact that person again for at least 90 days.

---

## Compliance footer (paste under every cold email)

```
Jerry Vixamar
AI Business Consultant
usgrantsandconsulting@gmail.com | [TODO: business mailing address]
[TODO: landing page URL]

I'm writing because [Brand] looks like a fit for a service I offer. I'm independent and not affiliated with or endorsed by OpenAI, Shopify or HubSpot.
Don't want emails from me? Reply "no thanks" and I won't contact you again.
```

Notes on the footer:

- [TODO: business mailing address] must be a valid physical postal address. A registered PO box or a private mailbox from a commercial mail receiving agency can qualify. Verify before using one
- The footer names the sender in full so the sender identity is complete
- Keep the footer in all three touches

---

## Reply handling

| Reply | What to do | Template |
|---|---|---|
| "Send the audit" | Send it the same day and offer call times by reply | A |
| "Not now" | Thank them, ask permission to check in next quarter, log the date | B |
| "What does it cost?" | Answer directly with the real price | C |
| "Are you with OpenAI?" | Say no plainly | D |
| "No thanks" or any opt-out | Confirm once, mark `do_not_contact`, never email again | E |

A. Sending the audit:

```
Hi [First name],

Here it is: [link or attachment]. Everything in it comes from your public site as of [date]. I haven't accessed any account of yours.

The mock agent section is the part worth talking through. Worth 20 minutes? Reply here and I'll send over a few times.

Thanks,
Jerry
```

B. Not now:

```
Hi [First name],

Understood and thanks for the reply. Is it okay if I check in once in [month]? If you'd rather I didn't, say so and I won't.

Cheers,
Jerry
```

C. Price:

```
Hi [First name],

The founding pilot is $2,500 one-time setup plus $1,000 a month, month to month after a 30-day pilot. You pay OpenAI directly for ad spend and I'd suggest at least $750 a month to get a fair test.

I guarantee the deliverables and transparent reporting. I don't guarantee sales or ROAS and nobody honestly can on a channel this new.

Worth 20 minutes to see if it fits? Reply here and I'll send over a few times.

Thanks,
Jerry
```

D. Affiliation:

```
Hi [First name],

No. I'm independent and not affiliated with or endorsed by OpenAI, Shopify or HubSpot. I work through the official invitations OpenAI provides so you keep ownership of your profile, ad account and data.

Thanks,
Jerry
```

E. Opt-out:

```
Understood. I've removed you and won't contact you again.
```

---

## CAN-SPAM-minded checklist

Not legal advice. Have a qualified attorney review if volume grows or if emailing anyone outside the US, where other laws apply.

Before each send:

- [ ] "From" name and address are Jerry's real name and a real inbox he reads
- [ ] Subject line matches what the email is about. No "Re:" or "Fwd:" tricks
- [ ] The email makes clear it is a commercial pitch from a business
- [ ] Valid physical postal address is in the footer
- [ ] Plain opt-out line is in the footer and replying works
- [ ] Recipient is a business contact at a US company with a clear reason to be relevant
- [ ] Address came from a public business source (company site, public profile). No purchased lists, no scraped private data, no guessed personal addresses
- [ ] Every claim about their business is something Jerry saw on a public page

Ongoing:

- [ ] Honor every opt-out right away. The legal outer limit is 10 business days but same day is the standard to hold
- [ ] Keep a `do_not_contact` list in the CRM and check it before every send
- [ ] Never sell or share an opted-out address
- [ ] Stop after three touches
- [ ] If anyone ever helps send emails for the studio, Jerry is still responsible for compliance

Deliverability basics (so honest emails reach the inbox):

- [ ] Send from a custom domain mailbox with SPF, DKIM and DMARC set up
- [ ] Keep volume low: 10 to 15 new emails a day, sent one at a time
- [ ] Plain text, no images, no tracking pixels, one link at most
- [ ] If more than 1 in 20 emails bounce, pause and re-check the contact sources
