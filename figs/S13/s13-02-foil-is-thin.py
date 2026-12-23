"""S13, Chapter 2, fig:foi-thin. Thicknesses on a scale where each step is a factor of ten. Paper, hair and kitchen foil are
round values of everyday things."""

import math

from _s13 import page
from _s13_02 import GOLD

from chb.figlib import FULL, figure

THINGS = ((0.1, "paper", "0.1 mm", 1), (0.07, "hair", "0.07 mm", -1), (0.015, "kitchen foil", "0.015 mm", 1),
          (0.0004, "gold foil", "0.0004 mm", 1), (0.000000257, "one gold atom", "0.000 000 26 mm", 1))
assert 0.1 / 0.0004 == 250 and round(0.0004 / 0.000000257, -1) == 1560


@figure("s13-02-foil-is-thin", size=(FULL, 1.35), kind="graph",
        alt="A line on which each step to the left is ten times thinner. From right to left: paper 0.1 mm, a hair "
            "0.07 mm, kitchen foil 0.015 mm, the gold foil 0.0004 mm, and one gold atom 0.00000026 mm.")
def foil_is_thin(c):
    page(c, FULL, 1.35)
    y = 1.45

    def at(t):
        return 12.4 + 1.72 * (math.log10(t) + 0.4)
    c.arrow((0.4, y), (13.3, y), color="ink", width=1.0)
    for k in range(-7, 0):
        x = at(10.0 ** k)
        c.segment((x, y - 0.09), (x, y + 0.09), color="ink", width=0.7)
    for t, name, words, up in THINGS:
        x = at(t)
        main = name == "gold foil"
        c.circle((x, y), 0.11 if main else 0.08, fill=GOLD if "gold" in name else "#4B5563", color="white", width=0.4)
        c.segment((x, y + 0.14 * up), (x, y + 0.5 * up), color="muted", width=0.5)
        c.text((x, y + 0.52 * up), name if up > 0 else words, pos="above" if up > 0 else "below", gap=12 if up > 0 else 1)
        c.text((x, y + 0.52 * up), words if up > 0 else name, pos="above" if up > 0 else "below", gap=1 if up > 0 else 12)
    x = at(10.0 ** -4.5)
    c.text((x, y - 0.12), "one step to the left: ten times thinner", pos="below", color="mutedtext", gap=3)
