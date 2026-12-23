# Send queue

Status on 2026-12-23: **0 of 10 sent.** Messages and attachments are ready. Two things block the send.

## What blocks the send

| Blocker | Why | Fix |
|---|---|---|
| No access to usgrantsandconsulting@gmail.com | The Gmail connector in the Claude session is signed in to Jerry's personal Gmail and no browser was attached to the cloud session | Reconnect the Gmail connector with usgrantsandconsulting@gmail.com, or run the send from the Claude desktop app or Claude in Chrome while that mailbox is signed in |
| No mailing address in the footer | US law (CAN-SPAM) requires a valid postal address in commercial email. A PO box or registered virtual address counts | Give one address and it replaces [TODO: business mailing address] in all ten emails |

## Order

Send one at a time, a few minutes apart, on a weekday morning Pacific time. A new sending pattern from a Gmail address is safer at 10 a day or fewer.

1. Oliver Gal
2. Loftie
3. Turmerry
4. Baloo Living
5. ChappyWrap
6. CordaRoy's
7. Beddy's
8. Nestig
9. Breeo
10. QuickZip

**Recheck first:** the Turmerry, Nestig and CordaRoy's concepts rest on pages that rate-limited the research pass. Open their pages in a browser and confirm the facts in `concepts/concepts.json` before those three go out, then run `python3 tools/build_concepts.py` if anything changed.

## Per send

- [ ] Run the one-line check listed under the message in `outreach/personalized-top-10.md`
- [ ] Attach `concepts/<brand>.pdf`
- [ ] Send, then fill `date_contacted` in `operations/crm-tracker.csv`
- [ ] No reply after 3 business days: submit the touch 2 contact-form message once
- [ ] Any "no thanks": mark `opted_out` and never contact again
