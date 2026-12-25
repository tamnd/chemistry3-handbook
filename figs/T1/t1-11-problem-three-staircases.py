"""T1, Chapter 11, problem. The lines of three plants, without their staircases."""

from _t1 import BACK, page, words
from _t1_02 import card
from _t1_11 import REACT

from chb.figlib import FULL, figure

H = 2.75
LINES = (("A", 10, 0.5), ("B", 2, 0.9), ("C", 2, 1.25))


@figure("t1-11-problem-three-staircases", size=(FULL, H), kind="graph",
        alt="Three graphs with squares, guess from 0 to 20 to the right and what comes back from 0 to 20 upwards, one line for each 2. A dashed line shows equal numbers. A: a line from 10 at the left edge to 20 at the right edge. B: a line from 2 to 20. C: a line from 2 that is steeper than the dashed line and leaves the picture at 14.4.")
def way(c):
    page(c, FULL, H)
    s = 0.158
    for k, (name, b, q) in enumerate(LINES):
        x0 = 0.1 + 4.48 * k
        card(c, x0, 0.15, x0 + 4.3, 6.8)
        words(c, x0 + 0.35, 6.45, name)
        words(c, x0 + 2.55, 6.4, "comes back", colour="mutedtext")

        def at(u, v):
            return x0 + 0.85 + s * u, 1.2 + 0.235 * v

        for v in range(0, 21, 2):
            c.segment(at(0, v), at(20, v), color="light", width=0.6, layer=BACK)
            c.segment(at(v, 0), at(v, 20), color="light", width=0.6, layer=BACK)
        for v in (0, 10, 20):
            words(c, at(v, 0)[0], 0.93, str(v))
            words(c, at(0, 0)[0] - 0.1, at(0, v)[1], str(v), pos="left", gap=0)
        c.segment(at(0, 0), at(20, 0), width=1.0)
        c.segment(at(0, 0), at(0, 20), width=1.0)
        c.segment(at(0, 0), at(20, 20), color="muted", width=1.3, dash="dashed")
        end = min(20, (20 - b) / q)
        c.segment(at(0, b), at(end, b + q * end), color=REACT, width=2.0)
        words(c, at(10, 0)[0], 0.48, "guess", colour="mutedtext")
