"""P7, Chapter 11, fig:imp-summary-map. The way through the chapter."""

from _p7 import OXIDIZED, page
from _p7_11 import METAL, WATER
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-11-summary-map", size=(FULL, 3.55), kind="map",
        alt="Boxes from above to below: a small wave of voltage, a wave of current with height and delay, one point for each frequency, the curve. From the curve three arrows go to: start, the liquid; arc, the step beside the layer; line, the walk. "
            "All three lead to the question which part is slow. Boxes at the right say what comes from outside: whether half the wave gives the same point; the area; the frequency at the top; a second reason for each name.")
def summary(c):
    page(c, FULL, 3.55)
    x, r = 4.2, 11.2
    a = box(c, x, 8.45, 5.4, 0.72, "a small wave of voltage", strong=True)
    b = box(c, x, 7.1, 5.4, 0.72, "a current: height and delay")
    d = box(c, x, 5.75, 5.4, 0.72, "one point for each frequency")
    e = box(c, x, 4.4, 5.4, 0.72, "a curve, from fast to slow", strong=True)
    parts = [box(c, 1.5 + 2.7 * k, 2.6, 2.4, 1.15, lines, colour=ink) for k, (lines, ink) in
             enumerate(((("start:", "the liquid"), WATER), (("arc: the step", "and the layer"), OXIDIZED), (("line:", "the walk"), METAL)))]
    z = box(c, x, 0.65, 5.4, 0.72, "which part is slow?", strong=True)
    for p, q in ((a, b), (b, d), (d, e)):
        link(c, p, q)
    for p in parts:
        link(c, e, p)
        link(c, p, z)
    for y, lines, to in ((7.775, ("half the wave:", "the same point?"), b), (5.75, ("the area", "of the electrode"), d), (4.4, ("the frequency", "at the top"), e), (2.6, ("a second reason", "for each name"), parts[2])):
        q = box(c, r, y, 3.9, 1.1, lines, colour="ink")
        c.arrow((r - 2.0, y), (to[0] + to[2] / 2 + 0.05, y if to is not b else 7.2), width=0.8, dash="dashed")
        del q
