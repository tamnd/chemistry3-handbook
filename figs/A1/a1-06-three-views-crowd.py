"""A1, Chapter 6, fig:act-three-views. Salt water as you see it, as the particles make it, and in the signs of an equation."""

import numpy as np
from _a1_01 import places
from _a1_06 import STRUT, beaker, ion, page, panel, water

from chb.figlib import FULL, figure


@figure("a1-06-three-views-crowd", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three views. What you see: a beaker with a clear liquid. What the particles do: a plus ion in the middle of water, two minus ions near it and a plus ion farther off. What the "
            "symbols say: the activity is gamma times the concentration divided by 1 mol/L.")
def views(c):
    page(c, FULL, 2.55)
    y0, y1 = 0.72, 5.75
    for a, b, head, foot in ((0.1, 3.9, "What you see", "a clear liquid"), (4.1, 9.0, "What the particles do", "a crowd in the water"),
                             (9.2, 13.36, "What the symbols say", r"$\gamma$ stands for the crowd")):
        panel(c, a, y0, b, y1)
        c.text(((a + b) / 2, 6.1), STRUT + head)
        c.text(((a + b) / 2, 0.35), STRUT + foot, color="mutedtext")
    beaker(c, 2.0, 1.35, 2.6, 3.5, 0.72)
    ions = [(6.5, 3.3, 1, 0.33), (5.55, 4.05, -1, 0.3), (7.25, 2.35, -1, 0.3), (8.35, 4.75, 1, 0.3), (4.75, 1.5, 1, 0.3), (8.3, 1.3, -1, 0.3), (4.8, 5.2, -1, 0.3)]
    free = lambda x, y: all(np.hypot(x - a, y - b) > r + 0.17 for a, b, _, r in ions)
    for x, y in places(118, free, (4.3, 0.92, 8.8, 5.55), 0.3, 2):
        water(c, x, y, 0.115)
    for x, y, z, r in ions:
        ion(c, x, y, z, r, width=1.8 if (x, y) == (6.5, 3.3) else 1.0)
    c.text((11.28, 4.35), r"$a = \gamma \cdot \dfrac{c}{1\ \mathrm{mol/L}}$")
    c.text((11.28, 2.75), r"$\gamma = 0.78$")
    c.text((11.28, 2.2), STRUT + "for one charge")
    c.text((11.28, 1.75), STRUT + "in 0.1 mol/L of salt")
