# Access Request Checklist

**Use when:** the deposit has cleared (see `onboarding-checklist.md`, Gate 0).
**Rule:** official invitations and roles only. The client owns the ad account, the business profile, the data and the payment method.

Labels: VERIFIED = official source in `research/openai-chatgpt-ads-verification.md`. [VERIFY IN PRODUCT] = exact screen or label not confirmed, look before instructing the client.

---

## NEVER ask for, and never accept if offered

- **Passwords** for any account: OpenAI, ChatGPT, Shopify, email, analytics, domain registrar.
- **2FA or one-time codes**, backup codes, or "just read me the code" over the phone.
- **Payment card details**, bank logins, or card photos. The client enters their own card in Ads Manager.
- **Personal ID documents** (driver's license, passport, SSN, selfies). Identity verification is between the client and OpenAI's provider, Persona.
- **A shared login** or "use my account for now".
- **Customer personal data** by email or chat (order exports with names, emails, addresses). If a customer list is ever used for audiences, the client uploads it themselves inside Ads Manager.
- **Ownership** of anything. We are never the owner, the sole Admin, or the billing contact.

If a client sends any of these anyway: do not use it, reply "Thanks, but I can't use that. Please change that password / cancel that code. Here is the invitation step instead.", and delete the message.

---

## The ownership trap (read before touching any "connect" button)

VERIFIED: if a Business Hub profile does not yet belong to an organization, connecting it to an ad account **permanently assigns the profile to that ad account's organization**.

- [ ] The client's profile is only ever linked to the **client's own** ad account.
- [ ] **Never** link a client profile to an agency ad account, a test account, or Jerry's own organization. Not even "temporarily".
- [ ] Before any linking step, the client confirms on screen which organization is selected. Take a screenshot for the access log.
- [ ] The person who clicks "connect" is the client (owner or their admin), ideally on a screen share. Jerry does not click it.
- [ ] If the client has no ad account yet, **the client creates it** under their own organization and legal business name. Jerry does not create accounts for clients.

---

## What to request

### 1. ChatGPT Ads account (Ads Manager)

VERIFIED mechanics:

1. A **Global Admin** of the client's OpenAI organization opens Admin Console (admin.openai.com), then Global settings, then Share access.
2. They share the ad account to the **agency's organization Tenant ID**: `[TODO: agency OpenAI Tenant ID]`.
3. They choose permissions and an optional expiry date.
4. A Global Admin at the agency (Jerry) accepts, then assigns the role to himself.

Request:

- [ ] Role: **Member** as the default request, least privilege that lets us build and edit campaigns. [VERIFY IN PRODUCT: confirm what Member can and cannot do. If campaign creation, pixel/data source setup or agent linking requires Admin, ask for Admin and explain why in writing.]
- [ ] Roles available per ad account are Admin, Member, Viewer (VERIFIED). A ChatGPT workspace role or API org role grants no Ads access (VERIFIED).
- [ ] The client keeps at least one Admin of their own (VERIFIED: at least one account admin must remain). We are never the only Admin.
- [ ] Suggest an expiry date of pilot end plus 30 days, renewable. It shows the client we expect to earn the access.
- [ ] Client adds their own payment card. VERIFIED: billing is postpay to the saved card, and a temporary authorization hold appears when the card is added. Warn them about the hold.

Jerry's prerequisite: an OpenAI organization of his own to receive shares, so that a Tenant ID exists. [VERIFY IN PRODUCT: where the Tenant ID is displayed in Admin Console.] This is a one-time manual setup task for Jerry.

### 2. Business Hub profile

VERIFIED mechanics:

1. A profile admin opens the business in Business Hub, then Admins, then Add member.
2. They enter the email of **Jerry's own ChatGPT account**: `[TODO: founder email]` (must be the email on Jerry's ChatGPT login).
3. People outside the client's workspace can be added. An "Invite without ad account access" option exists for profile-only work.

Request:

- [ ] Member access to the profile via Add member.
- [ ] Ownership and owner-only steps stay with the owner (VERIFIED). Do not ask to become owner.
- [ ] If the client has not claimed the profile yet, **the client claims it**. See `business-hub-setup.md`.

### 3. Identity verification (client only)

- [ ] VERIFIED: some features require identity verification through Persona, which may ask for registration details, proof of authority, or the person's own government ID. Owner-only steps need the owner's own ChatGPT account. OpenAI Support cannot complete it for anyone, and neither can we.
- [ ] The client does this alone. Do not join a screen share while ID documents are on screen.
- [ ] VERIFIED: editing the agent's instructions requires Persona verification before publishing, and if an agent auto-publishes first, verification must be completed within 30 days. Treat this as the critical path. Ask on Day 1, check on Day 3 and Day 5.

### 4. Shopify

Use Shopify's official access request, not a shared login.

- [ ] Preferred: **collaborator access** requested through Shopify's official collaborator process, or a **staff account** the store owner creates for `[TODO: founder email]`. [VERIFY IN PRODUCT: Shopify's current collaborator request flow, whether the store requires a collaborator request code, and whether a free Shopify Partner account is needed on Jerry's side. Check Shopify's help center before sending instructions. Not covered in our verification doc.]
- [ ] Permissions to request, minimum needed: Products (view), Orders (view), Analytics/Reports (view), Apps (view and manage the ChatGPT app only if the client wants us to configure it), Online Store settings for policies (view). No access to payouts, billing, or customer export unless there is a written reason.
- [ ] The **client installs** OpenAI's free "ChatGPT" app from the Shopify App Store (VERIFIED: one app, developer OpenAI, price Free, covers claim, catalog, pixel and campaigns). Installing an app is an owner decision. We guide, they click.
- [ ] Inside the app, the client runs Connect Account and selects **their own** Ads Manager account (VERIFIED path: Connect Account, choose or create an Ads Manager account, select or create "OpenAI Pixel for Shopify"). Apply the ownership trap check above.

### 5. Analytics (view only)

- [ ] Google Analytics 4: Viewer role on the property, invited to `[TODO: founder email]`. [VERIFY IN PRODUCT: GA4 role names.]
- [ ] Any attribution tool the client already uses (VERIFIED partner setups include Triple Whale, Northbeam, Rockerbox): read-only seat if available.
- [ ] Shopify Analytics is covered by the Shopify permissions above.
- [ ] No edit rights on analytics unless a tag change is needed. If so, request it for a fixed period and note the dates in the access log.

### 6. Not needed (do not request)

Domain registrar, DNS, email platform, Meta or Google ad accounts, bank or payment processor, theme code editor. If domain verification by DNS record or HTML tag is needed (VERIFIED methods: business phone, business email, website domain via DNS TXT, HTML meta tag, HTML file or Cloudflare, or Shopify), the client adds the record. We send the exact value shown in Business Hub and they paste it.

---

## Access-request email (copy and paste)

```
Subject: 4 access steps for your ChatGPT pilot (about 15 minutes, no passwords)

Hi [First name],

To start your setup I need access through official invitations only. You keep ownership of everything: the ad account, the business profile, your data and your card. Please never send me a password, a 2FA code, card details or an ID document. I will not use them.

1. ChatGPT Ads account
   Your OpenAI Global Admin: Admin Console (admin.openai.com) > Global settings > Share access.
   Share your ad account to my organization's Tenant ID: [TODO: agency OpenAI Tenant ID]
   Role: [Member / Admin]. Feel free to set an expiry of [date].
   No ad account yet? Create it yourself under your legal business name and add your own card. I can sit on a call while you do it.

2. Business Hub profile
   In Business Hub: open your business > Admins > Add member.
   Enter my ChatGPT email: [TODO: founder email]

3. Shopify
   Please approve my collaborator request, or add a staff account for [TODO: founder email], with view access to Products, Orders and Analytics, plus the ChatGPT app.
   Also install OpenAI's free "ChatGPT" app from the Shopify App Store and connect it to YOUR Ads Manager account.

4. Analytics
   Add [TODO: founder email] as a Viewer on your GA4 property (and [tool] if you use it).

One step only you can do: OpenAI's identity verification. If Business Hub asks you to verify your identity, please do it this week. Neither OpenAI Support nor I can do it for you, and it is the most common cause of delay.

One thing we will never do: connect your business profile to anyone's ad account but your own. That link is permanent.

If any screen looks different from what I described, send me a screenshot (with nothing sensitive showing) or we can do a 15-minute screen share and you click through it.

Thanks,
Jerry
First Answer Studio
[TODO: founder email]

First Answer Studio is independent and not affiliated with, endorsed by, or certified by OpenAI or Shopify.
```

---

## Access log (keep one per client)

| Date | System | Granted by | Granted to | Role / permissions | Expiry | Screenshot saved | Removed on |
|---|---|---|---|---|---|---|---|
| | Ads Manager | | Tenant ID [TODO] | | | | |
| | Business Hub | | [TODO: founder email] | Member | | | |
| | Shopify | | | | | | |
| | GA4 | | | Viewer | | | |

## Access QA before any work

- [ ] I can open the client's ad account from my own organization, with the expected role.
- [ ] I can open the client's profile in Business Hub from my own ChatGPT login.
- [ ] The ad account's organization and billing profile show the **client's** legal name, not mine.
- [ ] The client still has at least one Admin of their own on the ad account.
- [ ] No password, code, card or ID was received. If one was, it was declined and deleted.
- [ ] Access log filled in.

## Offboarding (when an engagement ends)

- [ ] Ask the client to remove the ad account share, the Business Hub member, the Shopify collaborator or staff account, and analytics users. Send the list from the access log.
- [ ] Confirm in writing that all campaigns, the agent, the profile, the pixel and all data remain in the client's accounts.
- [ ] Delete client files not needed for the case study or tax records. Keep only what the agreement allows.
