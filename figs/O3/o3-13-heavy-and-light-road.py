"""O3, Chapter 13: heavy and light road."""

from _o3_13 import STEPS, Land, lowest_way, page, road, words
from chb.figlib import FULL, figure


@figure("o3-13-heavy-and-light-road", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The map with axes that are not at a right angle. Left: 60 degrees between the axes, for three equal masses. Right: "
            "38 degrees, for the masses of Cl, CH3 and I. There the two valleys lie nearly beside each other and the bend is "
            "sharp.")
def heavy_and_light_road(c):
    page(c, FULL, 2.3)
    for x, wide, ang, k, t in ((0.3, 6.0, 60.0, 1.0, "three equal masses, 60°"), (6.7, 6.6, 37.6, 1.128, "Cl, CH$_3$ and I, 38°")):
        m = Land(c, road, (0.95, 3.2), (0.95, 3.2), (x, 0.75, wide, 4.2), STEPS, n=60, skew=(ang, k))
        w = [(q[1], q[2]) for q in lowest_way() if q[1] < 3.0 and q[2] < 3.0]
        m.way(w, colour="#111827", width=1.6)
        m.cross(1.389, 1.389)
        words(c, x + 0.1, 5.35, t, pos="right")
    words(c, 6.73, 0.3, "The dark line is the lowest way over the pass. Model.", "mutedtext")
