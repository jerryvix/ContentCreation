# LinkedIn Sequence

Drafts only. Jerry sends each one by hand from his own profile. No automation tools, no browser extensions that send for him. Sender: Jerry Vixamar, AI Business Consultant.

## Before sending anything

- [ ] Headline says what he does, for example: "AI Business Consultant | I measure how often AI assistants recommend your brand"
- [ ] About section carries the positioning line verbatim: "I measure how often AI assistants recommend your brand against three competitors, show you what they get wrong and fix what can be fixed."
- [ ] About section says he is independent of OpenAI, Google and every AI company
- [ ] Featured section links to [TODO: landing page URL]
- [ ] Profile photo and real name
- [ ] No price anywhere on the profile

## Sequence

| Step | When | Purpose |
|---|---|---|
| 1. Connection note | Day 0 | Honest reason to connect. No pitch link |
| 2. First message | Within 24 hours of acceptance | The brand's snapshot number and one ask |
| 3. Follow-up | 4 to 5 days later | One finding |
| 4. Snapshot offer | 5 to 7 days after that | Last message, offers the snapshot outright |

- One CTA throughout: a 20-minute phone call about low-risk ways to bring in more customers
- No price in any message. Scope and cost are covered on the call
- If they don't accept the connection, do not chase by InMail. Use email or leave them
- Stop when they reply, decline or go quiet after step 4
- Daily cap: 10 to 15 connection requests. LinkedIn limits personalized notes on free accounts so check the current allowance and spend notes on Tier A prospects first

This is also the channel for the 60-contact B2B test cell (software and services firms of 10 to 200 staff). For those, swap "shoppers" for "buyers" and "buying questions about [category]" for "questions buyers ask when choosing a [type of vendor]".

## Honesty rules

- Quote a snapshot number only if it is in the dated run log
- Never say an assistant will recommend them or that a fix will change an answer
- No client names, logos, numbers or testimonials for this service
- No fake mutual-interest lines
- No acronyms such as GEO or AEO

---

## 1. Connection note (under 300 characters)

Counts below include spaces with typical fill-ins. Re-check the count after filling brackets.

Option A (about 230 characters):

```
Hi [First name], I'm Jerry Vixamar, an AI business consultant. I ran 10 buying questions about [category] on two AI assistants, five times each and logged which brands were named. [Brand] is in the results. Open to connecting?
```

Option B, with a public detail (about 240 characters):

```
Hi [First name], I saw [Brand]'s [launch / feature / post about X]. I'm an AI business consultant and I measure how often AI assistants recommend a brand against its competitors. I ran [category] and [Brand] is in it. Open to connecting?
```

Option C, for agencies and referral partners (about 250 characters):

```
Hi [First name], I'm Jerry Vixamar, an AI business consultant. I measure how often AI assistants recommend a brand against its competitors. Your work with [niche or client type] overlaps with the brands I do this for and I'd like to connect.
```

---

## 2. First message (after they accept)

```
Thanks for connecting, [First name].

Quick context: I'm an AI business consultant and in 2026 I've helped multiple companies grow by more than $200M.

I asked 10 buying questions about [category] five times each on two AI assistants. [Brand] was named in [X] of the 100 answers. [Competitor] was named in [Y].

I measure how often AI assistants recommend your brand against three competitors, show you what they get wrong and fix what can be fixed.

Worth 20 minutes on the phone to go through your numbers and talk about low-risk ways to bring in more customers? Reply here and I'll send over a few times.
```

---

## 3. Follow-up (4 to 5 days later)

Use one real finding from that brand's file in `audits/` or from the snapshot log.

```
Hi [First name], one thing from my look at [Brand]: [specific finding, for example "[Review site] still lists a 120-night trial and your site says 365"]. An assistant that reads the old page can repeat the old terms.

I found [number] more like it. Worth 20 minutes on the phone to go through them? Reply here and I'll send over a few times.
```

---

## 4. Snapshot offer (last message)

```
Hi [First name], last note from me. The [category] snapshot with [Brand]'s line is yours either way.

If AI assistants are on your list for Q1, reply here and I'll send over a few times for a 20-minute call. If not, no reply needed and I won't message again.
```

---

## Reply handling

"Send it over":

```
Here it is: [link]. It covers 10 buying questions about [category], each asked five times on two assistants on [date]. Answers vary from run to run so treat the counts as a sample. Worth 20 minutes on the phone to go through it? Reply here and I'll send over a few times.
```

"What's the cost?":

```
The snapshot is free. The paid work starts with a fixed-scope measurement and you decide on anything further after you've seen it. The right scope depends on your category and competitors so I go through cost on a call. Worth 20 minutes? Reply here and I'll send over a few times.
```

"Can you guarantee we show up?":

```
No. I can't guarantee a mention, a ranking or a sale and nobody honestly can. What I guarantee is the measurement, a list of what the answers get wrong about [Brand] and fixes marked by how much evidence is behind each one.
```

"Don't the free tools do this?":

```
They give one scan and a score and you should run them. I run your buying questions five times each on three assistants against three competitors you name and hand you a fix list. If the free scan answers your question you don't need me.
```

"Are you an OpenAI partner?":

```
No. I'm independent and not affiliated with or endorsed by OpenAI, Google or any AI company. I use the same public assistants your customers use.
```

"No for us":

```
Understood, thanks for telling me. I won't follow up.
```

Log every step in `operations/crm-tracker.csv` with channel set to `linkedin`. Note whether the prospect asked about ads, about organic visibility or about both.
