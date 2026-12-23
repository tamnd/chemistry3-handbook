"""S13, Chapter 2, fig:foi-solid. A cup on a table, and the two lowest and highest atoms: cloud pushes against cloud."""

import math

from _s13 import ELECTRON, PROTON, page
from _s13_02 import cloud

from chb.figlib import BACK, WIDE, figure, tint


@figure("s13-02-empty-but-solid", size=(WIDE, 1.95), kind="drawing",
        alt="Left, a cup stands on a table, with a small ring where they touch. Right, that place much larger: an atom of the cup over an "
            "atom of the table, each a cloud of blue dots with a red spot. Two arrows push the clouds apart.")
def solid(c):
    page(c, WIDE, 1.95)
    c.polygon([(0.4, 1.1), (4.6, 1.1), (4.6, 1.45), (0.4, 1.45)], fill="#C69C6D", color="#7C5A3A", width=0.8)
    c.path([(1.7, 3.1), (1.8, 1.6), (2.0, 1.45), (3.0, 1.45), (3.2, 1.6), (3.3, 3.1)], closed=True, fill="#E5E7EB", color="#4B5563", width=1.0)
    c.path([(3.26, 2.8), (3.85, 2.75), (3.8, 1.95), (3.22, 1.95)], color="#4B5563", width=1.6, smooth=True)
    c.circle((2.5, 1.45), 0.2, color="ink", width=1.0)
    c.segment((2.62, 1.61), (6.1, 4.6), color="muted", width=0.6)
    c.segment((2.62, 1.29), (6.1, 0.35), color="muted", width=0.6)
    for y, seed in ((3.65, 2), (1.3, 5)):
        c.circle((7.4, y), 1.13, fill=tint(ELECTRON, 0.92), color=None, layer=BACK)
        cloud(c, 7.4, y, 1.12, 110, seed)
        c.circle((7.4, y), 0.07, fill=PROTON, color="white", width=0.4)
    c.arrow((9.0, 2.6), (9.0, 3.7), color=ELECTRON, width=2.0)
    c.arrow((9.0, 2.35), (9.0, 1.25), color=ELECTRON, width=2.0)
    c.text((9.0, 3.8), "cup", pos="above", gap=2)
    c.text((9.0, 1.15), "table", pos="below", gap=2)
