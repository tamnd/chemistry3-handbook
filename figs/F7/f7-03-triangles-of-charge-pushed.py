"""F7, Chapter 3, fig:fbd-triangles. A honeycomb of charges at rest and under a push."""

import math

from _f7_03 import charge, honeycomb, page, pressed

from chb.figlib import FULL, figure


@figure("f7-03-triangles-of-charge-pushed", size=(FULL, 2.9), kind="particles",
        alt="Two pictures of a honeycomb with plus and minus in turn. Left at rest: three equal arrows go from the plus in the middle to its neighbours, one up and two down to the sides, and their sum is zero. Right pressed from above and below: the honeycomb is wider and flatter, the two lower arrows lie flatter, and at each plus a small orange arrow up is left.")
def triangles(c):
    page(c, FULL, 2.9)
    keep, r = set(honeycomb(60)), 0.98
    assert (0, 0, 1) in keep
    for x, alpha, words in ((3.2, 60, "at rest"), (10.05, 70, "under a push")):
        places = honeycomb(alpha, keep)
        put = lambda p, x=x: (x + r * p[0], 4.0 + r * p[1])
        for (i, j, s), p in places.items():
            for (k, m, t), q in places.items():
                if s > 0 > t and abs(math.dist(p, q) - 1) < 1e-9:
                    c.segment(put(p), put(q), color="light", width=1.4)
        left = 1 - 2 * math.cos(math.radians(alpha))
        assert abs(left - (0 if alpha == 60 else 0.316)) < 1e-3
        for (i, j, s), p in places.items():
            charge(c, put(p), s, 0.19)
            if s > 0 and left > 0.01 and (i, j) != (0, 0):
                c.arrow((put(p)[0] + 0.3, put(p)[1] - 0.16), (put(p)[0] + 0.3, put(p)[1] - 0.16 + r * left * 1.6), color="#B45309", width=2.2)
        a = math.radians(alpha)
        for d in ((0, 1), (math.sin(a), -math.cos(a)), (-math.sin(a), -math.cos(a))):
            c.arrow(put((0.2 * d[0], 0.2 * d[1])), put((0.77 * d[0], 0.77 * d[1])), color="ink", width=1.9)
        c.text((x, 0.85), words)
        c.label((x, 0.35), r"\text{sum} = 0" if left < 0.01 else rf"\text{{sum}} = {left:.3f}", pos="center", size="small", color="ink" if left < 0.01 else "#B45309")
    pressed(c, 10.05, 1.3, 6.35)
