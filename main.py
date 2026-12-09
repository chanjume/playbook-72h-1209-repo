#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only. The playbook: 5 Shopify/WooCommerce checkout-bug fixes at
$100 each, sold on Upwork/Fiverr with a demo-first outreach script, paid
on delivery via Stripe — $0 upfront, $500 in 72 hours.
"""

import os

ENTRY = (
    "72H $0\u2192$500 PLAYBOOK \u2014 5 clients x $100, paid on delivery via Stripe.\n"
    "H0-2 Upwork: search 'fix Shopify checkout bug'. Buyer: store owner losing "
    "sales at checkout. Build 1 demo fix with AI coding assistant, record a 60s "
    "Loom. Script: 'Hi, I fixed the exact checkout bug on your store \u2014 video "
    "inside. $100 flat, done in 24h, pay only when it works. Want the link?'\n"
    "H2-8 Send 20 tailored proposals on Upwork + post Fiverr gig 'Shopify bug "
    "fix in 24h \u2014 $100'. Deliverable: bug fixed + 2-min Loom walkthrough.\n"
    "H8-24 First client pays $100 on delivery. Ask for a testimonial + 2 "
    "referrals, offer $20 referral bonus.\n"
    "H24-48 Repeat outreach to 30 more stores via Hunter.io free tier + "
    "LinkedIn; target WooCommerce owners with broken checkout. Same $100 script.\n"
    "H48-72 Close clients 2-5, deliver each in under 24h, invoice via Stripe "
    "Payment Link on completion. Total: 5x$100=$500. No blog, no audience, no "
    "learning \u2014 ship fixes, get paid."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Gate: entry must be 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "entry out of gate bounds"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
