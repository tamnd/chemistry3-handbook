"""E1, Chapter 11, fig:led-one-gram-of-lithium. The masses that belong to 1.03 g of lithium, as squares of the same thickness."""

import math

from _e1 import METAL, page
from _e1_11 import CARBON, OXIDE, box, words

from chb.figlib import FULL, figure, tint

LI, C, CO, O = 6.94, 12.011, 58.933, 15.999
n = 4.0 * 3600 / 1.602176634e-19 / 6.02214076e23
masses = (n * LI, n * 6 * C, n * (CO + 2 * O))
assert [f"{m:.1f}" for m in masses] == ["1.0", "10.8", "13.6"]


@figure("e1-11-one-gram-of-lithium", size=(FULL, 1.75), kind="drawing",
        alt="Three squares whose areas are masses: a small purple one of 1.0 g for the lithium, a dark one of 10.8 g for the carbon and a teal one of 13.6 g "
            "for the cobalt oxide.")
def one_gram(c):
    page(c, FULL, 1.75)
    for x, m, colour, light, name, sub in ((1.9, masses[0], METAL, 0.25, "1.0 g", "lithium"), (6.0, masses[1], CARBON, 0.45, "10.8 g", "carbon for its rooms"),
                                           (10.8, masses[2], OXIDE, 0.45, "13.6 g", "cobalt oxide for its rooms")):
        s = 0.72 * math.sqrt(m)
        box(c, x - s / 2, 1.05, x + s / 2, 1.05 + s, fill=tint(colour, light), color=colour)
        if m > 5:
            c.text((x, 1.05 + s / 2), name, color="white" if light < 0.3 else "ink")
        else:
            c.text((x, 1.05 + s + 0.3), name)
        words(c, x, 0.55, sub)
