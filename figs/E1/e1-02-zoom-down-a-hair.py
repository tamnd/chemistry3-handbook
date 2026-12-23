"""E1, Chapter 2, fig:hai-zoom. Lengths of a hair on a scale where each mark is ten times smaller than the last. Moves on the web."""

import math

from _e1 import page
from _e1_02 import HAIR, STRUT

from chb.figlib import FULL, figure

THINGS = ((70e-6, "a hair", "70 µm"), (6.5e-6, "one scale edge to the next", "6.5 µm"), (0.5e-6, "thickness of a scale", "0.5 µm"),
          (9e-9, "one thread to the next", "9 nm"), (0.21e-9, "sulfur bond", "0.21 nm"))


@figure("e1-02-zoom-down-a-hair", size=(FULL, 2.2), kind="drawing",
        alt="A line with seven marks from 0.1 millimetres on the left to 0.1 nanometres on the right, each ten times smaller. On it stand a hair with 70 "
            "micrometres, the step between two edges with 6.5, the thickness of a scale with 0.5, two threads with 9 nanometres, and the sulfur bond with 0.21.")
def zoom_down(c):
    page(c, FULL, 2.2)

    def at(m):
        return 0.9 + 11.7 * (-4 - math.log10(m)) / 6

    y = 2.3
    c.arrow((at(1e-4) - 0.5, y), (at(1e-10) + 0.45, y), width=1.2)
    for k, name in enumerate(("0.1 mm", "10 µm", "1 µm", "0.1 µm", "10 nm", "1 nm", "0.1 nm")):
        x = at(10 ** (-4 - k))
        c.segment((x, y - 0.1), (x, y + 0.1), width=1.0)
        c.text((x, y - 0.42), name)
    for k, (m, name, wide) in enumerate(THINGS):
        x, h = at(m), 1.7 if k % 2 else 0.75
        c.segment((x, y), (x, y + h), color=HAIR, width=0.9)
        c.circle((x, y), 0.1, color=HAIR, width=1.0, fill="white")
        c.text((x, y + h + 0.68), STRUT + name)
        c.text((x, y + h + 0.24), wide, color=HAIR)
    a, b = at(70e-6), at(0.21e-9)
    c.segment((a, 1.35), (a, 1.05), width=0.9)
    c.segment((b, 1.35), (b, 1.05), width=0.9)
    c.arrow((a, 1.2), (b, 1.2), width=0.9)
    assert round(70e-6 / 0.21e-9, -4) == 330000
    c.text(((a + b) / 2, 0.75), STRUT + "330,000 times smaller")
