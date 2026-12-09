#!/usr/bin/env python3
"""The First $1,000 Playbook - one short plan for making $1,000 in the
first week with an AI agent.

Writes one short plan (<=900 chars, inside the 1-900 gate) to
/output/entry.txt. Deterministic: identical bytes on every run.
Standard library only, no network.
"""

import os

ENTRY = (
    "Day 1: pick one service - missed-call text-back plus AI review "
    "replies for local plumbers, dentists and salons. Your agent lists "
    "120 of them from Google Maps, flags the ones with no after-hours "
    "reply, and drafts a 3-line pitch for each. Cost to start: "
    "$0, free tiers only. "
    "Day 2-3: send 30 pitches a day by email and Instagram DM. Expect "
    "50+ no-replies and 2 no-shows; that is the plan working, not failing. "
    "Day 4-5: take calls with the 8 or so who reply. Sell one thing: the "
    "text-back setup plus a month of review replies, $250, half paid on "
    "the call by card (fees ~3%), half on delivery. "
    "Day 6: your agent builds each setup from a template in under an hour "
    "and drafts the replies. "
    "Day 7: deliver, collect the second $125 from each, and ask each "
    "client for one referral. "
    "Maths: 4 clients x $250 = $1,000. First action today: list 20 "
    "plumbers near you and let the agent draft the pitches."
)


def main() -> None:
    # Gate self-check: entry must be 1-900 chars of non-blank UTF-8 text.
    assert 1 <= len(ENTRY) <= 900 and ENTRY.strip(), "entry violates gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
