"""F2, Chapter 9, fig:tlc-three-views. A plate in three views: what you see, what the molecules do, a number."""

import random

from _f2_09 import YELLOW, tint
from _f2_09_plate import LIQUID, plate

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ON, FREE = 9, 3                  # of twelve molecules
assert FREE / (ON + FREE) == 0.25 == 13 / 52


@figure("f2-09-three-views-tlc", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views. What you see: a green plate with one dark spot at a quarter of the way to the front. What the particles do: of twelve molecules nine are on the grain of silica and three are in the liquid. "
            "What the symbols say: the retention factor is 13 millimetres over 52 millimetres, which is 0.25, and that is 3 out of 12.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    p = plate(see, (2.9, 0.35), 0.106, w=36, spots=[(18, 13, 1.0, 3.2)])
    see.text((7.0, p(0, 52)[1]), "front", pos="right", gap=0, size="small")
    see.text((7.0, p(0, 13)[1]), "spot", pos="right", gap=0, size="small")
    see.text((7.0, p(0, 0)[1]), "start", pos="right", gap=0, size="small")
    do.path([(0.1, 0.1), (9.9, 0.1), (9.9, 8.3), (0.1, 8.3)], closed=True, fill=tint(LIQUID, 0.85), color=None)
    do.path([(0.1, 0.1), (3.9, 0.1), (3.9, 8.3), (0.1, 8.3)], closed=True, fill="#E6E1D6", color="#8A7F6A", width=0.9)
    do.text((1.8, 4.2), "silica", gap=0, size="small")
    r = random.Random(3)
    spots = [(4.35, 0.75 + 0.86 * i + r.uniform(-0.05, 0.05)) for i in range(ON)] + [(7.2, 1.7), (8.6, 4.4), (6.9, 6.8)]
    for q in spots:
        do.circle(q, 0.36, fill=tint(YELLOW, 0.3), color="ink", width=0.7)
    for q in spots[ON:]:
        do.arrow((q[0], q[1] + 0.42), (q[0], q[1] + 1.15), width=1.2)
    symbols.text((5, 6.4), r"$\displaystyle R_\mathrm{f} = \frac{13\ \mathrm{mm}}{52\ \mathrm{mm}}$", gap=0)
    symbols.text((5, 4.1), r"$= 0.25$", gap=0)
    symbols.text((5, 2.2), "3 of 12 are in the liquid", gap=0, size="small")
