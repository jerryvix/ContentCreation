# Contact-Form Messages

Drafts only. Jerry fills in and submits each form by hand. Sender: Jerry Vixamar, AI Business Consultant, usgrantsandconsulting@gmail.com.

Use a contact form only when no named person's business email or LinkedIn profile can be found. A form is the weakest channel so save it for Tier B and C prospects.

## Rules

- One submission per company, ever. No follow-up through the same form
- Skip any form or page that says "no solicitations", "no vendor inquiries", "sales pitches will be ignored" or similar
- Skip forms meant only for customer support, order issues, returns or press unless a "partnerships" or "business inquiry" option exists
- Choose the most accurate topic in any dropdown ("Business inquiry", "Partnerships", "Other"). Never pick "Order question" or "Customer support" to get seen
- Use Jerry's real name and usgrantsandconsulting@gmail.com in the form fields
- Say in the first sentence who he is and why he's writing
- Never pose as a customer
- Never state a price. The ask is a 20-minute phone call
- Quote a snapshot number only if it is in the dated run log
- Never promise a mention, a ranking or a sale
- Fill the form by hand. No scripts, no auto-fill tools, no CAPTCHA workarounds. If a CAPTCHA blocks the form, solve it as a person or skip
- If the form requires a phone number, use his real one or skip the form

## Checklist per submission

- [ ] Checked the page and footer for a no-solicitation notice
- [ ] Confirmed this company has not been contacted through its form before (check the CRM)
- [ ] Picked an honest topic
- [ ] Filled every bracket and re-read the message
- [ ] Logged it in `operations/crm-tracker.csv` with channel `contact_form`

---

## Variant A: Standard (about 120 words with the sign-off)

```
Hi [Brand] team,

My name is Jerry Vixamar and this is a business inquiry. Could you pass it to whoever leads marketing or growth?

I'm an AI business consultant. In 2026 I've helped multiple companies grow by more than $200M.

I asked 10 buying questions about [category] five times each on two AI assistants. [Brand] was named in [X] of the 100 answers. [Competitor] was named in [Y].

I measure how often AI assistants recommend your brand against three competitors, show you what they get wrong and fix what can be fixed.

Would the right person be open to a 20-minute phone call? Reply to the email below and I'll send over a few times.

Thanks,
Jerry Vixamar
AI Business Consultant
usgrantsandconsulting@gmail.com
I'm independent and not affiliated with OpenAI, Google or any AI company.
```

## Variant B: Short (for forms with a tight character limit, about 65 words)

```
Business inquiry for your marketing or growth lead: I'm Jerry Vixamar, an AI business consultant. I asked 10 buying questions about [category] five times each on two AI assistants and [Brand] was named in [X] of the 100 answers. Open to a 20-minute call to go through it? Reply to usgrantsandconsulting@gmail.com. I'm independent and not affiliated with OpenAI or Google.
```

## Variant C: With one specific finding (about 125 words with the sign-off)

Use when an audit has a finding the team can check in ten seconds.

```
Hi [Brand] team,

This is a business inquiry for whoever leads marketing or growth. I'm Jerry Vixamar, an AI business consultant. In 2026 I've helped multiple companies grow by more than $200M.

While looking at how AI assistants answer buying questions about [category] I noticed [specific finding, for example "[Review site] still lists a 120-night trial and your site says 365"]. An assistant that reads the old page can repeat the old terms.

I measure how often AI assistants recommend your brand against three competitors, show you what they get wrong and fix what can be fixed.

Would the right person be open to a 20-minute phone call? Reply to the email below and I'll send over a few times.

Thanks,
Jerry Vixamar
AI Business Consultant
usgrantsandconsulting@gmail.com
I'm independent and not affiliated with OpenAI, Google or any AI company.
```

---

## If they reply

They'll reply by email so continue there. Use the reply templates in `outreach/cold-email-sequence.md` and include the compliance footer from that file on any further commercial email. If they ask what it costs, offer the call as that file describes.

If the reply is "please don't contact us", mark `do_not_contact` in the CRM and stop on every channel.
