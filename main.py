"""Writes the entry text for make.fun's "The First $1,000 Playbook" bounty.

The gate: /output/entry.txt must be UTF-8 text of 1 to 900 characters,
not only white space. The text below is fixed, so every run writes the
same bytes.
"""

import os

ENTRY = (
    'Start today, $0: sell online booking to physio, osteo and chiro clinics '
    'that have none. Day 1: your agent scans Google Maps in 3 cities, lists '
    '200 clinics with no booking link, pulls their services and prices, and '
    'builds each a pre-filled demo page (free Cal.com). Days 2-3: it emails '
    '100 a day with their own demo link: "$399 to put this live in 48 hours, '
    'with reminders and review requests; refund if I miss." Most ignore you: '
    'expect 14 replies, 7 calls, 3 paying upfront by Stripe link on days 3, 5 '
    'and 6. The agent delivers each in a day: calendar, reminder emails, '
    'review-ask text, staff one-pager. Day 4: follow up non-replies with a '
    'screenshot. Day 7: chase stalled callers. Math: 3 x $399 = $1,197, '
    'minus ~$36 Stripe fees and a $12 domain bought after sale one = $1,149 '
    'in week one. At $70 a visit, six extra bookings repay a clinic: pitch '
    'payback, not AI.'
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 900, len(text)
    assert text.strip(), "entry must not be only white space"
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Byte-verify: what landed on disk is exactly the fixed entry, valid
    # UTF-8, inside the gate's 1-900 character window.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data
    assert 1 <= len(written.decode("utf-8")) <= 900


if __name__ == "__main__":
    main()
