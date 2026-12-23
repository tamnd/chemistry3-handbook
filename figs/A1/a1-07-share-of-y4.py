"""A1, Chapter 7, fig:edt-share. The share of Y4- in the free EDTA against the pH, in powers of ten and on an ordinary axis."""

import math

from _a1_07 import ANALYTE, STRUT, TITRANT, alpha, dot, draw, graph, page

from chb.figlib import FULL, figure

PTS = [(k / 10, alpha(k / 10)) for k in range(20, 141)]
assert f"{1 / alpha(4) / 1e6:.0f}" in ("264", "265") and f"{alpha(10):.3f}" == "0.365" and alpha(8) < 0.006


@figure("a1-07-share-of-y4", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of Y4- against the pH, two times. On the axis in powers of ten it rises from about ten to the minus 13 at pH 2 over 3.8 in a thousand million at pH 4 to 0.365 at pH 10 and then to one. "
            "On the ordinary axis the curve lies on zero up to pH 8 and rises to one between pH 9 and 12.")
def share(c):
    page(c, FULL, 2.6)
    xs = range(2, 15, 4)
    f = graph(c, (2, 14), (-14, 0), (1.35, 1.1, 7.6, 5.5), range(2, 15, 2), range(-14, 1, 2), x="pH", y="share of the EDTA without a metal",
              yl=["$10^{%d}$" % k if k else "1" for k in range(-14, 1, 2)])
    draw(c, f, [(p, math.log10(a)) for p, a in PTS], ANALYTE)
    for p, words, dx, dy, side in ((4, "1 of 260 million", 0.25, -0.35, "right"), (10, "0.365", 0.2, -0.4, "right")):
        q = f(p, math.log10(alpha(p)))
        dot(c, q, TITRANT)
        c.text((q[0] + dx, q[1] + dy), STRUT + words, pos=side, gap=0, color=TITRANT)
    g = graph(c, (2, 14), (0, 1), (9.0, 1.1, 13.1, 5.5), xs, (0, 0.5, 1), x="pH", y="the same, ordinary axis", yl=["0", "0.5", "1"])
    draw(c, g, PTS, ANALYTE)
    c.text((g(5, 0)[0], g(5, 0.17)[1]), STRUT + "nothing to see", color="mutedtext")
    c.arrow((g(5, 0)[0], g(5, 0.12)[1]), (g(5, 0)[0], g(5, 0.02)[1]), width=0.8, color="mutedtext")
    dot(c, g(10, alpha(10)), TITRANT)
