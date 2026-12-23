"""E1, Chapter 8, fig:lau-exr-cage. Three small cages with sodium ions, and calcium ions in the water, before the exchange."""

from _e1 import ion, page, tint, water
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

NA, CA, WALL = "#B45309", "#86198F", "#475569"
CAGES, PLACES = 3, 4
FREE = [(8.6, 3.55), (10.3, 2.9), (12.3, 3.6), (9.2, 1.4), (11.7, 1.35)]
assert len(FREE) == 5 and CAGES * PLACES == 12              # 5 calcium ions go in, 10 sodium ions out, 2 stay


@figure("e1-08-prob-cage", size=(FULL, 1.85), kind="particles",
        alt="Three square cages in water with four sodium ions in each, and five calcium ions in the water beside them.")
def problem(c):
    page(c, FULL, 1.85)
    water(c, 0.1, 0.55, 13.35, 4.55, skin=False)
    for k in range(CAGES):
        x = 0.5 + 2.4 * k
        c.path([(x, 1.5), (x + 2.0, 1.5), (x + 2.0, 3.5), (x, 3.5)], closed=True, color=WALL, width=2.2, fill=tint(WALL, 0.9), layer=FILL)
        for i in range(PLACES):
            ion(c, (x + 0.55 + 0.9 * (i % 2), 2.05 + 0.9 * (i // 2)), r"\mathrm{Na^{+}}", r=0.3, colour=NA)
    for p in FREE:
        ion(c, p, r"\mathrm{Ca^{2+}}", r=0.33, colour=CA)
    c.text((3.9, 0.25), STRUT + "three cages of zeolite")
    c.text((10.4, 0.25), STRUT + "hard water")
