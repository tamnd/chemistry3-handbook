"""P6, Chapter 2, fig:bol-share-for-one-unit. The share for one unit from both steps, for 10 to 1000 molecules."""

from _p6_02 import FACTOR, FULL, MANY, MARK, WAY, exp, ln_ways, math, page, pl, rect, sqrt, words

from chb.figlib import figure

def means(n):
    """The mean numbers on the three levels, over all ways of n molecules with n units."""
    rows = [(d, ln_ways(*d)) for d in ((2 * u, n - 3 * u, u) for u in range(n // 3 + 1))]
    top = max(v for _, v in rows)
    weight = [exp(v - top) for _, v in rows]
    return [sum(g * d[i] for (d, _), g in zip(rows, weight)) / sum(weight) for i in range(3)]


@figure("p6-02-share-for-one-unit", size=(FULL, 2.7), kind="graph",
        alt="Two rows of points against the number of molecules from 10 to 1000. The points from the first step "
            "fall from 0.870 to 0.794, those from the second step rise from 0.758 to 0.793. Both come to a dashed "
            "line at 0.7937.")
def f(c):
    page(c, FULL, 2.7)
    limit = 0.5 ** (1 / 3)
    f = pl.Frame(c, (1, 3), (0.74, 0.88), box=(1.5, 1.35, 9.3, 5.8))
    f.axes("", "", xticks=(1, 1.477, 2, 2.477, 3), xticklabels=["10", "30", "100", "300", "1000"], yticks=(0.75, 0.80, 0.85),
           yticklabels=["0.75", "0.80", "0.85"], over=0.2)
    c.segment(f(1, limit), f(3, limit), color=FACTOR, dash="dashed", width=1.3)
    told = {10: (0.870, 0.758), 30: (0.814, 0.784), 100: (0.800, 0.791), 1000: (0.7943, 0.7934)}
    for n in (10, 20, 30, 50, 100, 200, 300, 1000):
        low, mid, up = means(n)
        a, b = mid / low, sqrt(up / mid)
        if n in told:
            assert abs(a - told[n][0]) < 0.0006 and abs(b - told[n][1]) < 0.0006, (n, a, b)
        c.circle(f(math.log10(n), a), 0.09, color=WAY, width=0.6, fill=WAY, layer=MARK)
        x, y = f(math.log10(n), b)
        rect(c, x - 0.085, y - 0.085, x + 0.085, y + 0.085, color=MANY, fill=MANY, k=0.75, layer=MARK)
    words(c, 5.4, 0.45, "molecules")
    words(c, 0.5, 6.35, "share left after one unit", pos="right")
    c.circle((9.9, 4.9), 0.09, color=WAY, width=0.6, fill=WAY)
    words(c, 10.1, 4.9, "from 0 to 1", pos="right", color=WAY)
    rect(c, 9.81, 2.01, 9.99, 2.19, color=MANY, fill=MANY, k=0.75)
    words(c, 10.1, 2.1, "from 1 to 3", pos="right", color=MANY)
    c.segment((9.65, 3.05), (10.0, 3.05), color=FACTOR, dash="dashed", width=1.3)
    words(c, 10.1, 3.05, "no end: 0.7937", pos="right", color=FACTOR)
