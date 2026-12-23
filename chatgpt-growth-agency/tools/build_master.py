#!/usr/bin/env python3
"""Qualify, score and export the prospect universe from the live-site cache.

Every signal written to the CSV is something observed on the brand's own
public pages on the research date (URL recorded per row), or a sourced note
carried over from candidate sourcing / manual research (overrides file).
Scores are rule-based so each one can be traced back to recorded evidence.

Usage: build_master.py candidates.csv cache_dir out_dir [overrides.json]
"""
import csv, json, os, re, sys, random, collections, statistics

TARGET = 2000
CAT = {
    "01": "Furniture & home decor", "02": "Sleep, bedding & bath", "03": "Kitchen & cookware",
    "04": "Outdoor gear", "05": "Fitness & sports", "06": "Beauty & personal care",
    "07": "Men's apparel & footwear", "08": "Women's apparel & footwear",
    "09": "Jewelry, watches, bags & eyewear", "10": "Baby, kids & family", "11": "Pet",
    "12": "Consumer electronics & office", "13": "Home improvement & garden",
    "14": "Automotive & hobby", "15": "Food, beverage & gifting",
}
# how much shoppers research/compare before buying (drives ChatGPT fit), 0-5
RESEARCH = {"01": 5, "02": 5, "03": 4, "04": 4, "05": 5, "06": 4, "07": 3, "08": 3, "09": 4,
            "10": 5, "11": 4, "12": 5, "13": 5, "14": 4, "15": 2}
QUESTIONS = {
    "01": "size, materials, lead time, assembly and returns", "02": "firmness, materials, trial length and sizing",
    "03": "materials, compatibility, care and which set to buy", "04": "specs, weight, fit for a trip or vehicle, and warranty",
    "05": "which model fits their goal, specs, space needs and warranty", "06": "ingredients, skin or hair type fit, routine order and results timing",
    "07": "fit, sizing, fabric and how it compares with alternatives", "08": "fit, sizing, fabric and occasion suitability",
    "09": "materials, sizing, durability, warranty and gifting", "10": "age fit, safety standards, compatibility and what to buy first",
    "11": "ingredients or sizing for their pet, safety and subscription terms", "12": "compatibility, specs, comparisons and warranty",
    "13": "sizing or coverage, installation, filter or part replacement and running cost", "14": "vehicle or model compatibility, install difficulty and specs",
    "15": "flavors, dietary fit, gifting, delivery dates and subscription terms",
}
RESTRICTED = [  # (reason, regex on title+description) -> reject: restricted / uncertain ad category
    ("alcohol", r"\b(wine|winery|whiskey|whisky|bourbon|vodka|tequila|mezcal|craft beer|brewery|distillery|hard seltzer|spirits)\b"),
    ("cannabis/CBD", r"\b(cbd|thc|cannabis|hemp extract|delta[- ]?8|delta[- ]?9)\b"),
    ("tobacco/vape", r"\b(vape|vapor|nicotine|cigar|tobacco|kratom)\b"),
    ("weapons", r"\b(firearm|ammo|ammunition|rifle|handgun|holster|suppressor)\b"),
    ("supplements with health claims", r"\b(supplements?|vitamins?|probiotics?|nootropics?|testosterone|weight loss|fat burner|pre-workout|protein powder|gummies|collagen|greens powder|electrolyte)\b"),
    ("medical/prescription", r"\b(prescription|telehealth|rx|semaglutide|glp-1|hearing aids?)\b"),
    ("gambling/financial", r"\b(sportsbook|casino|crypto|loans?)\b"),
]
# analyst screen: public companies, conglomerate-owned or enterprise-scale brands (slow procurement)
TOO_LARGE = set("""yeti.com onepeloton.com peloton.com therabody.com hyperice.com lodgecastiron.com kith.com orvis.com
patagonia.com ouraring.com traeger.com weber.com solostove.com allbirds.com warbyparker.com wearfigs.com vuoriclothing.com
skims.com glossier.com gymshark.com lululemon.com casetify.com leatherman.com secretlab.co eightsleep.com tommyjohn.com
hannaandersson.com stetson.com travelpro.com nordicware.com biggreenegg.com chewy.com casper.com purple.com tempurpedic.com
saatva.com sleepnumber.com away.com awaytravel.com tecovas.com bombas.com untuckit.com bonobos.com everlane.com reformation.com
rothys.com mejuri.com brilliantearth.com bluenile.com mvmt.com fossil.com samsonite.com tumi.com rimowa.com herschel.com
osprey.com thenorthface.com arcteryx.com rei.com backcountry.com garmin.com gopro.com sonos.com bose.com anker.com
logitech.com razer.com dyson.com vitamix.com breville.com kitchenaid.com lecreuset.com staub.com allclad.com ooni.com
hexclad.com ninjakitchen.com sharkclean.com irobot.com ring.com simplisafe.com wyze.com ecoflow.com jackery.com bluettipower.com
goalzero.com radpowerbikes.com lectricebikes.com trekbikes.com specialized.com canyon.com whoop.com hydrow.com tonal.com
nordictrack.com bowflex.com roguefitness.com titleist.com callawaygolf.com taylormadegolf.com fender.com gibson.com
sweetwater.com guitarcenter.com lego.com hasbro.com mattel.com melissaanddoug.com graco.com chicco.com uppababy.com
nuna.eu britax.com carters.com thehonestcompany.com honest.com olaplex.com drunkelephant.com tatcha.com fentybeauty.com
rarebeauty.com kyliecosmetics.com hims.com forhims.com harrys.com dollarshaveclub.com native.com farmersdog.com
thefarmersdog.com barkbox.com bark.co petco.com petsmart.com ollie.com omahasteaks.com harryanddavid.com 1800flowers.com
shutterfly.com minted.com bluebottlecoffee.com nespresso.com keurig.com article.com burrow.com wayfair.com westelm.com
cb2.com rh.com roomandboard.com ruggable.com parachutehome.com brooklinen.com bollandbranch.com cozyearth.com
quince.com shein.com fashionnova.com princesspolly.com revolve.com aritzia.com madewell.com jcrew.com levi.com carhartt.com
duluthtrading.com llbean.com filson.com pendleton-usa.com redwingshoes.com wolverine.com drmartens.com birkenstock.com
crocs.com hoka.com on.com brooksrunning.com nobullproject.com aloyoga.com fabletics.com savagex.com thirdlove.com
spanx.com skullcandy.com popsockets.com otterbox.com spigen.com nomadgoods.com hydroflask.com stanley1913.com
owalalife.com simplehuman.com casper.com helixsleep.com nectarsleep.com dreamcloudsleep.com avocadogreenmattress.com
blueland.com grove.co drsquatch.com manscaped.com ridge.com olipop.com drinkpoppi.com liquiddeath.com athleticbrewing.com
magicspoon.com butcherbox.com hellofresh.com dailyharvest.com tradecoffee.com atlascoffeeclub.com sakara.com
kendrascott.com alexandani.com pandora.net davidyurman.com shinola.com tissotwatches.com ray-ban.com oakley.com
zennioptical.com eyebuydirect.com goodr.com knockaround.com blenderseyewear.com madeincookware.com carawayhome.com
ourplace.com fromourplace.com greatjonesgoods.com snowehome.com havenly.com interiordefine.com lovesac.com joybird.com
maidenhome.com sundaycitizen.co thuma.co saatchiart.com society6.com framebridge.com lovevery.com kiwico.com tonies.com
nugget comfort.com nuggetcomfort.com dockatot.com snoo.com happiestbaby.com owletcare.com nanit.com hatch.co babylist.com
wildone.com fi.com tryfi.com whistle.com petlibro.com litter-robot.com litterrobot.com furbo.com embarkvet.com
basepaws.com chomps.com graza.co flybyjing.com momofuku.com levain.com milkbarstore.com sugarfina.com
""".split())

# analyst screen by brand name (same purpose as TOO_LARGE, for rows where the domain is less obvious)
LARGE_NAMES = {"echelon", "aventon", "dooney & bourke", "huk", "lucchese", "greenpan", "case-mate", "hestan culinary",
               "selkirk", "simon pearce", "rails", "jenni kayne", "vegamour", "tushy", "plunge", "higherdose", "born primitive",
               "free fly apparel", "decked", "rumpl", "topo designs", "nomatic", "effy", "mac duggal", "vessi", "newair"}
# analyst judgment: overseas-headquartered cross-border sellers (US storefront, but slower/harder to reach a decision-maker)
OVERSEAS_NAMES = {"macfox", "hiboy", "meepo", "mokwheel", "bougerv", "beatbot", "eureka ergonomic", "fanttik", "setpower",
                  "puckipuppy", "kemimoto", "omtech", "awol vision", "speediance", "plaud", "jovs", "sofary lighting",
                  "cocomelody", "eunorau", "ariel rider", "desky", "alohas", "bon charge", "arabella hair", "diamondrensu",
                  "motiongrey", "kiara sky", "wonderfold", "actionheat", "white duck outdoors", "newport vessels"}

FIELDS = """rank prospect_id company website root_domain niche/category subcategory business_model
headquarters_or_market why_it_fits money_signal_1 money_signal_2 additional_money_signals
willingness_to_spend_signal_1 willingness_to_spend_signal_2 additional_spending_signals
product_price_or_aov_signal aov_signal_source_url revenue_funding_or_scale_signal
revenue_funding_or_scale_source_url growth_investment_evidence growth_investment_source_urls
review_or_distribution_signal team_or_hiring_signal likely_decision_maker_name likely_decision_maker_title
decision_maker_source_url public_contact_route contact_url public_business_email linkedin_url instagram_url
chatgpt_opportunity_hypothesis personalization_observation eligibility_confidence ability_to_pay_score_1_to_25
willingness_to_spend_score_1_to_25 chatgpt_fit_score_1_to_25 reachability_and_speed_score_1_to_25
overall_score_1_to_100 tier evidence_confidence source_urls research_date status next_action
last_contacted_date notes""".split()

GENERIC_EMAIL = re.compile(r"^(hello|hi|hey|info|support|help|care|contact|team|service|customerservice|"
                           r"customercare|cs|sales|orders?|press|pr|media|partnerships?|partners?|wholesale|trade|"
                           r"affiliates?|influencers?|collabs?|marketing|social|concierge|shop|store|questions|ask|"
                           r"general|admin|office|studio|returns|feedback|love|happy|community|b2b|design|stylist|"
                           r"service|talk|say|yo|howdy|aloha|bonjour|ciao|connect|inquir\w+|enquir\w+)\b")


NAME2CODE = {v.lower(): k for k, v in CAT.items()}
KEYS = [("furnitur", "01"), ("decor", "01"), ("sleep", "02"), ("bedding", "02"), ("bath", "02"), ("kitchen", "03"),
        ("cookware", "03"), ("outdoor", "04"), ("fitness", "05"), ("sport", "05"), ("beauty", "06"), ("personal care", "06"),
        ("men's", "07"), ("mens", "07"), ("women", "08"), ("jewel", "09"), ("watch", "09"), ("bag", "09"), ("eyewear", "09"),
        ("baby", "10"), ("kid", "10"), ("pet", "11"), ("electronic", "12"), ("office", "12"), ("home improvement", "13"),
        ("garden", "13"), ("auto", "14"), ("hobby", "14"), ("food", "15"), ("beverage", "15"), ("gift", "15")]


def cat_code(c):
    code = c["file"][:2]
    if code in CAT and int(code) <= 15:
        return code
    name = (c.get("category") or "").strip().lower()
    if name in NAME2CODE:
        return NAME2CODE[name]
    for key, k in KEYS:
        if key in name:
            return k
    return "13"


def money(v):
    return f"${v:,.0f}"


def evaluate(c, r, ov):
    """Return (row dict or None, reject_reason)."""
    d = c["root_domain"]
    code = cat_code(c)
    if not r:
        return None, "not yet checked"
    if not r.get("ok"):
        st = r.get("home_status")
        if st in (403, 429, 202, 503):
            return None, "site blocked automated check (403/429); not bypassed, so unverifiable"
        return None, "site unreachable, dead domain or error page"
    if d in TOO_LARGE or (r.get("redirected_domain") or "") in TOO_LARGE or c["company"].strip().lower() in LARGE_NAMES:
        return None, "too large, public or conglomerate-owned for a founding pilot (analyst screen)"
    rd = r.get("redirected_domain") or ""
    if rd and rd.split(".")[0] not in d and d.split(".")[0] not in rd:
        return None, "domain redirects to a different site (possible acquisition, rebrand or parked domain)"
    blurb = ((r.get("title") or "") + " " + (r.get("description") or "")).lower()
    if re.search(r"domain (is )?for sale|coming soon|opening soon|password|closed|page not found|access denied|just a moment", blurb):
        return None, "store closed, parked, password-protected or challenge page"
    toks = [t for t in re.findall(r"[a-z0-9]+", c["company"].lower()) if len(t) >= 3 and t not in ("the", "and", "company", "co", "inc", "llc", "brand", "home", "shop")]
    hay = re.sub(r"[^a-z0-9]", "", blurb + d + rd)
    if toks and not any(t in hay for t in toks) and not ov:
        return None, "live site does not clearly match the named brand (possible wrong or re-used domain)"
    for reason, pat in RESTRICTED:
        if re.search(pat, blurb):
            if code == "11" and reason.startswith("supplements"):
                continue  # pet brands screened separately by analyst note
            return None, f"restricted or uncertain ChatGPT Ads category ({reason})"
    cur = r.get("currency") or ""
    if cur and cur != "USD":
        return None, f"storefront served in {cur} to a US visitor; not a US-first store"
    tech, soc = r.get("tech", {}), r.get("socials", {})
    junk = re.compile(r"\{\{|%7B%7B|apps\.shopify\.com|//(www\.)?shopify\.com|facebook\.com|instagram\.com|google\.com")
    links = {k: v for k, v in r.get("links", {}).items() if not junk.search(v)}
    if r.get("contact_url") and junk.search(r["contact_url"]):
        r["contact_url"] = ""
    shop = r.get("is_shopify")
    home = r.get("home_url") or f"https://{d}/"
    pm, px, pc = r.get("price_median"), r.get("price_max"), r.get("price_count", 0)
    subs = tech.get("subs", [])
    bnpl = tech.get("bnpl", [])
    note = (c.get("signal_note") or "").strip()
    src = (c.get("source_url") or "").strip()
    ext_ok = bool(note) and src.startswith("http") and re.search(
        r"rais|series [a-d]|seed|fund|acqui|revenue|\$\d|inc\.? 5000|case study|client|shark tank|retail|stores", note, re.I)

    # ---------- AOV gate
    if pm is None:
        if not bnpl:
            return None, "no prices shown on homepage and no financing signal; order value unverifiable"
        price_sig = f"Prices not listed on homepage; offers {', '.join(bnpl)} pay-over-time (suggests higher-ticket orders). ESTIMATE, low confidence"
        price_tier = 3
    else:
        if not ((pm >= 60) or (px >= 150 and pm >= 35) or (subs and pm >= 25)):
            return None, "listed prices too low to support paid acquisition (median under $60, no subscription)"
        price_sig = (f"ESTIMATE from {pc} prices listed on homepage: median {money(pm)}, "
                     f"range {money(r['price_min'])} to {money(px)}")
        price_tier = 8 if pm >= 300 else 7 if pm >= 150 else 6 if pm >= 100 else 5 if pm >= 75 else 4 if pm >= 60 else 3

    # ---------- money signals (independent)
    ms = []
    if pm is not None and (pm >= 75 or px >= 200):
        ms.append(("price", f"Price point supports paid acquisition: median listed price {money(pm)}, top listed {money(px)} (homepage, estimate)"))
    if r.get("volume_max", 0) >= 1000:
        ms.append(("volume", f"Site states \"{r['volume_claims'][0]}\" (self-reported on homepage)"))
    if "store_locator_link" in links:
        ms.append(("retail", f"Retail or showroom presence: store/stockist page linked ({links['store_locator_link']})"))
    if "wholesale_link" in links:
        ms.append(("wholesale", f"Wholesale, trade or corporate sales program linked ({links['wholesale_link']})"))
    if "careers_link" in links:
        ms.append(("team", f"Careers / hiring page linked from homepage ({links['careers_link']})"))
    if subs:
        ms.append(("subs", f"Subscription revenue infrastructure: {', '.join(subs)} detected on homepage"))
    if tech.get("xborder"):
        ms.append(("xborder", "Cross-border selling infrastructure (Global-e / Flow) detected"))
    if ext_ok:
        ms.append(("external", f"{note} (source: {src}; carried from candidate sourcing, verify before citing)"))
    if ov.get("money"):
        ms.insert(0, ("research", ov["money"]))
    weak_m = []
    if "press_link" in links:
        weak_m.append(f"Press page linked ({links['press_link']})")
    if bnpl and pm is not None:
        weak_m.append(f"Pay-over-time offered: {', '.join(bnpl)}")
    if len(ms) < 2:
        return None, "fewer than two independent money signals"

    # ---------- willingness-to-spend signals (independent groups)
    ws = []
    ads = tech.get("ads", [])
    if ads:
        ws.append(("ads", f"Ad-platform conversion tags installed: {', '.join(ads)} (homepage source; shows ad tracking is set up, not live spend level)"))
    if tech.get("tvpod"):
        ws.append(("tvpod", f"TV / podcast ad measurement: {', '.join(tech['tvpod'])}"))
    if tech.get("attribution"):
        ws.append(("attribution", f"Paid attribution / marketing analytics: {', '.join(tech['attribution'])}"))
    aff = list(tech.get("affiliate", []))
    if aff or "affiliate_link" in links or "referral_link" in links:
        bits = []
        if aff:
            bits.append(", ".join(aff))
        if "affiliate_link" in links:
            bits.append(f"affiliate/ambassador page {links['affiliate_link']}")
        if "referral_link" in links:
            bits.append(f"referral offer {links['referral_link']}")
        ws.append(("affiliate", "Affiliate / creator / referral program: " + "; ".join(bits)))
    if tech.get("emailsms"):
        ws.append(("emailsms", f"Paid email/SMS platform: {', '.join(tech['emailsms'])}"))
    rl = tech.get("reviews", []) + tech.get("loyalty", [])
    if rl or "rewards_link" in links:
        ws.append(("reviews", "Reviews / loyalty tooling: " + (", ".join(rl) if rl else f"rewards page {links.get('rewards_link')}")))
    if tech.get("cro"):
        ws.append(("cro", f"Conversion / personalization tools: {', '.join(tech['cro'])}"))
    if ov.get("spend"):
        ws.insert(0, ("research", ov["spend"]))
    acq = [w for w in ws if w[0] in ("ads", "tvpod", "attribution", "affiliate", "research")]
    if len(ws) < 2:
        return None, "fewer than two independent willingness-to-spend signals"
    if not acq:
        return None, "no acquisition-specific spend signal (only retention tooling)"
    ws.sort(key=lambda w: 0 if w[0] in ("research", "ads", "tvpod", "attribution", "affiliate") else 1)

    # ---------- contact
    emails = [e for e in r.get("emails", []) if GENERIC_EMAIL.match(e.split("@")[0])]
    contact_url = r.get("contact_url") or links.get("contact_link") or ""
    if not contact_url and not emails and not soc.get("instagram"):
        return None, "no public contact route found"

    # ---------- scores
    stack_n = sum(len(v) for k, v in tech.items() if k not in ("bnpl",))
    pay = price_tier + min(9, 3 * len([m for m in ms if m[0] not in ("research", "external")])) + (3 if (ov.get("money") or ext_ok) else 0) + (5 if stack_n >= 12 else 4 if stack_n >= 9 else 3 if stack_n >= 6 else 2 if stack_n >= 3 else 1)
    pay = min(25, pay)
    will = (min(8, 2 * len(ads)) + (4 if tech.get("attribution") else 0) + (4 if any(w[0] == "affiliate" for w in ws) else 0)
            + (2 if tech.get("emailsms") else 0) + (2 if rl else 0) + (1 if tech.get("cro") else 0)
            + (2 if tech.get("tvpod") else 0) + (3 if ov.get("spend") else 0))
    will = min(25, max(will, 6))
    fit = ((9 if shop else 3) + (3 if cur == "USD" else 1) + RESEARCH[code]
           + (5 if (pm or 0) >= 150 else 4 if (pm or 0) >= 75 else 2)
           + (1 if "faq_link" in links else 0) + (1 if "quiz_link" in links else 0)
           + (1 if (r.get("policy_snippet") or r.get("warranty_snippet")) else 0))
    fit = min(25, fit)
    enterprise = bool(tech.get("xborder")) or stack_n >= 16 or r.get("volume_max", 0) >= 100000
    reach = (4 + (5 if contact_url else 0) + (4 if emails else 0) + (2 if soc.get("instagram") else 0)
             + (1 if soc.get("linkedin") else 0) + (2 if "about_link" in links else 0)
             + (0 if enterprise else 3) + (2 if ov.get("dm_name") else 0))
    if "careers_link" in links and "store_locator_link" in links and enterprise:
        reach -= 3  # looks like a larger organisation: slower decisions
    overseas = c["company"].strip().lower() in OVERSEAS_NAMES
    if overseas:
        reach -= 6
    reach += {5: 3, 4: 1, 3: 0, 2: -4, 1: -8}.get(ov.get("priority"), 0)  # hand-vetting verdict on reachability
    reach = max(5, min(25, reach))
    total = pay + will + fit + reach
    if total < 50:
        return None, "overall score below 50"
    tier = "A" if total >= 80 else "B" if total >= 65 else "C"

    elig = "high" if (shop and cur == "USD" and code not in ("11", "06", "15")) else "medium" if shop else "low"
    if re.search(r"\b(knife|knives|blade|hunting|pet supplement|wellness|cbd)\b", blurb):
        elig = "low" if elig != "high" else "medium"
    conf = ("high" if (len(ms) >= 3 and len(ws) >= 3 and pm is not None and shop and pc >= 6)
            else "low" if (pm is None or not cur) else "medium")

    route = " + ".join(x for x in ["contact page" if contact_url else "", "published business email" if emails else "",
                                   "Instagram" if soc.get("instagram") else ""] if x)
    subcat = (c.get("subcategory") or c.get("category") or "").strip()[:80]
    q = QUESTIONS[code]
    hyp = (f"HYPOTHESIS: shoppers ask ChatGPT about {q} before buying {subcat or CAT[code].lower()}; "
           f"a Business Agent fed by the catalog and policies could answer those, and a Sponsored Agent test could "
           f"reach in-market questions. Not checked against the brand's actual ChatGPT presence.")
    obs = []
    if r.get("policy_snippet"):
        obs.append(f"homepage mentions \"{r['policy_snippet']}\"")
    if r.get("warranty_snippet"):
        obs.append(f"homepage mentions \"{r['warranty_snippet']}\"")
    if r.get("volume_claims"):
        obs.append(f"homepage states \"{r['volume_claims'][0]}\"")
    if r.get("free_ship_threshold"):
        obs.append(f"free shipping threshold ${r['free_ship_threshold']}")
    if "quiz_link" in links:
        obs.append(f"has a quiz / finder / guide page ({links['quiz_link']})")
    if not obs and r.get("description"):
        obs.append("site describes itself as: \"" + r["description"][:160] + "\"")
    srcs = [home] + [u for u in (contact_url, src if src.startswith("http") else "") if u] + ov.get("sources", [])
    why = (f"{'Shopify' if shop else 'Non-Shopify'} {CAT[code].lower()} brand; {len(ms)} money signals and "
           f"{len(ws)} growth-spend signals observed on its own site; "
           f"{'considered purchase at ' + money(pm) + ' median listed price' if pm else 'higher-ticket (financing offered)'}.")
    row = dict.fromkeys(FIELDS, "")
    row.update({
        "company": ov.get("company") or c["company"].strip(), "website": home, "root_domain": d,
        "niche/category": CAT[code], "subcategory": subcat,
        "business_model": ("DTC ecommerce" + (" + subscription" if subs else "") + (" + retail/wholesale" if ("store_locator_link" in links or "wholesale_link" in links) else "")),
        "headquarters_or_market": ov.get("hq") or ("US market (USD storefront); HQ not researched" if cur == "USD" else "US-facing; currency not confirmed"),
        "why_it_fits": why,
        "money_signal_1": ms[0][1], "money_signal_2": ms[1][1],
        "additional_money_signals": " | ".join([m[1] for m in ms[2:]] + weak_m),
        "willingness_to_spend_signal_1": ws[0][1], "willingness_to_spend_signal_2": ws[1][1],
        "additional_spending_signals": " | ".join(w[1] for w in ws[2:]),
        "product_price_or_aov_signal": price_sig, "aov_signal_source_url": home,
        "revenue_funding_or_scale_signal": ov.get("scale") or (note if ext_ok else (ms[1][1] if ms[0][0] == "price" else ms[0][1])),
        "revenue_funding_or_scale_source_url": ov.get("scale_url") or (src if ext_ok else home),
        "growth_investment_evidence": "; ".join(w[1].split(" (")[0] for w in ws[:4]),
        "growth_investment_source_urls": " ".join(dict.fromkeys([home] + [links[k] for k in ("affiliate_link", "referral_link") if k in links] + ov.get("sources", []))),
        "review_or_distribution_signal": "; ".join(x for x in [
            (f"site states {r['volume_claims'][0]}" if r.get("volume_claims") else ""),
            ("store/stockist page" if "store_locator_link" in links else ""),
            ("wholesale/trade program" if "wholesale_link" in links else "")] if x) or "not observed on homepage",
        "team_or_hiring_signal": ov.get("team") or (f"careers page: {links['careers_link']}" if "careers_link" in links else "not observed"),
        "likely_decision_maker_name": ov.get("dm_name") or "unknown",
        "likely_decision_maker_title": ov.get("dm_title") or "unknown",
        "decision_maker_source_url": ov.get("dm_url") or "",
        "public_contact_route": route, "contact_url": contact_url,
        "public_business_email": emails[0] if emails else "",
        "linkedin_url": ov.get("linkedin") or soc.get("linkedin", ""), "instagram_url": soc.get("instagram", ""),
        "chatgpt_opportunity_hypothesis": ov.get("hypothesis") or hyp,
        "personalization_observation": ov.get("observation") or "; ".join(obs)[:400] or "none recorded by the automated check; read the site before writing",
        "eligibility_confidence": elig,
        "ability_to_pay_score_1_to_25": pay, "willingness_to_spend_score_1_to_25": will,
        "chatgpt_fit_score_1_to_25": fit, "reachability_and_speed_score_1_to_25": reach,
        "overall_score_1_to_100": total, "tier": tier, "evidence_confidence": ov.get("confidence") or conf,
        "source_urls": " ".join(dict.fromkeys(srcs)), "research_date": r.get("checked", ""),
        "status": "not contacted", "next_action": "", "last_contacted_date": "",
        "notes": ov.get("notes") or ("Automated public-page check only; decision-maker, ownership and revenue not researched. "
                                     "Eligibility for Business Agent / ChatGPT Ads not confirmed.") + (" Analyst judgment: likely overseas-headquartered cross-border seller; verify before outreach." if overseas else ""),
    })
    return row, ""


def main():
    cand_path, cache, out = sys.argv[1:4]
    overrides = json.load(open(sys.argv[4])) if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else {}
    os.makedirs(os.path.join(out, "batches"), exist_ok=True)
    cands = list(csv.DictReader(open(cand_path, encoding="utf-8", errors="replace")))
    seen_dom, seen_name = set(), set()
    qualified, rejects, order = [], collections.Counter(), []
    dup = 0
    per_batch_log, batch_rej, batch_dup, batch_rows, batch_cats, batch_srcs = [], collections.Counter(), 0, [], collections.Counter(), collections.Counter()
    bn = 0
    for c in cands:
        d = c["root_domain"]
        name = re.sub(r"[^a-z0-9]", "", c["company"].lower())
        p = os.path.join(cache, d + ".json")
        r = json.load(open(p)) if os.path.exists(p) else None
        eff = (r or {}).get("redirected_domain") or d
        if d in seen_dom or eff in seen_dom or (name and name in seen_name):
            dup += 1; batch_dup += 1
            continue
        row, why = evaluate(c, r, overrides.get(d, {}))
        if not row:
            rejects[why] += 1; batch_rej[why] += 1
            continue
        if overrides.get(d, {}).get("exclude"):
            rejects["manual review: " + overrides[d]["exclude"]] += 1; batch_rej["manual review exclusion"] += 1
            continue
        seen_dom.update({d, eff}); seen_name.add(name)
        qualified.append(row); batch_rows.append(row)
        batch_cats[row["niche/category"]] += 1
        batch_srcs["analyst-knowledge + live site check" if not c.get("source_url", "").startswith("http") else re.sub(r"^https?://(www\.)?([^/]+).*", r"\2", c["source_url"])] += 1
        if len(batch_rows) == 100:
            bn += 1
            per_batch_log.append((bn, batch_rows, dict(batch_cats), dict(batch_srcs), dict(batch_rej), batch_dup))
            batch_rows, batch_cats, batch_srcs, batch_rej, batch_dup = [], collections.Counter(), collections.Counter(), collections.Counter(), 0
    if batch_rows:
        bn += 1
        per_batch_log.append((bn, batch_rows, dict(batch_cats), dict(batch_srcs), dict(batch_rej), batch_dup))

    qualified.sort(key=lambda x: (-x["overall_score_1_to_100"], -x["willingness_to_spend_score_1_to_25"], x["root_domain"]))
    overflow = qualified[TARGET:]
    final = qualified[:TARGET]
    for i, row in enumerate(final, 1):
        row["rank"] = i
        row["prospect_id"] = "P" + str(i).zfill(4)
        row["next_action"] = ("Research decision-maker, build audit, send first touch" if row["tier"] == "A" else
                              "Hold until Tier A is worked" if row["tier"] == "B" else "Hold; contact only if higher tiers convert")

    def dump(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader(); w.writerows(rows)

    dump(os.path.join(out, "prospects-2000.csv"), final)
    dump(os.path.join(out, "tier-a.csv"), [x for x in final if x["tier"] == "A"])
    dump(os.path.join(out, "top-100.csv"), final[:100])
    ids = {x["root_domain"]: x for x in final}
    for n, rows, *_ in per_batch_log:
        dump(os.path.join(out, "batches", f"batch-{n:02d}.csv"), rows)
    stats = {
        "candidates": len(cands), "checked": sum(1 for c in cands if os.path.exists(os.path.join(cache, c["root_domain"] + ".json"))),
        "duplicates": dup, "qualified_total": len(qualified), "final": len(final), "overflow": len(overflow),
        "rejects": rejects.most_common(), "tiers": collections.Counter(x["tier"] for x in final),
        "batches": [(n, len(rows), cats, srcs, rej, dp) for n, rows, cats, srcs, rej, dp in per_batch_log],
    }
    json.dump(stats, open(os.path.join(out, "_build_stats.json"), "w"), indent=1, default=str)
    print(json.dumps({k: stats[k] for k in ("candidates", "checked", "duplicates", "qualified_total", "final", "overflow")}))
    print(dict(stats["tiers"]))
    for why, n in rejects.most_common():
        print(f"  {n:5d}  {why}")


if __name__ == "__main__":
    main()
