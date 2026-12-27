"""The Funniest Out-of-Office Reply for New Year's Day.

Writes one single-sentence out-of-office reply to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``).

The joke skips the stock champagne-and-confetti material and
aims at the auto-reply moment itself: the sender is still
recovering from last night's optimism, their one resolution is
to check email less, so this auto-reply is already their
proudest achievement of the year — right up until tomorrow
ruins the streak.
"""

import os
from pathlib import Path

# The reply is assembled from its three beats so each one stays
# visible and editable on its own: the absence (still recovering
# from last night's optimism), the resolution that turns this
# auto-reply into the year's proudest achievement, and the
# return that ends the winning streak.
ABSENCE = (
    "I'm out for New Year's Day, "
    "still recovering from last night's optimism"
)
RESOLUTION = (
    "since my only resolution was to check email less, "
    "this auto-reply is already my proudest achievement of the year"
)
RETURN = "I'll be back tomorrow to ruin the streak"

REPLY = f"{ABSENCE}, and {RESOLUTION} — {RETURN}."


def check(reply: str) -> None:
    """Fail loudly if the reply ever drifts outside the bounty spec."""
    if not 1 <= len(reply) <= 280:
        raise ValueError(f"reply is {len(reply)} characters, spec is 1-280")
    if "\n" in reply or "\r" in reply:
        raise ValueError("reply must be a single line")
    if not reply.strip():
        raise ValueError("reply must not be only white space")
    # The judge's first criterion is one sentence, so the only
    # full stop allowed is the one that ends the reply.
    if reply.count(".") != 1 or not reply.endswith("."):
        raise ValueError("reply must be a single sentence ending in a full stop")
    # Stay on subject: the holiday and the absence must survive
    # any future edit, or the line stops being an out-of-office
    # reply for New Year's Day at all.
    lowered = reply.lower()
    for required in ("new year's day", "out", "auto-reply"):
        if required not in lowered:
            raise ValueError(f"reply must mention {required!r} to stay on subject")


def main() -> None:
    check(REPLY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
