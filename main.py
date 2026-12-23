#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Revised mechanics: the first draft listed generic grievances (packed
too much, too many souvenirs, dirty laundry). The revision replaces
them with a concrete inventory only the suitcase could report --
seven days unopened by the door, worn underwear, three snow globes --
in a flat, tired list, and saves the accusation for the last words:
the owner's lie that they packed light.
"""

import os

LINE = (
    "Seven days unopened by your door, and I'm still holding your worn "
    "underwear, three snow globes, and the lie that you packed light."
)


def checked_line() -> str:
    """Return the entry line after validating the competition constraints."""
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing padding"
    # Concrete details the joke relies on.
    for detail in ("Seven days unopened", "worn underwear", "three snow globes", "lie that you packed light"):
        assert detail in LINE, detail
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line())


if __name__ == "__main__":
    main()
