"""T6, Chapter 13, section 1. Two plants to compare."""

from _t6 import REAL, TUBE, page, plot, ring, says, words

from chb.figlib import FULL, figure

H = 2.45


@figure("t6-13-check-same-half-life", size=(FULL, H), kind="graph",
        alt="Conversion of two plants on day 0 and on day 100, joined by lines. Plant P falls from 95.0 to 77.7 percent, plant Q from 99.8 to 84.4 percent. The points are open rings, because the numbers are invented.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (2.6, 1.15, 8.9, 5.2), (-10, 110), (60, 100), (0, 100), (60, 70, 80, 90, 100), "", r"conversion, \%", grid=True, tick=lambda u: f"day {u}")
    for name, u, v, col in (("P", 95.0, 77.7, TUBE), ("Q", 99.8, 84.4, REAL)):
        c.path([at(0, u), at(100, v)], color=col, width=2.0, dash="solid" if name == "P" else "dashed")
        for t, w in ((0, u), (100, v)):
            ring(c, *at(t, w), col, r=0.11)
        words(c, at(110, v)[0] + 0.1, at(0, v)[1], f"plant {name}: {u} to {v}", pos="right")
    says(c, 13.35, 0.2, "invented numbers; the axis begins at 60")
