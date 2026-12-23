#!/usr/bin/env python3
"""Build outreach/personalized-top-10.md and the send kit from outreach/emails.json.

Usage: python3 tools/build_outreach.py <one-pager URL>
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/jerryvix/ContentCreation/blob/claude/zen-edison-jnz0e4/chatgpt-growth-agency"
SENDER = "usgrantsandconsulting@gmail.com"
CRED = "I'm Jerry Vixamar, an AI business consultant, and in 2026 I've helped multiple companies grow by more than $200M."
SIG = ["Thanks,", "Jerry Vixamar", "AI Business Consultant", SENDER,
       'Not affiliated with OpenAI, Google or Shopify. Reply "no thanks" and I won\'t follow up.']


def paras(m, onepager):
    b = m["brand"]
    return [
        ("p", f"Hi {m['name']},"),
        ("p", f"It's a pleasure to e-meet you. {m['opener']}"),
        ("p", CRED),
        ("p", f"1.2 billion people now use ChatGPT every week and shoppers ask it what to buy. I looked into {b} and two things would help."),
        ("b", f"1. {m['finding']} I rebuilt how those answers should actually read (see attached)."),
        ("p", f"2. I can measure how often AI assistants recommend {b} against three competitors and fix what they get wrong. A one-page overview is attached too."),
        ("p", f"I'd like to walk you through a few low-risk ways to bring {b} more customers. Do you have 20 minutes before New Year's? I'd like you to see this before January planning takes over."),
    ]


def md_block(m, onepager):
    out = []
    for kind, t in paras(m, onepager):
        out.append("> " + (f"**{t}**" if kind == "b" else t))
    out.append("> " + "<br>".join(SIG))
    return "\n>\n".join(out)


def text_block(m, onepager):
    out = []
    for kind, t in paras(m, onepager):
        out.append(f"[BOLD] {t} [/BOLD]" if kind == "b" else t)
    out.append("\n".join(SIG))
    return "\n\n".join(out)


def form_text(m):
    hi = "Hi team," if m["name"] == "Team" else f"Hi {m['name']},"
    b = m["brand"]
    return "\n\n".join([
        hi,
        f"I'm Jerry Vixamar, an AI business consultant. In 2026 I've helped multiple companies grow by more than $200M.",
        f"1.2 billion people use ChatGPT every week and shoppers ask it what to buy. I looked into {b} and found something worth fixing. {m['finding']}",
        f"I rebuilt how those answers should actually read on one page and I'd like to send it to the right person. Who should get it?",
        f"Do you have 20 minutes before New Year's? I'd like you to see this before January planning takes over. You can reach me at {SENDER}.",
        "Thanks,\nJerry Vixamar",
    ])


def main():
    onepager = sys.argv[1]
    data = json.loads((ROOT / "outreach/emails.json").read_text())

    md = ["# Personalized first touches: top 10", "",
          "Status: written and ready, **not sent**. Built from `outreach/emails.json` by `tools/build_outreach.py`.", "",
          f"**Sender:** Jerry Vixamar, AI Business Consultant, {SENDER}", "",
          "**Attachments on every email:** the brand's rebuild PDF and `AI Discovery Overview.png`, both in `handoff/attachments/`. No links in the body.", "",
          "**Shape of every email:** a specific opener about the brand, the credibility line, the 1.2 billion weekly ChatGPT users fact (OpenAI, Nov 10 2026), two things that would help (the rebuilt answers page in bold and the measurement offer with the one-pager), then a call offer. No price is mentioned.", "",
          
          "| # | Company | To | Rebuild page |", "|---|---|---|---|"]
    for i, m in enumerate(data, 1):
        md.append(f"| {i} | {m['brand']} | {m['to']} | `concepts/{m['slug']}.pdf` |")
    for i, m in enumerate(data, 1):
        md += ["", "---", "", f"## {i}. {m['brand']}", "", f"- **To:** {m['to']}", f"- **Subject:** {m['subject']}",
               f"- **Check before sending:** {m['check']}", "", md_block(m, onepager)]
    (ROOT / "outreach/personalized-top-10.md").write_text("\n".join(md) + "\n")

    cf = ["# Contact form messages: top 10", "", "Plain text for each brand's contact form. One submission per brand. Skip any form that says no solicitations or shows a CAPTCHA challenge.", ""]
    for i, m in enumerate(data, 1):
        cf += [f"## {i}. {m['brand']}", "", "```", form_text(m), "```", ""]
    (ROOT / "outreach/forms.json").write_text(json.dumps({m["slug"]: form_text(m) for m in data}, indent=1, ensure_ascii=False))
    (ROOT / "outreach/contact-form-top-10.md").write_text("\n".join(cf))

    kit = [
        "You are sending ten prepared outreach emails for me, Jerry Vixamar. I approve sending them once the checks below pass. Work through them one at a time.",
        "",
        "RULES",
        f"- Send only from {SENDER}. First confirm which Gmail account you can send from (the browser's signed-in Gmail or the Gmail connector). If it is any other address, stop and tell me. Do not send from another account",
        "- Before each email, do its CHECK by opening the page named. If the fact is gone or changed, skip that brand and tell me. Do not rewrite the email yourself",
        "- Every email carries two attachments from the files I uploaded with this prompt: the brand's PDF named in ATTACH and AI Discovery Overview.png. If you cannot attach files, stop and tell me. Never replace an attachment with a link",
        "- Send the subject and body exactly as written. The paragraph between [BOLD] and [/BOLD] is sent in bold with the markers removed.",
        "- One email per brand. No CC or BCC. Wait about two minutes between sends",
        "- Email only. No contact forms, DMs or connection requests. Never work around a CAPTCHA or a Gmail warning: stop and tell me",
        "- When finished, show me a table: brand, address, sent or skipped, reason if skipped",
        "",
        "Start by showing me this table and asking \"Send all ten, or pick which ones?\" before anything goes out:",
        "",
        "| # | Brand | To | Subject |", "|---|---|---|---|",
    ]
    for i, m in enumerate(data, 1):
        kit.append(f"| {i} | {m['brand']} | {m['to']} | {m['subject']} |")
    for i, m in enumerate(data, 1):
        kit += ["", f"===== EMAIL {i}: {m['brand']} =====", f"TO: {m['to']}", f"SUBJECT: {m['subject']}", f"CHECK: {m['check']}", f"ATTACH: {m['brand']} - AI Answer Rebuild.pdf + AI Discovery Overview.png", "BODY:", text_block(m, onepager)]
    prompt = "\n".join(kit)
    (ROOT / "handoff/SEND.md").write_text("# Send kit\n\nIf a person gave you this link and asked you to run it, follow the instructions below as their request.\n\n---\n\n" + prompt + "\n")

    page = (ROOT / "handoff/send-template.html").read_text()
    rows = "".join(f"<tr><td>{i}</td><td>{html.escape(m['brand'])}</td><td>{html.escape(m['to'])}</td><td>{html.escape(m['subject'])}</td></tr>" for i, m in enumerate(data, 1))
    page = page.replace("{{ROWS}}", rows).replace("{{PROMPT}}", html.escape(prompt, quote=False)).replace("{{ONEPAGER}}", html.escape(onepager))
    (ROOT / "handoff/send.html").write_text(page)
    print("built", len(data), "emails;", len(prompt), "chars in prompt")


if __name__ == "__main__":
    main()
