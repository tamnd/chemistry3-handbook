"""P1, Chapter 10, fig:lew-three-views-carbon-dioxide. Fizzy water, its molecules, and the drawing of one of them."""

import numpy as np
from _p1_10 import CO2, Inset, draw

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

BLUE = "#7DB7DE"


@figure("p1-10-three-views-carbon-dioxide", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of fizzy water. What you see: a glass with water and small bubbles that rise. What the particles "
            "do: six molecules of three atoms in a line, far apart, in a bubble. What the symbols say: O with two lone "
            "pairs, a double line, C, a double line, O with two lone pairs, and the count of 16 electrons.")
def three_views_co2(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(2.7, 1.3), (7.3, 1.3), (7.75, 6.9), (2.25, 6.9)], fill=tint(BLUE, 0.7), color="none", width=0)
    see.path([(1.95, 8.9), (2.6, 1.0), (7.4, 1.0), (8.05, 8.9)], width=1.4)
    rng = np.random.default_rng(3)
    for _ in range(34):
        y = rng.uniform(1.6, 6.7)
        see.circle((5 + rng.uniform(-1, 1) * (2.0 + 0.08 * y), y), 0.07 + 0.022 * y, color="#4B8DB8", width=0.7, fill="white")
    for x, y, a in ((2.1, 8.0, 20), (7.4, 8.1, -35), (4.6, 5.3, 75), (8.0, 4.2, 10), (2.0, 2.4, -50), (5.9, 1.7, 30)):
        ch.molecule(do, (x, y), "CO2", r=0.55, turn=a, show="none")
    draw(Inset(symbols, (2.62, 6.2)), CO2)
    symbols.label((5, 3.4), r"6 + 4 + 6 = 16", pos="center")
    symbols.text((5, 2.2), "outer electrons", pos="center")
