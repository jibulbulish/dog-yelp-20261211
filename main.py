#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You entry.

REVISION (v2): v1 shipped the burnt-toast bistro line. It has a
scene but the complaint is soft and the return reason (2,000
nights) is a number, not a joke. v2 bets on the landlord frame:
the human is both landlord and rival food truck, rent is exactly
one sock a week, and the renewal punchline lands last on the
dropped meatball. Rating, complaint and reason to return are all
in Yelp language, and the sock/meatball details belong only to
this household. 159 characters, inside the 199 gate.

Stdlib only, deterministic constant, writes /output/entry.txt.
"""
import os

LINE = (
    "★★★★☆ Landlord heats my dinner, then eats his standing over my "
    "bowl like a rival food truck; rent is one sock a week, and I "
    "renew whenever he drops a meatball."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "round-trip mismatch"


if __name__ == "__main__":
    main()
