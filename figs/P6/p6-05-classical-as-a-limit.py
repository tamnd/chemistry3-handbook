"""P6, Chapter 5, fig:stp-classical. The sum over a ladder as bars, and the area under the curve."""

from _p6_05 import FACTOR, FULL, MANY, exp, graph, page, rect, words

from chb.figlib import figure


@figure("p6-05-classical-as-a-limit", size=(FULL, 2.8), kind="graph",
        alt="Left, five characteristic temperatures: eighteen bars that fall slowly, and a curve through their left corners; the "
            "bars are worth 5.52 and the area 5. Right, 0.3 of the characteristic temperature: one bar of height 1 and a bar of "
            "0.04, while the curve falls inside the first bar; the bars are worth 1.04 and the area 0.30.")
def f(c):
    page(c, FULL, 2.8)
    for x0, x1, t, n, ticks, s in ((1.2, 7.4, 5, 18, [0, 5, 10, 15], r"$T = 5\,\theta_\mathrm{v}$"),
                                   (9.0, 12.9, 0.3, 4, [0, 1, 2, 3, 4], r"$T = 0.3\,\theta_\mathrm{v}$")):
        g = graph(c, (x0, 1.25, x1, 6.0), (0, n), (0, 1.12), ticks, [0, 0.5, 1], "rung $v$", "factor")
        for v in range(n):
            if exp(-v / t) > 0.004:
                rect(c, *g(v, 0), *g(v + 1, exp(-v / t)), color=FACTOR, fill=FACTOR, k=0.72, width=0.7)
        g.curve(lambda x: exp(-x / t), 0, n, color=MANY, width=1.7)
        q = 1 / (1 - exp(-1 / t))
        words(c, g(n, 0)[0], g(0, 1.0)[1] + 0.1, s, pos="left")
        words(c, g(n, 0)[0], g(0, 0.84)[1] + 0.05, f"bars: {q:.2f}", pos="left", color=FACTOR)
        words(c, g(n, 0)[0], g(0, 0.69)[1] + 0.05, f"area: {t:.2f}", pos="left", color=MANY)
