"""Deterministic entry writer, revision 2: booking-pages plan for physio/osteo/chiro clinics."""

import os

ENTRY = "Start today, $0. Agent finds 200 physio/osteo/chiro clinics with no booking link and reviews saying patients can't get through by phone, builds each a booking demo from its own services/prices, and emails 100/day quoting that review: '$399, live in 48 hours, refunded if it brings under 10 bookings in 30 days.' Funnel: 200 demos, 14 replies, 7 calls, 3 pay on days 3, 5 and 6; day 7, chase stalls. Math: 3 x $399 = $1,197, minus $36 Stripe fees and a $12 domain bought after sale one = $1,149. At $70 a visit, six extra bookings repay the clinic."


def funnel_summary() -> str:
    """One-line recap of the outreach funnel, for the run log."""
    stages = ["200 demos", "14 replies", "7 calls", "3 paying clinics"]
    return " -> ".join(stages)


def revenue_summary() -> str:
    """Week-one arithmetic recap, mirroring the entry text."""
    gross = 3 * 399
    costs = 36 + 12
    return f"gross ${gross} minus ${costs} costs = ${gross - costs}"


def main() -> None:
    print(funnel_summary())
    print(revenue_summary())
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError(f"ENTRY length must be 1-900, got {len(ENTRY)}")
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("Byte verification failed: written bytes differ from ENTRY")
    if written.endswith(b"\n"):
        raise ValueError("Byte verification failed: trailing newline present")
    print(len(written.decode("utf-8")))


if __name__ == "__main__":
    main()
