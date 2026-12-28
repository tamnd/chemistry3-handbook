"""T6, Chapter 2, fig:rfd-dye-data. Table 1 of the paper on the dye (data/P4/crystal-violet-2020): the constants, a line and a power through the three at 21 degrees, and the space time of a tank for 90 percent by each law."""

import math

from _t6 import BACK, GREY, REMOVED, curve, dot, mol, page, plot, rect, says, tint, words
from _t6_02 import ONE, TWO, dye, line, same

from chb.figlib import FULL, figure


@figure("t6-02-dye-data", size=(FULL, 3.5), kind="graph",
        alt="On the left the constant against hydroxide: three filled dots for 21 degrees and two filled squares for 6 degrees. A "
            "plain line and a dashed power curve pass through the three dots. On the right the space time against hydroxide. In the "
            "grey part both laws agree. At 0.002 they give 108 and 161 minutes, at 0.10 they give 8.1 and 10.9.")
def views(c):
    page(c, FULL, 3.5)
    rows = dye()
    warm = [(x, k) for t, x, k in rows if t == 21]
    cold = [(x, k) for t, x, k in rows if t == 6]
    b, a, _ = line(warm)
    m, lk, _ = line([(math.log(x), math.log(k)) for x, k in warm])
    same(a, 0.063, 3)
    same(b, 10.4, 1)
    same(m, 0.69, 2)
    same(math.exp(lk), 4.06, 2)
    f1, f2 = lambda x: a + b * x, lambda x: math.exp(lk) * x ** m
    at = plot(c, (1.2, 1.95, 6.3, 6.8), (0, 0.028), (0, 0.36), (0, 0.01, 0.02), (0, 0.1, 0.2, 0.3), "hydroxide, mol/L", "constant, 1/min", tick=lambda u: f"{u:g}", ytick=lambda v: f"{v:g}")
    curve(c, at, f1, 0, 0.028, colour=ONE, width=1.4)
    curve(c, at, f2, 0.00001, 0.028, colour=TWO, width=1.4, dash="dashed")
    for x, k in warm:
        dot(c, *at(x, k))
    for x, k in cold:
        p = at(x, k)
        rect(c, p[0] - 0.09, p[1] - 0.09, p[0] + 0.09, p[1] + 0.09, fill=REMOVED, colour=REMOVED)
    words(c, *at(0.0165, 0.29), "21 °C", pos="left")
    words(c, *at(0.0235, 0.14), "6 °C", colour=REMOVED)
    L = math.log10
    at = plot(c, (8.2, 1.95, 12.7, 6.8), (L(0.0018), L(0.11)), (L(6), L(200)), [L(v) for v in (0.002, 0.01, 0.1)], [L(v) for v in (10, 30, 100)], "hydroxide, mol/L", "tank for 90 percent, min", tick=lambda u: f"{10 ** u:g}", ytick=lambda v: f"{10 ** v:.0f}")
    (xa, _), (xb, _) = at(L(0.008), 0), at(L(0.024), 0)
    c.polygon([(xa, 1.95), (xb, 1.95), (xb, 6.8), (xa, 6.8)], fill=tint(GREY, 0.82), color=None, width=0, layer=BACK)
    curve(c, at, lambda u: L(9 / f1(10 ** u)), L(0.0019), L(0.105), colour=ONE, width=1.4)
    curve(c, at, lambda u: L(9 / f2(10 ** u)), L(0.0019), L(0.105), colour=TWO, width=1.4, dash="dashed")
    for x, t1, t2 in ((0.002, 108, 161), (0.1, 8.1, 10.9)):
        same(9 / f1(x), t1, 1 if x > 0.01 else 0)
        same(9 / f2(x), t2, 1 if x > 0.01 else 0)
    words(c, xa + 0.65, 2.4, "measured", colour="mutedtext")
    c.segment((1.4, 0.35), (2.2, 0.35), color=ONE, width=1.4)
    words(c, 2.35, 0.35, "a line with a foot", pos="right", colour=ONE, gap=0)
    c.segment((5.5, 0.35), (6.3, 0.35), color=TWO, width=1.4, dash="dashed")
    words(c, 6.45, 0.35, "a power", pos="right", colour=TWO, gap=0)
    says(c, 13.2, 0.35, "measured constants")
