"""M1, Chapter 8, fig:cei-monomer-left. Free styrene in balance with living chains, from 25 to 400 degrees Celsius."""

from _m1_08 import FULL, ONE, PURE, W, dot, drops, figure, graph, left, math, page, words


def conc(t):
    return PURE * left(t)


ROWS = (25, 100, 200, 300)
assert [f"{conc(t):.1e}" for t in ROWS] == ["1.3e-06", "3.7e-04", "4.4e-02", "9.8e-01"]


@figure("m1-08-monomer-left", size=(FULL, 3.0), kind="graph",
        alt="Free monomer in moles per litre, on a scale in steps of ten, against temperature from 0 to 400 degrees Celsius. The line climbs from about one millionth at 25 degrees over 0.044 at 200 degrees to about 1 at 300 degrees and 8.7 at 400 degrees. It is steep at first and then flatter.")
def f(c):
    page(c, FULL, 3.0)
    box = (1.7, 1.15, W - 0.5, 6.95)
    g = graph(c, (0, 420), (-7, 1.4), box, [0, 100, 200, 300, 400], list(range(-7, 2)), "temperature, °C", "free monomer, mol/L",
              yl=[f"$10^{{{k}}}$" if k else "$1$" for k in range(-7, 1)] + ["$10$"])
    c.path([g(t, math.log10(conc(t))) for t in range(12, 401, 4)], color=ONE, width=1.9)
    drops(c, g(0, math.log10(PURE)), g(420, math.log10(PURE)), "ink")
    words(c, *(g(6, math.log10(PURE)) + (0, 0.27)), "the pure liquid, 8.7", "ink", "right")
    for t, text in zip(ROWS, ("0.0000013", "0.00037", "0.044", "0.98"), strict=True):
        p = g(t, math.log10(conc(t)))
        dot(c, p)
        words(c, p[0] + 0.25, p[1] - 0.2, text, "ink", "right")
    dot(c, g(400, math.log10(PURE)), "open")
    words(c, *(g(400, math.log10(PURE)) + (-0.15, -0.45)), "ceiling", "ink")
