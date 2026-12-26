"""B3, Chapter 12, fig:pcr-three-views. PCR for the eye, as molecules and on paper. The curve is glass D3 of data/B3/real-curves."""

from _b3 import GREY, page
from _b3_01 import lines, panel, plot, words
from _b3_12 import CURVES, LONG_ONE, OLD, TO_LEFT, TO_RIGHT, rungs, tube, way
from chb.figlib import FULL, figure


@figure("b3-12-three-views-pcr", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a small tube with a clear liquid, and after many cycles the same tube glows green. The molecules: two long strands lie apart, a short primer sits on each of them, and a new strand grows from each primer. On paper: the light against the cycle stays flat for twenty cycles, then climbs and bends over.")
def three_views(c):
    page(c, FULL, 2.7)
    for a, b, title in ((0.1, 3.9, "for the eye"), (4.1, 9.0, "the molecules"), (9.2, 13.5, "on paper")):
        panel(c, a, 0.1, b, 6.75, GREY, 0.96)
        words(c, (a + b) / 2, 6.4, title)
    tube(c, 1.15, 2.3)
    tube(c, 2.85, 2.3, glow=0.75)
    lines(c, 1.15, 1.8, ["first", "cycle"])
    lines(c, 2.85, 1.8, ["after many", "cycles"])
    way(c, 4.5, 8.6, 5.1, OLD)
    way(c, 8.6, 4.5, 1.9, OLD, under=True)
    rungs(c, 5.4, 8.1, 4.75, 5.05)
    way(c, 8.1, 5.4, 4.68, LONG_ONE, under=True)
    way(c, 8.1, 7.4, 4.68, TO_LEFT, under=True)
    rungs(c, 5.0, 7.7, 1.98, 2.28)
    way(c, 5.0, 7.7, 2.34, LONG_ONE)
    way(c, 5.0, 5.7, 2.34, TO_RIGHT)
    words(c, 7.75, 4.25, "primer", colour=TO_LEFT)
    words(c, 5.35, 2.85, "primer", colour=TO_RIGHT)
    words(c, 6.55, 3.55, "the new strands")
    c.arrow((6.55, 3.8), (6.3, 4.5), color=GREY, width=0.8)
    c.arrow((6.55, 3.3), (6.8, 2.6), color=GREY, width=0.8)
    words(c, 6.55, 5.6, "old strand")
    words(c, 6.55, 1.35, "old strand")
    at = plot(c, 10.0, 1.5, 3.2, 3.9, (0, 40), (0, 1.1), [0, 20, 40], [0, 0.5, 1], "cycle", "light", grid=False)
    c.path([at(k + 1, v) for k, v in enumerate(CURVES["D3"])], color="#15803D", width=1.8)
