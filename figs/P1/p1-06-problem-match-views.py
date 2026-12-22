"""P1, Chapter 6, fig:orb-problem-match-views. Three radial graphs with no scale and three slices, for a problem: which belong
together? The graphs a, b, c are 3d, 2s and 3p; the slices 1, 2, 3 are 2s, 3p and 3d."""

import math

from _p1_06 import page, speckle
from _p1_06d import MINUS, PLUS, shell, slice_dots

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GRAPHS = (("a", 3, 2, 1300), ("b", 2, 0, 750), ("c", 3, 1, 1300))
SLICES = (("1", 2, 0, 0, 600), ("2", 3, 1, 0, 1080), ("3", 3, 2, -1, 1080))
X = (2.4, 6.9, 11.4)


@figure("p1-06-problem-match-views", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="Above, three graphs of dots in a shell against the distance, with no numbers. a: one hill that starts slowly. b: a tiny hill close to "
            "the nucleus and then a high one. c: a low hill, a point where the curve touches zero, and a high broad hill. Below, three "
            "slices: 1 is round with a ring, 2 has two halves with a smaller inner part each, 3 has four leaves.")
def match(c):
    page(c, 13.46, 7.6)
    for x, (word, n, l, far) in zip(X, GRAPHS):
        top = max(shell(n, l, r) for r in range(1, far))
        f = ph.Frame(c, (0, far), (0, 1.15), box=(x - 1.6, 4.6, x + 1.6, 6.9))
        f.axes("", "", xticks=(), yticks=())
        f.curve(lambda r, n=n, l=l, top=top: shell(n, l, r) / top, 0, far, color="#1D4ED8", width=1.6)
        c.text((x - 1.95, 6.8), word, pos="center", gap=0)
    c.text((X[1], 4.25), "distance from the nucleus", pos="center", gap=0, size="footnotesize")
    for x, (word, n, l, m, edge) in zip(X, SLICES):
        s = 1.55 / edge
        for sign, colour in ((1, PLUS), (-1, MINUS)):
            speckle(c, ((x + s * a, 1.95 + s * b) for a, b, q in slice_dots(n, l, m, 1100, seed=9) if q == sign and math.hypot(a, b) < edge),
                    colour=colour, size=0.9)
        c.text((x - 1.95, 3.2), word, pos="center", gap=0)
