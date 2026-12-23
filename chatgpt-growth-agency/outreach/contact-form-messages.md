# Contact-Form Messages

Drafts only. Jerry fills in and submits each form by hand. Agency working name: First Answer Studio [TODO: confirm agency name].

Use a contact form only when no named person's business email or LinkedIn profile can be found. A form is the weakest channel so save it for Tier B and C prospects.

## Rules

- One submission per company, ever. No follow-up through the same form
- Skip any form or page that says "no solicitations", "no vendor inquiries", "sales pitches will be ignored" or similar
- Skip forms meant only for customer support, order issues, returns or press unless a "partnerships" or "business inquiry" option exists
- Choose the most accurate topic in any dropdown ("Business inquiry", "Partnerships", "Other"). Never pick "Order question" or "Customer support" to get seen
- Use Jerry's real name and usgrantsandconsulting@gmail.com in the form fields
- Say in the first sentence who he is and why he's writing
- Never pose as a customer. Never claim he built or accessed their live OpenAI profile or agent
- Fill the form by hand. No scripts, no auto-fill tools, no CAPTCHA workarounds. If a CAPTCHA blocks the form, solve it as a person or skip
- If the form requires a phone number, use his real one or skip the form

## Checklist per submission

- [ ] Checked the page and footer for a no-solicitation notice
- [ ] Confirmed this company has not been contacted through its form before (check the CRM)
- [ ] Picked an honest topic
- [ ] Filled every bracket and re-read the message
- [ ] Logged it in `operations/crm-tracker.csv` with channel `contact_form`

---

## Variant A: Standard (about 115 words with the sign-off)

```
Hi [Brand] team,

My name is Jerry Vixamar and this is a business inquiry. Could you pass it to whoever leads growth or ecommerce?

I'm an AI business consultant. I help businesses use AI to run leaner and make more money.

I prepared a short audit of [Brand] from your public site with a mock ChatGPT Business Agent concept. It's on paper only and I haven't accessed any account of yours.

Would the right person be open to a 20-minute fit call? Reply to the email below and I'll send over a few times.

Thanks,
Jerry Vixamar
AI Business Consultant
usgrantsandconsulting@gmail.com | [TODO: business mailing address]
I'm independent and not affiliated with OpenAI, Shopify or HubSpot.
```

## Variant B: Short (for forms with a tight character limit, about 55 words)

```
Business inquiry for your growth or ecommerce lead: I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money. I prepared a short ChatGPT audit of [Brand] from your public site. Open to a 20-minute call? Reply to usgrantsandconsulting@gmail.com. I'm independent and not affiliated with OpenAI or Shopify.
```

## Variant C: With one specific finding (about 125 words with the sign-off)

Use when the audit has a finding the team can check in ten seconds.

```
Hi [Brand] team,

This is a business inquiry for whoever leads growth or ecommerce. I'm Jerry Vixamar, an AI business consultant. I help businesses use AI to run leaner and make more money.

While preparing a short ChatGPT audit of [Brand] from your public site I noticed [specific finding, for example "the sizing details for [Product] are inside an image so they can't be read as text"]. I mapped a few more like it with a mock Business Agent concept.

Would the right person be open to a 20-minute fit call? Reply to the email below and I'll send over a few times.

Thanks,
Jerry Vixamar
AI Business Consultant
usgrantsandconsulting@gmail.com | [TODO: business mailing address]
I'm independent and not affiliated with OpenAI, Shopify or HubSpot.
```

---

## If they reply

They'll reply by email so continue there. Use the reply templates in `outreach/cold-email-sequence.md` and include the compliance footer from that file on any further commercial email.

If the reply is "please don't contact us", mark `do_not_contact` in the CRM and stop on every channel.
