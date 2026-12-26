"""T2, Chapter 9, fig:dst-draw-the-steps. The whole drawing for our column, with twelve corners."""

from _t2 import says
from _t2_09 import FEED, FULL, LOWER, OUR, UPPER, dot, frame, page, square, stairs, words

from chb.figlib import figure

HEAT_PER_MOLE = 32 * 0.5 * (OUR.r + 1)                             # kJ: 32 kJ for each mole of vapour, and half of the feed is product
assert round(HEAT_PER_MOLE) == 42


@figure("t2-09-draw-the-steps", size=(FULL, 3.5), kind="graph",
        alt="The square with the curve, the diagonal, both operating lines and the feed line. Steps go down from 0.95 to 0.05. Twelve "
            "corners lie on the curve. The sixth is the feed stage and the twelfth is the boiler.")
def views(c):
    page(c, FULL, 3.5)
    g = square(c, 1.4, 1.4, 6.6)
    frame(c, g, OUR)
    stairs(c, g, OUR)
    for i, p in enumerate(OUR.floors, 1):
        dot(c, g(*p), r=0.065)
        near = i > 10                                               # these two stand close to the axis
        words(c, *(g(0.028, p[1] + 0.045) if near else (g(*p)[0] - 0.12, g(*p)[1] + 0.2)), str(i), pos="center" if near else "left")
    says(c, 13.2, 7.9, "computed")
    words(c, 8.7, 7.0, f"$R = {OUR.r:g}$, $\\alpha = 2.5$", pos="right")
    for k, (t, ink) in enumerate((("upper line", UPPER), ("feed line", FEED), ("lower line", LOWER))):
        c.segment((8.7, 6.2 - 0.5 * k), (9.35, 6.2 - 0.5 * k), color=ink, width=1.8, dash="dashed" if ink == FEED else "solid")
        words(c, 9.55, 6.2 - 0.5 * k, t, pos="right", colour=ink)
    words(c, 8.7, 4.1, f"{OUR.n:.1f} stages", pos="right")
    words(c, 8.7, 3.6, f"feed on stage {OUR.feed}", pos="right")
    words(c, 8.7, 3.1, "stage 12 is the boiler", pos="right")
    words(c, 8.7, 2.3, [f"{HEAT_PER_MOLE:.0f} kJ of heat for", "each mole of feed"], pos="right", colour="#B91C1C")
