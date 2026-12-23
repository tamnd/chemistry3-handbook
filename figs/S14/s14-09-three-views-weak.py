"""S14, Chapter 9, fig:gec-three-views. Boiling water in three views."""

import math

from _s14_09 import HOT, packed, waters

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch


@figure("s14-09-three-views-weak", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of boiling water. A pot with a lid on a hot plate, with bubbles in the water and drops under the lid. Water molecules that touch, and above "
            "them four whole water molecules far apart. The symbols: H2O as a liquid becomes H2O as a gas, with the same formula on both sides.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    water = tint("accent", 0.82)
    see.path([(1.8, 5.9), (1.8, 2.0), (8.2, 2.0), (8.2, 5.9)], color=None, closed=True, fill=water, layer=BACK)
    see.path([(1.8 + 6.4 * k / 40, 5.9 + 0.13 * math.sin(0.95 * k)) for k in range(41)], color="accent", width=0.9)
    see.path([(1.8, 7.4), (1.8, 2.0), (8.2, 2.0), (8.2, 7.4)], width=1.6)
    see.path([(1.4, 7.4), (8.6, 7.4), (7.6, 8.1), (2.4, 8.1)], closed=True, fill="light", width=1.1)
    see.circle((5, 8.42), 0.3, fill="light", width=1.0)
    see.polygon([(1.2, 1.0), (8.8, 1.0), (8.8, 1.7), (1.2, 1.7)], fill=tint(HOT, 0.4), width=0.8)
    for x, y, r in ((2.8, 2.6, 0.28), (5.3, 2.5, 0.3), (7.2, 2.7, 0.32), (4.1, 3.5, 0.45), (6.3, 3.9, 0.5), (3.0, 4.7, 0.5), (5.0, 5.0, 0.6), (7.3, 5.1, 0.42)):
        see.circle((x, y), r, color="accent", width=0.9, fill="white")
    for x in (2.7, 3.8, 4.9, 6.2, 7.2):
        see.path([(x - 0.17, 7.36), (x - 0.13, 7.1), (x, 6.98), (x + 0.13, 7.1), (x + 0.17, 7.36)], color="accent", width=0.8, closed=True, fill=water)
    waters(do, packed((0.75, 0.75, 9.25, 4.3), 1.14, 3), 0.42, 5)
    for p, a in (((1.9, 6.9), 40), ((4.6, 8.1), 200), ((6.1, 6.3), 110), ((8.5, 7.7), 300)):
        ch.molecule(do, p, "H2O", r=0.42, turn=a, show="none")
    symbols.label((5, 6.4), r"\mathrm{H_2O(l) \longrightarrow H_2O(g)}", pos="center")
    symbols.text((5, 4.1), "same molecule")
    symbols.text((5, 3.2), "on both sides")
