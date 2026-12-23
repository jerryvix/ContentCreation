#!/usr/bin/env python3
"""Build one concept page per brand from concepts/concepts.json.

Writes concepts/<slug>.html, then a PDF and PNG of each with Playwright.
Usage: python3 tools/build_concepts.py
"""
import html
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "concepts"
SENDER = "Jerry Vixamar"
TITLE = "AI Business Consultant"
EMAIL = "usgrantsandconsulting@gmail.com"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;color:#16202a;background:#f4f1ea;line-height:1.5}
.page{max-width:820px;margin:0 auto;padding:44px 48px 36px;background:#fffdf8}
.tag{display:inline-block;font-size:11px;letter-spacing:.09em;text-transform:uppercase;font-weight:700;color:#7a4b12;background:#f6e7c8;padding:5px 10px;border-radius:3px}
h1{font-family:Georgia,"Times New Roman",serif;font-size:33px;line-height:1.18;margin:16px 0 10px;font-weight:700;letter-spacing:-.01em}
.sub{font-size:15px;color:#4b5763;max-width:640px}
h2{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#0f5f58;margin:30px 0 12px;font-weight:700}
.finding{border-left:4px solid #0f5f58;padding:4px 0 4px 18px}
.finding .ft{font-family:Georgia,serif;font-size:20px;line-height:1.3;font-weight:700}
.finding p{font-size:14.5px;color:#33404c;margin-top:8px}
.src{font-size:11.5px;color:#6b7783;margin-top:8px;word-break:break-all}
.chat{background:#f7f7f5;border:1px solid #e2dfd6;border-radius:12px;padding:18px 20px}
.chathead{display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:#6b7783;padding-bottom:12px;margin-bottom:14px;border-bottom:1px solid #e2dfd6}
.chathead b{color:#16202a;font-size:13px}
.q{margin:0 0 8px auto;background:#16202a;color:#fff;border-radius:14px 14px 3px 14px;padding:9px 14px;font-size:13.5px;max-width:78%;width:fit-content}
.a{margin:0 0 16px 0;background:#fff;border:1px solid #e2dfd6;border-radius:14px 14px 14px 3px;padding:11px 14px;font-size:13.5px;max-width:88%;color:#26323d}
.a:last-child{margin-bottom:0}
.a .who{display:block;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:#0f5f58;font-weight:700;margin-bottom:3px}
.cols{display:grid;grid-template-columns:1.25fr 1fr;gap:28px}
ol,ul{padding-left:19px;font-size:14px;color:#26323d}
li{margin-bottom:7px}
.foot{margin-top:30px;padding-top:16px;border-top:1px solid #e2dfd6;display:flex;justify-content:space-between;gap:24px;font-size:12px;color:#4b5763}
.foot b{color:#16202a;font-size:13.5px}
.disc{max-width:430px;font-size:11px;color:#6b7783}
.chat,.finding,.cols{break-inside:avoid}
@media(max-width:640px){.page{padding:26px 20px}.cols{grid-template-columns:1fr}h1{font-size:26px}.foot{flex-direction:column}}
"""


def e(s):
    return html.escape(str(s), quote=True)


def page(b):
    qa = "".join(
        f'<div class="q">{e(x["q"])}</div>'
        f'<div class="a"><span class="who">Rebuilt answer</span>{e(x["a"])}</div>'
        for x in b["qa"]
    )
    fixes = "".join(f"<li>{e(x)}</li>" for x in b["fixes"])
    unv = b.get("unverified") or []
    unv_html = (
        "<ul>" + "".join(f"<li>{e(x)}</li>" for x in unv) + "</ul>"
        if unv
        else '<p style="font-size:14px;color:#26323d">Nothing flagged. Every line above was read on your public pages</p>'
    )
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>AI answer rebuild for {e(b['brand'])} | by {SENDER}</title>
<style>{CSS}</style></head>
<body><div class="page">
<span class="tag">Unofficial concept, prepared by {SENDER}</span>
<h1>How AI assistants should answer shoppers about {e(b['brand'])}</h1>
<p class="sub">A one-page rebuild of {e(b['brand'])}'s key answers for {e(b['category'])}, written from its public pages. Shoppers now ask ChatGPT, Gemini and other assistants what to buy and those assistants repeat what they find. I have not yet measured what they say about {e(b['brand'])} today.</p>

<h2>What I found on your pages</h2>
<div class="finding">
<div class="ft">{e(b['finding_title'])}</div>
<p>{e(b['finding_detail'])}</p>
<div class="src">Seen at {e(b['finding_source'])}</div>
</div>

<h2>How the answers should read</h2>
<div class="chat">
<div class="chathead"><b>Shopper asking about {e(b['brand'])}</b><span>Rebuilt from your pages</span></div>
{qa}
</div>

<div class="cols">
<div><h2>What I'd fix first</h2><ol>{fixes}</ol></div>
<div><h2>To confirm with you</h2>{unv_html}</div>
</div>

<div class="foot">
<div><b>{SENDER}</b><br>{TITLE}<br>{EMAIL}</div>
<div class="disc">Written from public pages only. No {e(b['brand'])} account was accessed. This is an independent concept and has no affiliation with {e(b['brand'])}, OpenAI, Google or Shopify. Answers are illustrations and any policy, price or timing should be confirmed by the {e(b['brand'])} team before use.</div>
</div>
</div></body></html>"""


RENDER_JS = r"""
const { chromium } = require('playwright');
(async () => {
  const files = JSON.parse(process.argv[2]);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  for (const f of files) {
    await p.goto('file://' + f + '.html');
    await p.screenshot({ path: f + '.png', fullPage: true });
    await p.emulateMedia({ media: 'screen' });
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    await p.pdf({ path: f + '.pdf', width: '900px', height: (h + 2) + 'px', printBackground: true, pageRanges: '1' });
  }
  await browser.close();
})();
"""


def main():
    data = json.loads((OUT / "concepts.json").read_text())
    stems = []
    for b in data:
        (OUT / f"{b['slug']}.html").write_text(page(b))
        stems.append(str(OUT / b["slug"]))
    js = OUT / "_render.js"
    js.write_text(RENDER_JS)
    try:
        r = subprocess.run(["node", str(js), json.dumps(stems)], capture_output=True, text=True)
    finally:
        js.unlink()
    if r.returncode:
        sys.exit(r.stderr)
    print(f"built {len(stems)} concept pages")


if __name__ == "__main__":
    main()
