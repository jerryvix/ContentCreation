# Startup Budget and Launch Checklist

Lean validation budget for a one-person sprint. Agency working name: First Answer Studio [TODO: confirm agency name].

Nothing in this file has been purchased, registered or created. Every item below is a task for Jerry to do himself.

Every price is an ESTIMATE from general knowledge of typical pricing, not checked against vendor pages on Dec 23, 2026. Verify each on the vendor's own pricing page before paying. Tool names are examples, not endorsements.

## Rule of thumb

Spend on what a prospect sees before they pay (a domain, a real email address). Delay everything else until a client's first payment clears.

## Validation budget (first 60 days): under $300

| # | Item | Why it's needed | Estimated cost | Buy when |
|---|---|---|---|---|
| 1 | Domain name (.com or .co), 1 year | Real email address and landing page URL | $12 to $20 a year. Some extensions cost more | Now |
| 2 | Business email on that domain, 1 mailbox | Cold email from a free Gmail address hurts trust and deliverability | $6 to $9 a month ($12 to $18 for the sprint) | Now |
| 3 | Landing page hosting on a free static host (for example GitHub Pages, Cloudflare Pages or Netlify free tier) | Hosts the page in `site/` | $0 | Now (free) |
| 4 | Calendar booking link (free tier of a scheduler or the one included with the email plan) | The single CTA in every message | $0 | Now (free) |
| 5 | CRM: `operations/crm-tracker.csv` in a spreadsheet, or a free CRM tier | Track every touch | $0 | Now (free) |
| 6 | E-signature free tier | Sign the pilot agreement | $0. Free tiers usually cap documents per month, so check the limit | When the first proposal goes out |
| 7 | Invoicing and payments (for example Stripe or a bank's invoicing tool) | Collect the 50% setup deposit | $0 monthly. Card processing is typically about 2.9% + $0.30 per payment, roughly $36 to $37 on a $1,250 deposit. ACH bank transfer is usually far cheaper | When the first proposal goes out |
| 8 | Screen recording free tier (for example Loom) | Short audit walkthroughs | $0. Free tiers cap video length and count | Now (free) |
| 9 | Video calls (free tier of Google Meet or Zoom) | Sales calls | $0. Free group calls may have time caps | Now (free) |
| 10 | ChatGPT account for Jerry's own testing and for being added to client profiles | Needed to be invited as a Business Hub member | $0 on the Free plan. A paid plan is optional, about $20 a month | Now (free) |
| 11 | Business mailing address for the email footer | A valid physical postal address is required in commercial email | $0 if using an address he is comfortable publishing. A PO box or private mailbox runs about $10 to $30 a month | Now, before the first cold email |
| 12 | Contract template review by an attorney | Protects both sides on the pilot agreement | $0 to $300+. Look first at free law-school or university clinics and student legal services | Before the first client signs |
| 13 | Contingency | Processing fees and small surprises | $50 | Hold |

Estimated totals:

- Bare minimum to start today (items 1 and 2): about $25 to $40
- Typical sprint total with a mailbox address and contingency: about $110 to $200
- Ceiling: $300. If spending heads past that before a client pays, stop and ask what the purchase proves

## Optional formal-business costs (not needed to validate)

Not legal or tax advice. Have a qualified attorney or CPA review before acting.

| Item | Notes | Estimated cost |
|---|---|---|
| Operating as a sole proprietor under his own name | Often the simplest way to take a first client. Confirm what applies to him with a professional | $0 to low |
| City business tax registration (Los Angeles) | Many cities require registration for anyone doing business there. Verify current rules and any small-business or new-business exemptions with the LA Office of Finance | Verify |
| Fictitious business name (DBA) for "First Answer Studio" | Generally needed in California when operating under a name that isn't his own legal name. Filed with the county and usually requires a newspaper publication. Verify with the LA County Registrar-Recorder | Roughly $30 to $150 total, verify |
| California LLC formation | Verify current filing fees, processing times and required follow-up filings (such as the Statement of Information) with the California Secretary of State | Verify |
| California LLC annual tax | California has an $800 minimum franchise tax that is commonly cited for LLCs. The rules on when it is first due and whether any first-year exemption applies have changed over the years. Do not assume any exemption applies. Verify the current rule with the Franchise Tax Board or a CPA before forming | Verify |
| EIN from the IRS | Free directly from the IRS. Never pay a third party for one | $0 |
| Business bank account | Keeps client money separate. Many online banks have no monthly fee | $0 to $15 a month |
| General or professional liability insurance | Worth a quote once there are 2 to 3 clients | Verify |
| Trademark search or filing | Not needed for validation. Do a free search of the USPTO database for the working name before investing in it | $0 to search |
| Student-status check | If Jerry is on a student visa or receives aid with work conditions, confirm with the university's international or financial-aid office that running a business is permitted | $0 |

Before forming any entity:

- [ ] Verify current California LLC formation timing and fees with the California Secretary of State
- [ ] Verify the $800 minimum franchise tax rules, due dates and any first-year rules with the Franchise Tax Board or a CPA
- [ ] Ask a professional whether forming in late December versus early January changes what is owed. This is a real question for a Dec 23 launch and the answer must come from them
- [ ] Decide only after the first client pays, unless a professional advises otherwise

## Buy now versus after the first paid client

Now (today, about $25 to $70):

- Domain
- One business mailbox
- Mailing address for the footer if he won't use his own
- Everything on a free tier: hosting, scheduler, CRM sheet, Loom, video calls

When the first proposal goes out ($0 upfront):

- E-signature free tier
- Payment and invoicing account
- Attorney or clinic review of the pilot agreement

After the first client's deposit clears:

- Business bank account
- DBA or entity decision, with professional advice
- Paid tiers only where a free cap is blocking real work
- Insurance quote

Not until 2 to 3 clients:

- Logo or brand design, paid website builder, paid CRM, outreach automation, reporting software, contractors

## Money rules

- Never front client ad spend. The client's own card sits in the client's own OpenAI Ads Manager billing profile and OpenAI bills the client directly
- Never put Jerry's card on a client's ad account, even "temporarily"
- Never build a client's profile or ad account under Jerry's name or organization
- Take the 50% setup deposit ($1,250) before starting work
- Offer ACH first to save both sides the card fee
- Set aside a share of every payment for taxes. Ask a CPA how much
- Never ask for a password. Access comes through official invitations and roles only

## Jerry's own OpenAI setup (needed before onboarding a client)

VERIFIED (OpenAI help pages, accessed 2026-12-23, listed in `research/openai-chatgpt-ads-verification.md`):

- To work in a client's ad account, the client's Global Admin shares the account from their Admin Console to the agency's organization **Tenant ID**, with a role of Admin, Member or Viewer. A Global Admin at the agency accepts the share and assigns roles
- To work in a client's Business Hub profile, the client's profile admin adds Jerry as a member using the email of his own ChatGPT account
- The client completes identity verification (Persona) themselves. Jerry cannot do it for them
- Linking a business profile to an ad account can permanently assign the profile to that ad account's organization. The client's profile must only ever be linked to the client's own ad account, never to anything in Jerry's organization

What this means for Jerry:

- He needs his own OpenAI organization so that it has a Tenant ID clients can share to. He must create and verify it himself. It has not been created for him
- NOT VERIFIED: the exact steps and requirements to create an agency-side organization without running ads of his own, and whether creating one has any cost. Check OpenAI's help article "Sharing a ChatGPT Ads account with another organization" and the Admin Console before the first sales call
- NOT VERIFIED: any OpenAI agency or partner program open to small agencies. Do not mention one

Checklist:

- [ ] Create or confirm his own OpenAI organization using the business email
- [ ] Find the organization's Tenant ID in the Admin Console and save it in a private note (it goes in the client onboarding email)
- [ ] Confirm he holds the Global Admin role in his own organization so he can accept shares
- [ ] Turn on two-factor authentication on that account
- [ ] Confirm which email his ChatGPT account uses, as clients will add that email to their Business Hub profile
- [ ] Read OpenAI's ad policies and Business Agents policy once end to end
- [ ] Do not create an ad account, start a campaign or add a payment method in his own organization unless he decides to run his own ads

## Launch checklist: manual setup tasks

### Today, before the first message (about 2 hours)

Identity and placeholders:

- [ ] Confirm the agency name [TODO: confirm agency name]. Do a quick web search and a free USPTO search for conflicts
- [ ] Register the domain
- [ ] Create one mailbox on the domain → this becomes usgrantsandconsulting@gmail.com
- [ ] Set up SPF, DKIM and DMARC records using the email provider's setup guide
- [ ] Send a test email to a personal Gmail address and confirm it lands in the inbox, not spam
- [ ] Create the booking page with a 20-minute "Fit call" event → [TODO: calendar booking link]
- [ ] Set booking hours and block Dec 24 afternoon, Dec 25, Dec 31 afternoon and Jan 1
- [ ] Decide the footer address → [TODO: business mailing address]
- [ ] Add an email signature: name, studio name, landing page URL

Landing page:

- [ ] Replace every [TODO] in the `site/` files
- [ ] Publish to a free static host and connect the domain → [TODO: landing page URL]
- [ ] Open the page on a phone and click every link and the booking button
- [ ] Confirm the page shows the "not affiliated with OpenAI, Shopify or HubSpot" line and makes no result claims

Profiles:

- [ ] Update the LinkedIn headline, About and Featured link (see `outreach/linkedin-sequence.md`)
- [ ] Update the Instagram bio and link if using DMs (see `outreach/instagram-dm-sequence.md`)

Outreach files:

- [ ] Find and replace the shared placeholders across `outreach/`: usgrantsandconsulting@gmail.com, [TODO: calendar booking link], [TODO: landing page URL], [TODO: business mailing address], [TODO: acquaintance's name], [TODO: last name]
- [ ] Open `operations/crm-tracker.csv` in a spreadsheet and delete the example row
- [ ] Load the top 10 prospects into the tracker
- [ ] Re-read each top-10 audit against the live site and fix anything that changed

Send (by hand):

- [ ] Text the acquaintance (warm-network A)
- [ ] Send the top 10 first touches
- [ ] Log all of it

### This week

- [ ] Record one 3-minute Loom walking through a sample audit
- [ ] Set up Jerry's own OpenAI organization and note the Tenant ID (section above)
- [ ] Create the e-signature account and upload the agreement built from `sales/pilot-agreement-term-sheet.md`
- [ ] Get the pilot agreement reviewed (clinic or attorney). Not legal advice
- [ ] Create the payment or invoicing account and send himself a $1 test invoice if the tool allows it
- [ ] Re-check OpenAI's ads page on or after Dec 31 for the current state of the $500 new-advertiser credit. Quote only the live headline and tell prospects to confirm terms on OpenAI's page

### Before the first client signs

- [ ] Pilot agreement reviewed and loaded for e-signature
- [ ] Deposit invoice template ready for $1,250
- [ ] Client onboarding email ready with Jerry's Tenant ID and ChatGPT account email and the steps for the client to share access
- [ ] Onboarding email states that the client owns the accounts, pays OpenAI directly and completes identity verification themselves
- [ ] Decision made, with professional input, on operating as a sole proprietor for now or forming an entity

### After the first deposit clears

- [ ] Open a separate bank account for the business
- [ ] Revisit the DBA and entity questions with a professional
- [ ] Start a simple income and expense sheet
- [ ] Ask the client on day one for permission to write a case study at the end of the pilot

## Added placeholders in this file

- [TODO: last name] is used in the cold-email footer in `outreach/cold-email-sequence.md` so the sender identity is complete
