#!/usr/bin/env python3
"""Live-site enrichment for prospect candidates.

For each candidate root domain this makes at most TWO polite requests
(homepage, then one contact page) and records only what the brand itself
publishes on those public pages: platform, currency, listed prices,
marketing/analytics tags, programme links, social links and any business
email the brand prints. No logins, no rate-limit evasion: a 403/429/timeout
is recorded as "blocked" and the candidate is rejected as unverifiable.

Usage: enrich.py candidates.csv cache_dir [workers]
"""
import csv, json, os, re, sys, time, html
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlparse
import requests

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126 Safari/537.36")
TODAY = time.strftime("%Y-%m-%d")

# tag name -> (group, regex on raw html, lowercase)
TECH = {
    # ad platforms
    "Meta Pixel": ("ads", r"connect\.facebook\.net|fbq\(|facebook-pixel|\\?\"pixel_id\\?\"\s*:\s*\\?\"\d{10,}"),
    "Google Ads tag": ("ads", r"aw-\d{8,12}"),
    "TikTok Pixel": ("ads", r"analytics\.tiktok\.com|ttq\.load|tiktok-pixel|\\?\"pixel_code\\?\""),
    "Pinterest Tag": ("ads", r"pintrk\(|s\.pinimg\.com/ct|pinterest-tag|\\?\"tagid\\?\""),
    "Snap Pixel": ("ads", r"sc-static\.net/scevent|snaptr\("),
    "Microsoft Ads UET": ("ads", r"bat\.bing\.com"),
    "Reddit Pixel": ("ads", r"redditstatic\.com/ads|rdt\('init'"),
    "X/Twitter Pixel": ("ads", r"static\.ads-twitter\.com|twq\("),
    "AppLovin/Axon Pixel": ("ads", r"axon\.ai|applovin"),
    "Criteo": ("ads", r"criteo\.(com|net)"),
    "Amazon Ads tag": ("ads", r"amazon-adsystem\.com"),
    # tv / podcast / ctv
    "Podscribe (podcast ads)": ("tvpod", r"podscribe"),
    "Tatari (TV ads)": ("tvpod", r"tatari"),
    "MNTN (CTV ads)": ("tvpod", r"mountain\.com|mntn"),
    "Spotify Ad Analytics": ("tvpod", r"pdst\.fm|podsights"),
    # attribution
    "Triple Whale": ("attribution", r"triplewhale|triple-whale|\btw-[a-z0-9]{4,}"),
    "Northbeam": ("attribution", r"northbeam"),
    "Elevar": ("attribution", r"elevar"),
    "Rockerbox": ("attribution", r"rockerbox|getrockerbox"),
    "Polar Analytics": ("attribution", r"polaranalytics"),
    "Fairing/KnoCommerce survey": ("attribution", r"fairing\.co|enquirelabs|knocommerce"),
    # email / sms
    "Klaviyo": ("emailsms", r"klaviyo"),
    "Attentive": ("emailsms", r"attentive(mobile)?\.com|attn\.tv|__attentive"),
    "Postscript": ("emailsms", r"postscript\.io|sdk\.postscript"),
    "Sendlane": ("emailsms", r"sendlane"),
    "Omnisend": ("emailsms", r"omnisend"),
    "Iterable/Braze": ("emailsms", r"iterable\.com|braze\.com|appboy"),
    # affiliate / referral / creator
    "ShareASale": ("affiliate", r"shareasale"),
    "Impact": ("affiliate", r"impactradius|impact\.com|\.pxf\.io|ojrq\.net"),
    "Refersion": ("affiliate", r"refersion"),
    "Social Snowball": ("affiliate", r"socialsnowball"),
    "Friendbuy": ("affiliate", r"friendbuy"),
    "Awin": ("affiliate", r"awin1\.com|dwin1\.com"),
    "CJ Affiliate": ("affiliate", r"cj\.dotomi|emjcd\.com|cjevent"),
    "Rakuten Advertising": ("affiliate", r"rakuten(advertising|marketing)|linksynergy"),
    "GRIN": ("affiliate", r"grin\.co"),
    "Superfiliate": ("affiliate", r"superfiliate"),
    "UpPromote": ("affiliate", r"uppromote|secomapp"),
    "Levanta/Partnerize": ("affiliate", r"levanta|partnerize|prf\.hn"),
    "ReferralCandy/Talkable/Extole": ("affiliate", r"referralcandy|talkable|extole|mention-me"),
    "Shopify Collabs / ShopMy / LTK": ("affiliate", r"shopmy\.us|liketoknow|rstyle\.me|dovetale"),
    # reviews / ugc / loyalty
    "Yotpo": ("reviews", r"yotpo"),
    "Okendo": ("reviews", r"okendo"),
    "Judge.me": ("reviews", r"judge\.me|judgeme"),
    "Stamped": ("reviews", r"stamped\.io"),
    "Loox": ("reviews", r"loox\.io"),
    "Junip": ("reviews", r"junip"),
    "Trustpilot widget": ("reviews", r"widget\.trustpilot"),
    "Bazaarvoice/PowerReviews": ("reviews", r"bazaarvoice|powerreviews"),
    "Smile.io": ("loyalty", r"smile\.io|sweettooth"),
    "LoyaltyLion": ("loyalty", r"loyaltylion"),
    "Rivo/Inveterate": ("loyalty", r"rivo\.io|inveterate"),
    # subscriptions
    "Recharge": ("subs", r"rechargeapps|rechargepayments|rechargecdn"),
    "Skio": ("subs", r"skio\.com"),
    "Loop Subscriptions": ("subs", r"loopwork\.co|loop-subscriptions"),
    "Stay AI / Smartrr / Ordergroove": ("subs", r"stay\.ai|retextion|smartrr|ordergroove"),
    # cro / personalization / support
    "Rebuy": ("cro", r"rebuyengine"),
    "Octane AI quiz": ("cro", r"octaneai"),
    "Intelligems/Shoplift (A/B)": ("cro", r"intelligems|shoplift\.ai"),
    "Privy/Justuno/OptiMonk": ("cro", r"privy\.com|justuno|optimonk"),
    "Nosto/LimeSpot/Dynamic Yield": ("cro", r"nosto\.com|limespot|dynamicyield"),
    "Hotjar/Clarity/Lucky Orange": ("cro", r"hotjar|clarity\.ms|luckyorange"),
    "Gorgias": ("support", r"gorgias"),
    "Zendesk/Kustomer/Richpanel": ("support", r"zdassets|zendesk|kustomer|richpanel"),
    # bnpl / cross-border
    "Affirm": ("bnpl", r"affirm\.com|affirm\.js"),
    "Klarna": ("bnpl", r"klarna"),
    "Afterpay": ("bnpl", r"afterpay"),
    "Global-e / Flow (cross-border)": ("xborder", r"global-e\.com|globale|flow\.io"),
}

LINKS = {  # label -> regex on anchor href+text (lowercase)
    "affiliate_link": r"affiliate|ambassador|creator program|influencer|partner program|brand rep",
    "referral_link": r"refer a friend|refer-a-friend|give \$?\d+|referral",
    "rewards_link": r"rewards|loyalty|vip club|perks program",
    "store_locator_link": r"store locator|store-locator|find a store|find in store|stockist|where to buy|our stores|retailers|find a retailer|locations|showroom",
    "wholesale_link": r"wholesale|trade program|to the trade|b2b|corporate (gift|order|sales)|bulk order|dealer",
    "careers_link": r"careers|we're hiring|we are hiring|join our team|/jobs|join the team",
    "press_link": r"/press|press\b|in the news|as seen in",
    "quiz_link": r"quiz|product finder|find your|fit finder|size guide|compare",
    "faq_link": r"faq|help center|support center|shipping|returns|warranty|guarantee",
    "subscribe_link": r"subscribe & save|subscribe and save|subscription|membership",
    "financing_link": r"financing|pay over time",
    "contact_link": r"contact",
    "about_link": r"our story|about us|/about|founder|our mission",
}

PRICE_RE = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d{1,5})(?:\.(\d{2}))?")
EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
VOLUME_RE = re.compile(
    r"((?:over |more than )?\d[\d,\.]{0,12}\s?(?:k|m|million|thousand)?\+?)\s*"
    r"(?:5[- ]star |five[- ]star |verified |happy |customer |glowing |real )*"
    r"(reviews|ratings|customers|sold|orders shipped|members|subscribers|happy sleepers|pets served|homes)",
    re.I)
BAD_EMAIL = ("sentry", "example.", "wixpress", ".png", ".jpg", ".webp", ".svg", "@2x", "shopify.com",
             "godaddy", "domain.com", "email.com", "yourname", "name@", "user@", "@sentry")


def get(url, timeout=25):
    try:
        r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
                                        "Accept": "text/html,application/xhtml+xml"},
                         timeout=timeout, allow_redirects=True)
        return r.status_code, r.url, r.text if r.status_code == 200 else ""
    except Exception as e:  # noqa
        return 0, url, ""


def visible_text(doc):
    doc = re.sub(r"(?is)<(script|style|noscript|svg|template)[^>]*>.*?</\1>", " ", doc)
    doc = re.sub(r"(?s)<[^>]+>", " ", doc)
    return re.sub(r"\s+", " ", html.unescape(doc))


def emails_in(doc, root):
    out = []
    for e in set(EMAIL_RE.findall(html.unescape(doc))):
        el = e.lower().strip(".")
        if any(b in el for b in BAD_EMAIL) or len(el) > 60:
            continue
        if re.search(r"\.(png|jpe?g|gif|webp|svg|js|css)$", el):
            continue
        out.append(el)
    # prefer addresses on the brand's own domain
    base = root.split(".")[0]
    out.sort(key=lambda x: (0 if base in x.split("@")[1] else 1, x))
    return out[:4]


def analyse(root):
    res = {"root_domain": root, "checked": TODAY}
    status, final, doc = get("https://" + root + "/")
    if status == 0:
        status, final, doc = get("https://www." + root + "/")
    res.update(home_status=status, home_url=final)
    if status != 200 or len(doc) < 2000:
        res["ok"] = False
        return res
    doc = doc[:3_000_000]
    res["ok"] = True
    low = doc.lower()
    fh = urlparse(final).netloc.lower().replace("www.", "")
    res["redirected_domain"] = fh if fh != root else ""
    m = re.search(r"<title[^>]*>(.*?)</title>", doc, re.I | re.S)
    res["title"] = html.unescape(re.sub(r"\s+", " ", m.group(1)).strip())[:200] if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', doc, re.I | re.S)
    res["description"] = html.unescape(re.sub(r"\s+", " ", m.group(1)).strip())[:400] if m else ""
    # platform
    m = re.search(r'Shopify\.shop\s*=\s*"([^"]+)"', doc)
    res["shopify_shop"] = m.group(1) if m else ""
    res["is_shopify"] = bool(m) or "cdn.shopify.com" in low or "myshopify.com" in low
    plat = "Shopify" if res["is_shopify"] else ""
    if not plat:
        for name, pat in (("BigCommerce", r"bigcommerce"), ("WooCommerce", r"woocommerce"),
                          ("Magento/Adobe Commerce", r"mage/cookies|magento"),
                          ("Salesforce Commerce Cloud", r"demandware"), ("Squarespace", r"squarespace"),
                          ("Wix", r"wixstatic"), ("Webflow", r"webflow")):
            if re.search(pat, low):
                plat = name
                break
    res["platform"] = plat or "unknown"
    m = re.search(r'Shopify\.currency\s*=\s*\{"active":"([A-Z]{3})"', doc)
    res["currency"] = m.group(1) if m else ("USD" if 'content="usd"' in low or '"pricecurrency":"usd"' in low.replace(" ", "") else "")
    m = re.search(r'Shopify\.country\s*=\s*"([A-Z]{2})"', doc)
    res["shopify_country"] = m.group(1) if m else ""
    # tech tags
    tags = {}
    for name, (group, pat) in TECH.items():
        if re.search(pat, low):
            tags.setdefault(group, []).append(name)
    res["tech"] = tags
    res["google_ads_ids"] = sorted(set(re.findall(r"AW-\d{8,12}", doc)))[:3]
    # anchors
    links = {}
    anchors = re.findall(r'(?is)<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', doc)
    for href, text in anchors:
        t = (href + " " + re.sub(r"<[^>]+>", " ", text)).lower()
        t = re.sub(r"\s+", " ", t)
        for label, pat in LINKS.items():
            if label not in links and re.search(pat, t) and not href.lower().startswith(("mailto:", "tel:", "javascript")):
                links[label] = urljoin(final, href)
    res["links"] = links
    socials = {}
    for net, pat in (("instagram", r'https?://(?:www\.)?instagram\.com/[A-Za-z0-9_.]+'),
                     ("linkedin", r'https?://(?:www\.)?linkedin\.com/company/[A-Za-z0-9_.%-]+'),
                     ("tiktok", r'https?://(?:www\.)?tiktok\.com/@[A-Za-z0-9_.]+'),
                     ("youtube", r'https?://(?:www\.)?youtube\.com/(?:@|c/|channel/|user/)[A-Za-z0-9_.-]+')):
        mm = [u for u in re.findall(pat, doc) if not re.search(r"/(p|reel|explore|share|sharer)\b", u)]
        if mm:
            socials[net] = mm[0].rstrip("/.")
    res["socials"] = socials
    text = visible_text(doc)
    prices = []
    for whole, cents in PRICE_RE.findall(text):
        v = float(whole.replace(",", ""))
        if 5 <= v <= 20000:
            prices.append(v)
    prices.sort()
    res["price_count"] = len(prices)
    if len(prices) >= 3:
        res["price_min"], res["price_median"], res["price_max"] = prices[0], prices[len(prices) // 2], prices[-1]
    vols = []
    for mnum, noun in VOLUME_RE.findall(text):
        digits = re.sub(r"[^\d]", "", mnum)
        if not digits:
            continue
        n = float(re.sub(r"[^\d.]", "", mnum.replace(",", "")) or 0)
        ml = mnum.lower()
        if "million" in ml or re.search(r"\dm\b|\d\s?m\+", ml):
            n *= 1_000_000
        elif "thousand" in ml or "k" in ml:
            n *= 1000
        if n >= 500:
            vols.append((int(n), (mnum.strip() + " " + noun).strip()))
    vols.sort(reverse=True)
    res["volume_claims"] = [v[1] for v in vols[:3]]
    res["volume_max"] = vols[0][0] if vols else 0
    res["free_ship_threshold"] = ""
    m = re.search(r"free (?:u\.?s\.? )?shipping (?:on (?:all )?(?:u\.?s\.? )?orders )?(?:over|above|\$)\s?\$?(\d{2,4})", text, re.I)
    if m:
        res["free_ship_threshold"] = m.group(1)
    snippet = re.search(r"(warranty|guarantee|free returns|day (?:trial|returns?|money))[^.]{0,80}", text, re.I)
    m2 = re.search(r"(\d{2,3})[- ](?:day|night)s? (?:risk[- ]free |free |home |sleep )?(trial|returns?|money[- ]back|guarantee)", text, re.I)
    res["policy_snippet"] = m2.group(0) if m2 else ""
    m3 = re.search(r"(lifetime|\d{1,2}[- ]year) (?:limited )?warranty", text, re.I)
    res["warranty_snippet"] = m3.group(0) if m3 else ""
    res["emails"] = emails_in(doc, root)
    # one polite follow-up request: contact page
    curl = links.get("contact_link") or urljoin(final, "/pages/contact")
    if urlparse(curl).netloc.replace("www.", "") in (fh, root):
        time.sleep(2.0)
        cs, cfinal, cdoc = get(curl, timeout=20)
        res["contact_status"] = cs
        if cs == 200:
            res["contact_url"] = cfinal
            res["contact_has_form"] = "<form" in cdoc.lower() and ("contact" in cdoc.lower())
            ce = emails_in(cdoc, root)
            res["emails"] = list(dict.fromkeys(ce + res["emails"]))[:4]
        elif "contact_link" in links:
            res["contact_url"] = links["contact_link"]
    else:
        res["contact_url"] = curl  # off-site help centre link the brand publishes
    return res


def main():
    if sys.argv[1] == "--one":
        d, p = sys.argv[2], sys.argv[3]
        try:
            r = analyse(d)
        except Exception as e:  # noqa
            r = {"root_domain": d, "ok": False, "home_status": -1, "error": str(e)[:200], "checked": TODAY}
        with open(p, "w") as f:
            json.dump(r, f)
        return
    src, cache = sys.argv[1], sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    os.makedirs(cache, exist_ok=True)
    roots = []
    with open(src, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            d = (row.get("root_domain") or "").strip().lower()
            if d and not os.path.exists(os.path.join(cache, d + ".json")):
                roots.append(d)
    roots = list(dict.fromkeys(roots))
    print(f"to fetch: {len(roots)}", flush=True)

    import subprocess

    def work(d):
        # each domain runs in its own process with a hard timeout so one
        # pathological page cannot stall the whole run
        p = os.path.join(cache, d + ".json")
        if os.path.exists(p):  # another worker pool already checked it
            return json.load(open(p)).get("ok")
        try:
            subprocess.run([sys.executable, os.path.abspath(__file__), "--one", d, p], timeout=100,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            pass
        if not os.path.exists(p):
            with open(p, "w") as f:
                json.dump({"root_domain": d, "ok": False, "home_status": -1, "error": "timeout", "checked": TODAY}, f)
        try:
            return json.load(open(p)).get("ok")
        except Exception:  # noqa
            return False

    done = ok = 0
    with ThreadPoolExecutor(workers) as ex:
        for r in ex.map(work, roots):
            done += 1
            ok += bool(r)
            if done % 100 == 0:
                print(f"{done}/{len(roots)} ok={ok}", flush=True)
    print(f"finished {done} ok={ok}")


if __name__ == "__main__":
    main()
