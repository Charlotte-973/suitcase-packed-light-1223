#!/usr/bin/env python3
"""A suitcase that never got unpacked, doing the talking.

The speaker is the luggage itself, parked by a door for a
whole week. That shift matters: a bag has no manners and no
mercy, so it can report what it is literally still carrying
without sounding like it wants to win an argument. It is a
witness that happens to have a zip.

The comedy is in the inventory. "Worn underwear" is intimate
and a bit gross; nobody keeps that as a souvenir on purpose.
"Three snow globes" is the opposite problem: fragile and far
too many. One globe is a keepsake, three is a habit. Together
they sound like evidence from two different holidays.

Then the last item is not an object at all. "The lie that you
packed light" turns a packing list into an accusation, and it
only lands because the concrete stuff came first. Saved for
last, it reframes the rest: of course the bag is heavy, it is
hauling laundry, glass, and somebody's self-image.

"Seven days unopened" gives the neglect a number up front, so
the resentment feels earned. A day is forgetfulness; a week
by the door is a lifestyle, and the suitcase knows it.
"""
import os
from pathlib import Path

# One named constant, so what is validated is what is written.
ENTRY_LINE = (
    "Seven days unopened by your door, and I'm still holding "
    "your worn underwear, three snow globes, and the lie that "
    "you packed light."
)


def check_entry(text):
    """Guard the format rules before anything touches disk."""
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no padding around the entry"
    for detail in ("Seven days", "by your door", "worn underwear",
                   "three snow globes", "the lie that you"):
        assert detail in text, f"missing key detail: {detail}"
    assert text.endswith("packed light."), "punchline must close the line"

def main():
    check_entry(ENTRY_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
