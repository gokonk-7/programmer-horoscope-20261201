#!/usr/bin/env python3
"""The Funniest One-Line Programmer Horoscope — entry program.

Writes a single one-line horoscope for a programmer to
/output/entry.txt.

The line: "This week the planets align so the only test that fails
is the one you swore you never touched."

The joke's angle: it opens as a straight horoscope forecast ("this
week the planets align") and the twist lands in the last few words —
the one failing test is exactly the file you insisted you never
touched, which every working developer has said out loud while a
red test proved them wrong. No stock material (no "works on my
machine", no 404, no coffee, no restart joke), no star-sign cliche,
just a stinging, true piece of developer life in second person.
"""

import os

# The line is built from two beats: the straight horoscope setup and
# the punchline that turns it into a developer confession.
SETUP = "This week the planets align so the only test that fails "
PUNCHLINE = "is the one you swore you never touched."


def build_entry() -> str:
    """Assemble the one-line horoscope from its two beats."""
    return SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
