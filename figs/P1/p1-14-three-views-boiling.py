"""P1, Chapter 14, fig:sti-three-views-boiling. A bubble in boiling water, in three views."""

import math

from _p1_14 import HOT, packed, waters

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import chem as ch

HOLE = (5.0, 5.0, 2.6)


@figure("p1-14-three-views-boiling", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of boiling water. A pot on a hot plate with large bubbles that rise. A look at the edge of one "
            "bubble: outside it the water molecules touch, inside it are three whole water molecules far apart. The "
            "symbols: liquid water becomes water as a gas, 40.7 kilojoules for one mole, and no O-H bond breaks.")
def three_views_boiling(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    pot = [(1.6, 7.6), (1.6, 2.0), (8.4, 2.0), (8.4, 7.6)]
    see.path([(1.6, 6.4), *pot[1:3], (8.4, 6.4)], color=None, closed=True, fill=tint("accent", 0.85), layer=BACK)
    see.path([(1.6 + 6.8 * k / 40, 6.4 + 0.16 * math.sin(k * 0.9)) for k in range(41)], color="accent", width=0.9)
    see.path(pot, width=1.6)
    see.path([(8.4, 6.9), (9.7, 6.9)], width=2.4)
    see.polygon([(1.0, 1.0), (9.0, 1.0), (9.0, 1.7), (1.0, 1.7)], fill=tint(HOT, 0.4), width=0.8)
    for x, y, r in ((2.9, 2.6, 0.32), (5.4, 2.5, 0.3), (7.3, 2.7, 0.35), (4.2, 3.6, 0.5), (6.4, 4.0, 0.55), (3.1, 5.0, 0.6),
                    (5.2, 5.4, 0.68), (7.5, 5.5, 0.5)):
        see.circle((x, y), r, color="accent", width=0.9, fill="white")
    see.circle((5.2, 5.4), 0.95, color=HOT, width=1.4, layer=3)
    waters(do, packed((0.85, 0.85, 9.15, 9.15), 1.14, 3, hole=(*HOLE[:2], HOLE[2] + 0.5)), 0.42, 5)
    do.circle(HOLE[:2], HOLE[2], color="accent", width=1.0, dash="dashed")
    for p, a in (((3.9, 5.9), 40), ((6.2, 5.5), 200), ((4.7, 3.7), 110)):
        ch.molecule(do, p, "H2O", r=0.42, turn=a, show="none")
    symbols.label((5, 7.2), r"\mathrm{H_2O(l) \longrightarrow H_2O(g)}", pos="center")
    symbols.text((5, 5.0), "40.7 kJ for one mole", color=HOT)
    symbols.text((5, 3.2), "no O-H bond breaks")
