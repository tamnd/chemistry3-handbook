"""P6, Chapter 1, fig:thr-one-move. One thing goes from a full state to an emptier one, and between two equal states."""

from _p6_01 import FULL, MANY, WAY, page, rect, ways, words

from chb.figlib import figure


@figure("p6-01-one-move", size=(FULL, 2.6), kind="drawing",
        alt="Left: a pile of 40 small squares and a pile of 10, with an arrow from the full pile to the other; the "
            "number of ways is multiplied by 40/11, or 3.64. Right: two piles of 25 with an arrow; the factor is "
            "25/26, or 0.96.")
def f(c):
    page(c, FULL, 2.6)
    assert round(40 / 11, 2) == 3.64 and round(25 / 26, 2) == 0.96 and ways(39, 11) * 11 == ways(40, 10) * 40
    A = 0.36
    for i, (n1, n2, top, low, val, s) in enumerate(((40, 10, 40, 11, "3.64", "more ways"), (25, 25, 25, 26, "0.96", "fewer ways"))):
        x0 = 0.5 + 6.9 * i
        for x, n in ((x0, n1), (x0 + 3.5, n2)):
            for k in range(n):
                u, v = x + A * (k % 5), 1.75 + A * (k // 5)
                last = k == n - 1 and x == x0
                rect(c, u, v, u + A - 0.05, v + A - 0.05, color=WAY, fill=WAY, k=0.3 if last else 0.82, width=0.6)
            c.segment((x - 0.1, 1.7), (x + 5 * A + 0.05, 1.7), width=1.0)
            words(c, x + 2.5 * A, 1.6, f"{n} things", pos="below")
        y1 = 1.75 + A * ((n1 - 1) // 5) + 0.16
        y2 = 1.75 + A * (n2 // 5) + 0.16
        c.arrow((x0 + 5 * A + 0.05, y1), (x0 + 3.5 + 0.1, max(y2, 1.75 + A * 2 + 0.2)), color=MANY, width=1.4)
        c.label((x0 + 2.65, 5.85), rf"\text{{factor }}\frac{{{top}}}{{{low}}} = {val}", pos="center", color=MANY)
        words(c, x0 + 2.65, 0.45, s, color=MANY)
