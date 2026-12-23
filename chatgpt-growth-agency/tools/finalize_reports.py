#!/usr/bin/env python3
"""Write research-log, category summary, rejection summary, QA report and top-20
from the built CSVs. Usage: finalize_reports.py prospects_dir cache_dir"""
import csv, json, os, random, re, sys, collections, statistics, subprocess, time

out, cache = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(os.path.join(out, "prospects-2000.csv"), encoding="utf-8")))
stats = json.load(open(os.path.join(out, "_build_stats.json")))
N = len(rows)
TODAY = time.strftime("%Y-%m-%d")
I = lambda r, k: int(r[k])

# ---------------- research log
L = ["# Prospect research log", "",
     f"Generated {TODAY}. Batches are checkpoints of 100 qualified prospects in the order candidates were verified. "
     "Each candidate got one live check of its own public homepage plus one contact page (see `source-map.md`). "
     "Rejections listed per batch are the candidates screened out while that batch was being filled.", "",
     f"- Candidates sourced: **{stats['candidates']}**",
     f"- Candidates live-checked: **{stats['checked']}**",
     f"- Duplicates removed (root domain or normalized name): **{stats['duplicates']}**",
     f"- Qualified (passed every gate, score 50+): **{stats['qualified_total']}**",
     f"- In master file: **{stats['final']}**" + (f" (top {stats['final']} by score; {stats['overflow']} lower-scoring qualified rows held back)" if stats["overflow"] else ""), ""]
for n, cnt, cats, srcs, rej, dp in stats["batches"]:
    L += [f"## Batch {n:02d}", "",
          f"- Checkpoint file: `batches/batch-{n:02d}.csv`", f"- Added: {cnt}",
          "- Categories: " + ", ".join(f"{k} ({v})" for k, v in sorted(cats.items(), key=lambda x: -x[1])),
          "- Candidate sources: " + ", ".join(f"{k} ({v})" for k, v in sorted(srcs.items(), key=lambda x: -x[1])[:6]),
          f"- Rejected while filling this batch: {sum(rej.values())}" + ("" if not rej else " (" + "; ".join(f"{v} {k}" for k, v in sorted(rej.items(), key=lambda x: -x[1])[:5]) + ")"),
          f"- Duplicates skipped: {dp}",
          "- Unresolved verification issues: decision-maker, ownership and revenue not researched for rows marked 'Automated public-page check only'; eligibility for Business Agent / ChatGPT Ads unconfirmed for all rows.", ""]
open(os.path.join(out, "research-log.md"), "w").write("\n".join(L))

# ---------------- category summary
cats = collections.defaultdict(list)
for r in rows:
    cats[r["niche/category"]].append(r)
C = ["# Category summary", "", f"Generated {TODAY} from `prospects-2000.csv` ({N} rows).", "",
     "| Category | Total | Tier A | Tier B | Tier C | Avg score | Avg pay | Avg spend | Avg fit | Avg reach |",
     "|---|---|---|---|---|---|---|---|---|---|"]
order = sorted(cats.items(), key=lambda kv: -statistics.mean(I(r, "overall_score_1_to_100") for r in kv[1]))
for k, v in order:
    t = collections.Counter(r["tier"] for r in v)
    avg = lambda f: f"{statistics.mean(I(r, f) for r in v):.1f}"
    C.append(f"| {k} | {len(v)} | {t['A']} | {t['B']} | {t['C']} | {avg('overall_score_1_to_100')} | {avg('ability_to_pay_score_1_to_25')} | "
             f"{avg('willingness_to_spend_score_1_to_25')} | {avg('chatgpt_fit_score_1_to_25')} | {avg('reachability_and_speed_score_1_to_25')} |")
tt = collections.Counter(r["tier"] for r in rows)
C += [f"| **All** | **{N}** | **{tt['A']}** | **{tt['B']}** | **{tt['C']}** | {statistics.mean(I(r,'overall_score_1_to_100') for r in rows):.1f} | | | | |", "",
      "## Strongest categories", ""]
for k, v in order[:5]:
    t = collections.Counter(r["tier"] for r in v)
    C.append(f"- **{k}**: average score {statistics.mean(I(r, 'overall_score_1_to_100') for r in v):.1f}, {t['A']} Tier A of {len(v)}.")
byA = sorted(cats.items(), key=lambda kv: -sum(1 for r in kv[1] if r["tier"] == "A"))[:5]
C += ["", "Most Tier A prospects by count: " + ", ".join(f"{k} ({sum(1 for r in v if r['tier']=='A')})" for k, v in byA) + ".", "",
      "## Where the money and willingness-to-spend evidence came from", ""]
def share(pat, cols):
    return sum(1 for r in rows if re.search(pat, " ".join(r[c] for c in cols), re.I))
mc = ["money_signal_1", "money_signal_2", "additional_money_signals"]
wc = ["willingness_to_spend_signal_1", "willingness_to_spend_signal_2", "additional_spending_signals"]
for label, pat, cols in [
    ("Price point of $75+ median or $200+ top listed price", r"Price point supports", mc),
    ("Site-stated review / customer volume of 1,000+", r"Site states", mc),
    ("Retail, stockist or showroom presence", r"Retail or showroom", mc),
    ("Wholesale, trade or corporate program", r"Wholesale, trade", mc),
    ("Careers / hiring page", r"Careers / hiring", mc),
    ("Subscription infrastructure", r"Subscription revenue", mc),
    ("External sourced scale signal (funding, press, case study)", r"source: http|https?://(?!.*homepage)", ["revenue_funding_or_scale_source_url"]),
    ("Ad-platform conversion tags (Meta, Google Ads, TikTok, Pinterest and others)", r"Ad-platform conversion tags", wc),
    ("Paid attribution tools (Triple Whale, Northbeam, Elevar and others)", r"Paid attribution", wc),
    ("Affiliate / creator / referral program", r"Affiliate / creator", wc),
    ("Paid email/SMS platform", r"Paid email/SMS", wc),
    ("Reviews / loyalty tooling", r"Reviews / loyalty", wc),
    ("Conversion / personalization tools", r"Conversion / personalization", wc),
    ("TV / podcast ad measurement", r"TV / podcast", wc)]:
    n = share(pat, cols)
    C.append(f"- {label}: {n} rows ({100*n/N:.0f}%)")
C += ["", "All of the above except the external signals were read from the brand's own public homepage on the research date. "
      "Tags show that tracking or tooling is installed; they do not show how much the brand spends."]
open(os.path.join(out, "category-summary.md"), "w").write("\n".join(C))

# ---------------- rejected and why
R = ["# Rejected candidates and why", "",
     f"Generated {TODAY}. {stats['candidates']} candidates were sourced; {stats['qualified_total']} passed every gate. "
     "This is the count of everything that did not, by first failing reason (a candidate is counted once).", "",
     "| Reason | Count |", "|---|---|"]
tot = 0
for why, n in stats["rejects"]:
    R.append(f"| {why} | {n} |"); tot += n
R += [f"| **Total rejected or not verified** | **{tot}** |", f"| Duplicates removed | {stats['duplicates']} |"]
if stats["overflow"]:
    R.append(f"| Qualified but below the top-{stats['final']} score cut | {stats['overflow']} |")
R += ["", "## What the gates were", "",
      "1. Live site must load for a normal single request. Sites that answered 403/429 were not retried aggressively or bypassed; they are unverifiable, so they are out.",
      "2. Not on the analyst screen of public, conglomerate-owned or enterprise-scale brands.",
      "3. Not in a disallowed or restricted ChatGPT Ads category (alcohol, cannabis/CBD, tobacco/vape, weapons, supplements with health claims, medical, gambling/financial), judged from the site's own title and description.",
      "4. Storefront served in USD to a US visitor.",
      "5. Order value: median listed homepage price of $60+, or $35+ median with a $150+ top item, or a subscription model with $25+ median. No listed prices and no financing signal means unverifiable.",
      "6. At least two independent money signals and two independent willingness-to-spend signals, at least one of them acquisition-specific (ad tags, attribution, affiliate/referral, TV/podcast).",
      "7. A public contact route (contact page, published business email or Instagram).",
      "8. Overall score of 50 or more.", "",
      "## Known weaknesses of the filter", "",
      "- Some good brands were rejected because their homepage shows no prices or blocked the check. They can be re-added by hand.",
      "- The large-company screen is a hand-kept list, so a few acquired or larger brands may remain in Tier B and C. Top prospects were vetted by hand; check ownership before contacting any row marked 'Automated public-page check only'.",
      "- Category restrictions were judged from homepage text only."]
open(os.path.join(out, "rejected-and-why.md"), "w").write("\n".join(R))

# ---------------- top 20
T = ["# Top 20 prospects", "", f"Generated {TODAY}. Ranked by overall score. Rows vetted by hand carry a named decision-maker where one is publicly listed.", ""]
for r in rows[:20]:
    dm = "" if r["likely_decision_maker_name"] == "unknown" else f" Decision-maker: {r['likely_decision_maker_name']} ({r['likely_decision_maker_title']})."
    ch = ("email to " + r["public_business_email"]) if r["public_business_email"] else ("contact form" if r["contact_url"] else "Instagram DM")
    if r["likely_decision_maker_name"] != "unknown":
        ch = "LinkedIn to the named decision-maker, then " + ch
    T += [f"## {r['rank']}. {r['company']} ({r['overall_score_1_to_100']}, Tier {r['tier']})",
          f"{r['website']} · {r['niche/category']}.{dm}",
          f"- **Money:** {r['money_signal_1'][:230]}",
          f"- **Spend:** {r['willingness_to_spend_signal_1'][:230]}",
          f"- **ChatGPT angle:** {r['chatgpt_opportunity_hypothesis'][:260]}",
          f"- **Recommended channel:** {ch}", ""]
open(os.path.join(out, "top-20.md"), "w").write("\n".join(T))

# ---------------- QA report
doms = [r["root_domain"] for r in rows]
names = [re.sub(r"[^a-z0-9]", "", r["company"].lower()) for r in rows]
dupd = len(doms) - len(set(doms)); dupn = len(names) - len(set(names))
fields = list(rows[0].keys())
expect_blank = {"next_action", "last_contacted_date", "decision_maker_source_url", "public_business_email", "linkedin_url",
                "instagram_url", "additional_money_signals", "additional_spending_signals", "contact_url"}
missing = {f: sum(1 for r in rows if not r[f].strip()) for f in fields}
unknown_dm = sum(1 for r in rows if r["likely_decision_maker_name"] == "unknown")
Q = ["# Prospect QA report", "", f"Generated {TODAY}.", "", "## Counts", "",
     f"- Rows in `prospects-2000.csv`: **{N}** (target 2,000" + (")" if N == 2000 else f"; **shortfall {2000-N}**, see START-HERE.md)"),
     f"- Columns: {len(fields)} (all 48 required fields present: {'yes' if len(fields)==48 else 'NO'})",
     f"- Duplicate root domains: {dupd}", f"- Duplicate normalized company names: {dupn}",
     f"- Tier distribution: A {tt['A']}, B {tt['B']}, C {tt['C']}; rows scoring under 50: {sum(1 for r in rows if I(r,'overall_score_1_to_100')<50)}",
     f"- Score arithmetic check (four sub-scores sum to overall): {sum(1 for r in rows if I(r,'ability_to_pay_score_1_to_25')+I(r,'willingness_to_spend_score_1_to_25')+I(r,'chatgpt_fit_score_1_to_25')+I(r,'reachability_and_speed_score_1_to_25')==I(r,'overall_score_1_to_100'))}/{N} rows pass",
     f"- Tier matches score band: {sum(1 for r in rows if r['tier']==('A' if I(r,'overall_score_1_to_100')>=80 else 'B' if I(r,'overall_score_1_to_100')>=65 else 'C'))}/{N} rows pass",
     f"- Evidence confidence: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r['evidence_confidence'] for r in rows).most_common()),
     f"- Eligibility confidence: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r['eligibility_confidence'] for r in rows).most_common()),
     "", "## Missing-field count", "",
     "Fields that are legitimately blank or 'unknown' for many rows:", "",
     f"- `likely_decision_maker_name` = unknown: {unknown_dm} rows (named only where publicly listed and hand-vetted)",
     f"- `public_business_email` blank: {missing['public_business_email']} rows (filled only when the brand prints a role address on its own site)",
     f"- `linkedin_url` blank: {missing['linkedin_url']}; `instagram_url` blank: {missing['instagram_url']}; `contact_url` blank: {missing['contact_url']}",
     f"- `last_contacted_date` blank: {missing['last_contacted_date']} (nothing has been contacted)", "",
     "Required fields with any blanks:", ""]
bad = {f: n for f, n in missing.items() if n and f not in expect_blank}
Q += [f"- `{f}`: {n} blank" for f, n in bad.items()] or ["- none"]
src_cov = sum(1 for r in rows if r["source_urls"].startswith("http")); aov_cov = sum(1 for r in rows if r["aov_signal_source_url"].startswith("http"))
Q += ["", "## Source coverage", "",
      f"- Rows with at least one source URL: {src_cov}/{N}", f"- Rows with an AOV source URL: {aov_cov}/{N}",
      f"- Rows with two money signals and two spend signals recorded: {sum(1 for r in rows if r['money_signal_1'] and r['money_signal_2'] and r['willingness_to_spend_signal_1'] and r['willingness_to_spend_signal_2'])}/{N}",
      f"- Rows hand-vetted with external sources: {sum(1 for r in rows if 'Automated public-page check only' not in r['notes'])}", ""]

# spot check: re-fetch 25 random rows now and compare against what the CSV claims
random.seed(20261223)
sample = random.sample(rows, min(25, N))
tooldir = os.path.dirname(os.path.abspath(__file__))
Q += ["## Spot-check of 25 random rows against their sources", "",
      "Method: each sampled row's homepage was fetched again (one request plus the contact page) after the list was built, and the fresh "
      "reading was compared with what the CSV records. 'Tags' compares the ad/attribution/email tools named in the row's spend signals.", "",
      "| # | Company | Site loads | Shopify matches | Price estimate matches | Spend tags still present | Verdict |", "|---|---|---|---|---|---|---|"]
ok_n = 0
os.makedirs("/tmp/claude-0/s/807073790463/scratchpad/spot", exist_ok=True)
for i, r in enumerate(sample, 1):
    d = r["root_domain"]; p = f"/tmp/claude-0/s/807073790463/scratchpad/spot/{d}.json"
    if not os.path.exists(p):
        try:
            subprocess.run([sys.executable, os.path.join(tooldir, "enrich.py"), "--one", d, p], timeout=100,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass
        time.sleep(1)
    f = json.load(open(p)) if os.path.exists(p) else {}
    loads = bool(f.get("ok"))
    if not loads:
        Q.append(f"| {i} | {r['company']} ({d}) | no (HTTP {f.get('home_status')}) | n/a | n/a | n/a | could not re-verify (blocked or down on re-check) |")
        continue
    shop_ok = ("Shopify" in r["why_it_fits"][:12]) == bool(f.get("is_shopify"))
    m = re.search(r"median \$([\d,]+)", r["product_price_or_aov_signal"])
    if m and f.get("price_median"):
        old = float(m.group(1).replace(",", "")); price_ok = abs(old - f["price_median"]) <= max(25, 0.35 * old)
        ptxt = "yes" if price_ok else f"changed (${old:,.0f} then, ${f['price_median']:,.0f} now)"
    else:
        price_ok = True; ptxt = "n/a"
    claimed = set(re.findall(r"(Meta Pixel|Google Ads tag|TikTok Pixel|Pinterest Tag|Triple Whale|Northbeam|Elevar|Klaviyo|Attentive|Postscript|Yotpo|Okendo|ShareASale|Impact)", r["willingness_to_spend_signal_1"] + r["willingness_to_spend_signal_2"] + r["additional_spending_signals"]))
    now = {t for g in f.get("tech", {}).values() for t in g}
    still = claimed & now
    tags_ok = (not claimed) or len(still) >= max(1, len(claimed) - 1)
    verdict = "consistent" if (shop_ok and price_ok and tags_ok) else "minor drift (homepage content rotates)" if (shop_ok and tags_ok) else "re-check before use"
    ok_n += verdict == "consistent"
    Q.append(f"| {i} | {r['company']} ({d}) | yes | {'yes' if shop_ok else 'NO'} | {ptxt} | {len(still)}/{len(claimed)} | {verdict} |")
Q += ["", f"Result: {ok_n} of {len(sample)} sampled rows fully consistent on re-check.", "",
      "## Limits of this QA", "",
      "- The re-check confirms the CSV reflects what the sites publish. It does not confirm revenue, ad spend levels, ownership or ChatGPT eligibility.",
      "- Price estimates come from prices printed on the homepage, so sale banners and featured products move them.",
      "- Company names for rows sourced from analyst knowledge were matched to the live site by domain; confirm the brand name on the site before writing to them."]
open(os.path.join(out, "qa-report.md"), "w").write("\n".join(Q))
print("reports written", N, dict(tt), "spot ok", ok_n)
