"""M1, Chapter 5, fig:flr-flory-under-1475. The measured distribution of SRM 1475 and the law with the same number average."""

import math

from _m1_05 import ONE, TWO, certificate, graph, page, per_decade, words

from chb.figlib import FULL, figure

UNIT, MN = 28.054, 18310


@figure("m1-05-flory-under-1475", size=(FULL, 3.0), kind="graph",
        alt="The mass for each factor of ten in percent against the molar mass from 1000 to 1,000,000 grams per mole, in factors of ten. The measured curve is a wide hill of 94 percent with its top near 27,000 grams per mole. The curve of the law is higher, 125 percent, with its top near 37,000, and it is narrower on both sides.")
def under(c):
    page(c, FULL, 3.0)
    f = graph(c, (3, 6), (0, 150), (1.2, 1.25, 12.6, 6.7), range(3, 7), range(0, 151, 50), "molar mass, g/mol", "mass for each factor of ten, percent", xl=["1000", "10{,}000", "100{,}000", "1{,}000{,}000"])
    t = certificate()
    strips = [((a[0] + b[0]) / 2, (b[1] - a[1]) / (b[0] - a[0])) for a, b in zip(t, t[1:])]
    top = max(strips, key=lambda s: s[1])
    assert 94 < top[1] < 95 and abs(top[0] - 4.427) < 0.01
    c.path([f(u, v) for u, v in strips if 3 <= u <= 6], color=ONE, width=1.9)
    xn = MN / UNIT
    f.curve(lambda u: per_decade(xn, 10 ** u / UNIT), color=TWO, dash="dashed", width=1.8, n=400)
    assert abs(per_decade(xn, 2 * xn) - 124.6) < 0.5
    words(c, *f(4.9, 118), "the law, same number average", pos="right", colour=TWO)
    words(c, *f(3.62, 62), "measured", pos="left", colour=ONE)
    assert math.isclose(t[-1][1], 100, abs_tol=0.01)
