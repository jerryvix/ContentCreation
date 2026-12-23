# LinkedIn Sequence

Drafts only. Jerry sends each one by hand from his own profile. No automation tools, no browser extensions that send for him. Agency working name: First Answer Studio [TODO: confirm agency name].

## Before sending anything

- [ ] Headline says what he does, for example: "AI Business Consultant | I help businesses use AI to run leaner and make more money"
- [ ] About section says he helps businesses use AI to run leaner and make more money and that he is independent of OpenAI, Shopify and HubSpot
- [ ] Featured section links to [TODO: landing page URL]
- [ ] Profile photo and real name

## Sequence

| Step | When | Purpose |
|---|---|---|
| 1. Connection note | Day 0 | Honest reason to connect. No pitch link |
| 2. First message | Within 24 hours of acceptance | Audit hook and one ask |
| 3. Follow-up | 4 to 5 days later | One finding from the audit |
| 4. Audit offer | 5 to 7 days after that | Last message, offers the audit outright |

- One CTA throughout: a 20-minute fit call
- If they don't accept the connection, do not chase by InMail. Use email or leave them
- Stop when they reply, decline or go quiet after step 4
- Daily cap: 10 to 15 connection requests. LinkedIn limits personalized notes on free accounts so check the current allowance and spend notes on Tier A prospects first

## Honesty rules

- Say he prepared the audit and mock agent concept from their public site
- Never say or imply he built, claimed or accessed their live OpenAI profile or agent
- No client names, logos, numbers or testimonials. No claimed results from ChatGPT Ads or Business Agents
- No fake mutual-interest lines

---

## 1. Connection note (under 300 characters)

Counts below include spaces with typical fill-ins. Re-check the count after filling brackets.

Option A (about 215 characters):

```
Hi [First name], I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money. I prepared a short ChatGPT audit of [Brand] from your public site and would like to connect.
```

Option B, with a public detail (about 240 characters):

```
Hi [First name], I saw [Brand]'s [launch / feature / post about X]. I'm an AI business consultant and I help businesses use AI to make more money. I put together a short ChatGPT audit of [Brand] from your public site. Open to connecting?
```

Option C, for referral partners (about 240 characters):

```
Hi [First name], I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money. Your work with [niche or client type] overlaps with the ChatGPT setup I do for Shopify brands and I'd like to connect.
```

---

## 2. First message (after they accept)

```
Thanks for connecting, [First name].

Quick context: I'm an AI business consultant. I help businesses use AI to run leaner and make more money. One service I offer is setting up Shopify brands on ChatGPT's business profiles, Business Agents and ads.

I prepared a short audit of [Brand] from your public site with a mock Business Agent concept: the questions shoppers would likely ask about [Product] and how an agent could answer them. It's on paper only. I haven't accessed any account of yours.

Worth 20 minutes so I can walk you through it? Reply here and I'll send over a few times.
```

---

## 3. Follow-up (4 to 5 days later)

Use one real finding from that brand's file in `audits/`.

```
Hi [First name], one thing from the [Brand] audit: [specific finding from their public site, for example "your shipping times are only shown at checkout so an agent would have no answer when a shopper asks"].

I mapped [number] shopper questions like that. Worth 20 minutes to go through them? Reply here and I'll send over a few times.
```

---

## 4. Audit offer (last message)

```
Hi [First name], last note from me. The [Brand] audit and mock agent concept are yours either way.

If ChatGPT is on your list for Q1, reply here and I'll send over a few times for a 20-minute walkthrough. If not, no reply needed and I won't message again.
```

---

## Reply handling

"Send it over":

```
Here it is: [link]. Everything comes from your public site as of [date]. The mock agent section is the part worth talking through. Worth 20 minutes? Reply here and I'll send over a few times.
```

"What's the cost?":

```
The founding pilot is $2,500 setup plus $1,000 a month, month to month after a 30-day pilot. You pay OpenAI directly for ad spend. I guarantee deliverables and reporting and I don't guarantee sales or ROAS. Worth 20 minutes to see if it fits? Reply here and I'll send over a few times.
```

"Are you an OpenAI partner?":

```
No. I'm independent and not affiliated with or endorsed by OpenAI, Shopify or HubSpot. I work through OpenAI's official invitations so you keep ownership of your profile, ad account and data.
```

"Not interested":

```
Understood, thanks for telling me. I won't follow up.
```

Log every step in `operations/crm-tracker.csv` with channel set to `linkedin`.
