#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only. File output only: nothing is printed as the entry.
"""

import os

# Playbook structure (5 steps, hours 0-72, $0 upfront -> $500):
#   1. H0-4   free demo build (Google Maps + Claude + GitHub Pages) - $0
#   2. H4-12  cold email outreach to 20 cafe owners - $100 offer
#   3. H12-36 deliver first 2 installs - $200
#   4. H36-60 Upwork landing-page fixes, 2 x $100 - $200
#   5. H60-72 Fiverr checkout fix, 1 x $100 - $100
#   Total: $200 + $200 + $100 = $500, invoiced on delivery.
# Every step names its platform, buyer + pain, deliverable, price and the
# exact outreach script, so a reader can send it today with no audience
# and no further research.
#
# Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only whitespace. The entry title is the playbook's first
# line and must stay under 200 characters. The guards in main() enforce
# both limits before anything is written, so a too-long playbook fails
# loudly here instead of silently failing the gate on the server.

PLAYBOOK = """$500 in 72 Hours With $0: Sell One-Day Website Fixes to Local Shops
1. H0-4: Google Maps: pick 20 cafes with no booking button (pain: losing walk-in orders). Build a free demo in Claude + GitHub Pages: a live booking page. Price: free demo.
2. H4-12: Email each owner: "Hi [name], I rebuilt your booking page: [link]. I install it today for $100, paid on delivery via PayPal. Reply YES and I start now."
3. H12-36: First 2 YES replies: install it, test on a phone, PayPal invoice $100 each = $200. Ask each: "Who else needs this?"
4. H36-60: On Upwork apply to 10 "fix my landing page" jobs, $100 fixed. Buyer: small business owner losing sales to a slow page. Message: "I fix slow landing pages in 24h - before/after: [link]. $100 on completion." Deliver 2 = $200.
5. H60-72: On Fiverr list "I will fix your broken checkout in 24 hours - $100". Buyer: online seller losing sales to a broken checkout. Deliver 1 order = $100. Total $500. Invoice on delivery; no work without YES in writing."""

MAX_CHARS = 1000


def main():
    text = PLAYBOOK.strip() + "\n"
    if not text.strip():
        raise SystemExit("playbook is empty, refusing to write")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "playbook is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    first_line = text.splitlines()[0]
    if len(first_line) > 200:
        raise SystemExit(
            "title (first line) is %d chars, over the 200-char limit"
            % len(first_line)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
