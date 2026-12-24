"""P6, Chapter 4, fig:mon-sum-area. A sum of bars comes close to an area, the still picture of the moving figure."""

from _p6_04 import FACTOR, FILL, FULL, SMALL, exp, graph, page, pi, sqrt, tint, words

from chb.figlib import figure

ROWS = ((1.0, 3, (0, 1, 2, 3), "0.386", "0.886"), (0.1, 9, (0, 3, 6, 9), "2.302", "2.802"), (0.01, 30, (0, 10, 20, 30), "8.362", "8.862"))


@figure("p6-04-sum-becomes-area", size=(FULL, 2.8), kind="graph",
        alt="Three graphs with bars under half a bell. For a = 1 there are three bars, and much of the area is empty: sum "
            "0.386, area 0.886. For a = 0.1 there are nine: 2.302 and 2.802. For a = 0.01 thirty narrow steps nearly fill "
            "the area: 8.362 and 8.862.")
def f(c):
    page(c, FULL, 2.8)
    for i, (a, last, ticks, s, area) in enumerate(ROWS):
        x = 0.95 + 4.45 * i
        f = graph(c, (x, 1.95, x + 3.3, 5.6), (0, last), (0, 1.0), ticks, (0, 0.5, 1), "", rf"$a = {a:g}$", grid=False)
        assert f"{sum(exp(-a * j * j) for j in range(1, 400)):.3f}" == s and f"{0.5 * sqrt(pi / a):.3f}" == area
        for j in range(1, last + 1):
            p, q = f(j - 1, 0), f(j, exp(-a * j * j))
            c.path([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], closed=True, color=FACTOR, width=0.6, fill=tint(FACTOR, 0.7),
                   layer=FILL)
        f.curve(lambda v: exp(-a * v * v), 0, last, color=FACTOR, width=1.8)
        words(c, x + 1.65, 1.2, "number $j$", size=SMALL)
        words(c, x + 1.65, 0.68, f"sum of the bars {s}", size=SMALL, color=FACTOR)
        words(c, x + 1.65, 0.26, f"area {area}", size=SMALL)
