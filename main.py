#!/usr/bin/env python3
"""Three-step rescue for rice scorched on the bottom.

Why it works: killing the heat stops more char forming, and refusing
to stir keeps the bitter, smoky crust isolated instead of seasoning
the whole pot. Lifting only the pale top layer into a clean bowl
leaves every blackened bit behind, so texture stays separate rather
than mushy. A damp cloth plus bread traps and absorbs the burnt
odor during a short rest; gentle fluffing afterwards separates the
grains without breaking or mashing them.
"""

import os

TEXT = (
    "1. Move pot off heat; don't stir or scrape, or char and bitter smoke spread through it.\n"
    "2. Spoon only the pale top layer into a clean bowl, leaving the bottom crust behind.\n"
    "3. Cover with a damp cloth and bread slice for 5 minutes to absorb smell; fluff gently."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
