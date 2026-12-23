# Deploying the landing page

Four files make up the site. No build step, no dependencies, no external fonts or scripts.

| File | What it is |
|---|---|
| `index.html` | The whole page |
| `styles.css` | Styling (system fonts only) |
| `script.js` | Mobile menu toggle and the audit form's email handoff. The page works without it. |
| `og-image.png` | 1200 x 630 preview image for link shares (Slack, LinkedIn, iMessage, X) |

`DEPLOY.md` is this file. It does not need to be public, but nothing in it is sensitive.

**Time needed:** about 15 minutes. **Cost:** $0 on any of the three hosts below. Creating a hosting account and buying a domain are your steps. Nothing has been created or purchased for you.

---

## Step 1. Replace the placeholders (do this before deploying)

Every placeholder is in `index.html`. Nothing to change in `styles.css` or `script.js`.

| Placeholder | Replace with | Where it appears | Count |
|---|---|---|---|
| `[TODO: founder email]` | Your sending address, for example `jerry@yourdomain.com` | Form `action`, form `data-mailto`, "Or email ... directly" link (href and text), "email me" link in the founder section, footer link (href and text) | 7 |
| `[TODO: calendar booking link]` | Full booking URL including `https://` (Calendly, Cal.com, Google Calendar appointment page) | "Book a 20-minute fit call" button in Pricing, same button in the audit section, "Book a call" in the footer | 3 |
| `[TODO: landing page URL]` | The final public URL, with `https://` and **no trailing slash**, for example `https://firstanswerstudio.com` | `canonical`, `og:url`, `og:image`, `twitter:image` in the `<head>` | 4 |
| `First Answer Studio` ([TODO: confirm agency name]) | Keep it, or replace with your final name | Title, meta tags, header, pricing cards, FAQ, footer | 12 |

The comment block at the top of `index.html` also lists these placeholders (one more mention of each). The commands below replace those too, which is harmless.

### Fastest way: three commands

Run from inside the `site/` folder. Edit the three values first.

macOS:

```bash
sed -i '' 's|\[TODO: founder email\]|jerry@yourdomain.com|g' index.html
sed -i '' 's|\[TODO: calendar booking link\]|https://cal.com/your-handle/fit-call|g' index.html
sed -i '' 's|\[TODO: landing page URL\]|https://yourdomain.com|g' index.html
```

Linux: same commands with `sed -i` instead of `sed -i ''`.

Or open `index.html` in any text editor and use Find and Replace for each placeholder.

### Check nothing is left

```bash
grep -n "TODO" index.html
```

The only lines that should remain are inside the comment block at the top of the file. Delete that comment block if you like.

### If you rename the agency

Find and replace `First Answer Studio` across `index.html`. Then also:

- Regenerate or edit `og-image.png`, which has the name baked into the image. If you skip this, delete the two `og:image` / `twitter:image` lines plus the `og:image:width`, `og:image:height`, `og:image:alt` lines, and change `twitter:card` to `summary`.
- The square "F" logo mark (header and favicon) is an inline SVG. It still works as a generic mark, or swap the letter path.

### Optional settings

| Setting | Where | Default |
|---|---|---|
| Analytics | Commented block near the end of `<head>` in `index.html`. Uncomment ONE option (Plausible or GA4) and fill in the ID. | Off. Nothing loads until you uncomment it. |
| Form backend | Commented instructions directly above the `<form>` tag in `index.html` | Off. The form uses `mailto:` |
| Ad spend ranges | `<select id="f-spend">` options in `index.html` | Six ranges, edit freely |

---

## Step 2. Test locally (2 minutes)

1. Double-click `index.html` to open it in a browser.
2. Click every nav link and both "Book a 20-minute fit call" buttons. They should open your booking page.
3. Fill in the form and press "Request my audit". Your email app should open with a pre-filled message addressed to you. Send it to yourself once.
4. Narrow the browser window to phone width and check the Menu button opens and closes.

---

## Step 3. Deploy. Pick ONE host

### Option A. Netlify Drop (fastest, no Git needed)

1. Go to https://app.netlify.com/drop and sign in or create a free account.
2. Drag the whole `site` folder onto the page.
3. Netlify gives you a live URL like `https://random-name-123.netlify.app` in under a minute.
4. Rename it: Site configuration, then Change site name.
5. Custom domain (optional): Domain management, then Add a domain, and follow the DNS instructions.
6. To update later: Deploys tab, drag the folder again.

Good to know: Netlify can also receive the form for you (Netlify Forms, free tier). See the comment above the `<form>` tag in `index.html`.

### Option B. Cloudflare Pages (free, fast, good if your domain is on Cloudflare)

1. Go to https://dash.cloudflare.com and sign in or create a free account.
2. Workers & Pages, then Create, then the Pages tab, then "Upload assets" (direct upload).
3. Name the project, drag the `site` folder in, and press Deploy.
4. You get `https://your-project.pages.dev`.
5. Custom domain (optional): open the project, Custom domains, then Set up a custom domain.
6. To update later: open the project, Create deployment, upload the folder again.

### Option C. GitHub Pages (free, good if you already use GitHub)

This project already lives in a Git repository, but the page sits in a subfolder (`chatgpt-growth-agency/site/`), and GitHub Pages only serves from a repository's root or a `/docs` folder. It also requires a public repository on GitHub's free plan. The simplest route is a small separate public repo that holds only these four files.

1. On github.com, create a new **public** repository, for example `first-answer-studio`. Do not put prospect lists, outreach or pricing notes in it. Site files only.
2. On the new repo's page choose "uploading an existing file", drag in `index.html`, `styles.css`, `script.js` and `og-image.png`, and commit.
3. Settings, then Pages. Under "Build and deployment" set Source to "Deploy from a branch", Branch to `main`, folder to `/ (root)`. Save.
4. After a minute or two the page is live at `https://YOUR-USERNAME.github.io/first-answer-studio/`.
5. Custom domain (optional): Settings, then Pages, then Custom domain, and add the DNS records GitHub shows you.
6. To update later: upload the changed file again, or push with Git.

---

## Step 4. After it is live

- [ ] If the final URL differs from what you put in Step 1, update the four `[TODO: landing page URL]` spots and redeploy.
- [ ] Open the live URL on your phone. Tap the menu, a FAQ item, the booking button and the form.
- [ ] Send yourself one real audit request through the form.
- [ ] Paste the URL into a Slack or iMessage draft to confirm the preview card (title, description, image) shows. LinkedIn's Post Inspector can refresh a cached preview.
- [ ] Put the URL wherever `[TODO: landing page URL]` appears in the rest of the project (one-pager, outreach templates, email signature).
- [ ] Re-read the page's platform facts against OpenAI's public pages before any big send. They were read on December 23, 2026 and the products are in beta. The date is stated in two places on the page (the "What OpenAI actually launched" intro and the footer). Update both if you re-verify.
- [ ] Re-check the $500 ad credit line in the Pricing section on or after December 31, 2026. OpenAI's banner says the offer ends that day. If it is gone, delete that one `<li>` in `.price-notes`. The same sentence does not appear anywhere else on the page.

---

## About the form (read once)

**Default: `mailto:`.** Pressing "Request my audit" opens the visitor's own email app with a message addressed to you and their answers filled in. It needs no server or account and cannot break. The trade-offs: the visitor must press send in their email app, and it does nothing for someone on a device with no email app configured. The page tells them this and shows your address as a fallback.

**Upgrade when you have traffic:** switch to a form backend (Formspree, Basin, Getform or Netlify Forms) so submissions arrive without the extra step. The exact replacement `<form>` tag is in the comment above the form in `index.html`. `script.js` detects the change by itself and steps aside. Free tiers and limits vary by provider, so check their current pricing pages. Creating that account is your step.

---

## What is deliberately NOT on the page

Keep it this way when you edit.

- No testimonials, client logos, results or case studies. There are none yet, and the founder section says so.
- No OpenAI, ChatGPT, Shopify or HubSpot logos or brand marks. The hero graphic is a generic diagram labeled "Illustration only, not a screenshot".
- No promise of revenue, ROAS, rankings or organic recommendations. The "What we don't promise" section and FAQ state this.
- The line "Independent. Not affiliated with or endorsed by OpenAI, Shopify or HubSpot." appears in the hero, the FAQ and the footer. Do not remove it.
- No cookies, trackers or third-party requests until you switch analytics on. If you enable GA4, consider whether you need a cookie notice for your visitors. Not legal advice, have a qualified attorney review.
