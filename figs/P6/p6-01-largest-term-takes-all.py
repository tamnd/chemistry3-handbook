"""P6, Chapter 1, fig:thr-largest-term. The part of the whole logarithm that the largest term holds."""

from _p6_01 import BACK, FACTOR, FULL, MANY, ln_ways, log, page, pl, tint, words

from chb.figlib import figure


@figure("p6-01-largest-term-takes-all", size=(FULL, 2.6), kind="graph",
        alt="Points for 10, 100, 1000 and 10 000 squares at 79.8, 96.3, 99.5 and 99.93 percent. A shaded region "
            "between a rising curve and the line at 100 percent shows where the bound allows them.")
def f(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (1, 4), (60, 100), box=(1.5, 1.3, 11.6, 5.6))
    f.axes("", "", xticks=(1, 2, 3, 4), xticklabels=["10", "100", "1000", "10^4"], yticks=(60, 70, 80, 90, 100), over=0.2)
    words(c, 1.5, 6.05, "logarithm of the largest term, in \\% of the whole", pos="right")
    words(c, 6.5, 0.35, "number of squares")
    xs = [1 + 3 * k / 120 for k in range(121)]
    low = [100 * (1 - log(10**x + 1) / (10**x * log(2))) for x in xs]
    pts = [f(x, y) for x, y in zip(xs, low)]
    c.path(pts + [f(4, 100), f(1, 100)], closed=True, color=None, fill=tint(FACTOR, 0.84), layer=BACK)
    c.path(pts, color=FACTOR, width=1.1)
    c.segment(f(1, 100), f(4, 100), color=FACTOR, width=1.1)
    part = [100 * ln_ways(n // 2, n // 2) / (n * log(2)) for n in (10, 100, 1000, 10000)]
    assert [round(q, 1) for q in part[:3]] == [79.8, 96.3, 99.5] and round(part[3], 2) == 99.93, part
    for x, q, s in zip((1, 2, 3, 4), part, ("79.8 \\%", "96.3 \\%", "99.5 \\%", "99.93 \\%")):
        c.point(f(x, q), color=MANY, r=2.5)
        pos = {1: "above right", 2: "left", 3: "below right", 4: "below left"}[x]
        words(c, *(f(x, q) + ((0, 0) if x < 3 else (0, -0.1))), s, pos=pos, gap=5, color=MANY)
    words(c, *f(1.75, 74), "shaded: allowed by the two bounds", pos="right", color=FACTOR)
