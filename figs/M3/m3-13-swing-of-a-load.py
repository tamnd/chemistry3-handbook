"""M3, Chapter 13. The stress at one point of a turning axle against the turns."""

import math

from _m3 import CRACK, FILL, GREY, LINE, METAL, PULL, arrow, curve, page, plot, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-swing-of-a-load", size=(FULL, 2.9), kind="graph",
        alt="Graph of the stress at one point of a turning axle against the time. It swings as a wave between plus 100 and minus "
            "100 megapascals. A dashed line marks the highest stress, an upright arrow from the lowest to the highest stress marks "
            "the height delta sigma, 200 megapascals, and a level arrow from top to top marks one load. Three small axles show the "
            "point at the top, at the side and at the bottom.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.5, 1.6, 10.6, 6.3), (0, 4), (-100, 100), (0, 1, 2, 3, 4), (-100, 0, 100), "turns of the axle", "stress in MPa", grid=True)
    curve(c, at, lambda u: -100 * math.cos(2 * math.pi * u), 0, 4, colour=PULL, width=2.4, n=300)
    x0, y0 = at(1.5, 100)
    arrow(c, *at(2.5, 118), *at(3.5, 118), colour=CRACK, width=1.6)
    arrow(c, *at(3.5, 118), *at(2.5, 118), colour=CRACK, width=1.6)
    words(c, *at(3.0, 132), "one load", colour=CRACK)
    for y in (-100, 100):
        c.segment(at(1.5 if y > 0 else 2, y), at(2.12, y), color=METAL, width=1.0, dash="dashed")
    arrow(c, *at(2.05, -98), *at(2.05, 98), colour=METAL, width=1.4)
    arrow(c, *at(2.05, 98), *at(2.05, -98), colour=METAL, width=1.4)
    words(c, *at(1.98, 26), r"$\Delta\sigma$", pos="left", colour=METAL, gap=1)
    c.segment(at(0, 100), at(1.5, 100), color=GREY, width=1.0, dash="dashed")
    words(c, *at(1.5, 115), "highest stress", colour="mutedtext")
    for y, a, t in ((5.85, 270, ["below:", "pulled"]), (3.95, 0, ["at the side:", "nothing"]), (2.05, 90, ["on top:", "pushed"])):
        c.circle((11.55, y), 0.62, fill=tint(METAL, 0.72), color=LINE, width=1.2, layer=FILL)
        c.circle((11.55 + 0.5 * math.cos(math.radians(a)), y + 0.5 * math.sin(math.radians(a))), 0.11, fill=CRACK, color=CRACK, width=0.6)
        words(c, 12.25, y, t, pos="right", gap=0)
    says(c, 13.3, 0.25, "computed, with a round number")
