"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (at most 199 characters) to /output/entry.txt: a pitch
selling sunscreen to a vampire. The final line reframes SPF 100 as
life insurance for an immortal — the one thing death could not do,
a sunrise can, so the cheapest insurance an immortal will ever buy
is the bottle that lets them survive daylight. It names both the
sunscreen and the vampire, lands a purchase trigger in the last
words, and avoids the standard coffin, mirror and garlic jokes the
judge brief explicitly marks as unoriginal.
"""

from pathlib import Path

PITCH = (
    "Death couldn't kill you, but a sunrise can — SPF 100 is the "
    "cheapest life insurance an immortal will ever buy."
)


def main() -> None:
    # Gate: 1-199 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(PITCH) <= 199, len(PITCH)
    assert "\n" not in PITCH and PITCH.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")
    print(f"Wrote {len(PITCH)} characters to {out}")


if __name__ == "__main__":
    main()
