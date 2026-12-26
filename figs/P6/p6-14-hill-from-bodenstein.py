"""P6, Chapter 14, fig:top-hill-from-bodenstein. The nine constants against 1/T with their line, and the count for balls."""

from _p6_14 import A_BALLS, curve, exp, FULL, graph, HILL, IODIDE, LN_A, log, log10, MANY, measured, page, R, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-hill-from-bodenstein", size=(FULL, 3.0), kind="graph",
        alt="Nine filled dots on a straight falling line, on powers of ten against 1000 over the temperature from 1.25 to 1.85. The "
        "slope is 185.7 kilojoules per mole. A dashed line runs above it, a factor of two higher.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.8, 1.35, 12.8, 6.7), (1.25, 1.85), (-7, -1), (1.3, 1.4, 1.5, 1.6, 1.7, 1.8), range(-7, 0), "1000 K/$T$",
              "$k_\\mathrm{r}$ in L/(mol s)", yticklabels=[f"$10^{{{p}}}$" for p in range(-7, 0)])
    found = lambda x, a=LN_A: (a - 1000 * HILL / R * x / 1000) / log(10)
    balls = lambda x: found(x, log(A_BALLS))
    curve(c, g, found, 1.26, 1.84, WAY, width=1.8)
    curve(c, g, balls, 1.26, 1.84, MANY, width=1.6, dash="dashed")
    measured(c, [g(1000 / t, log10(k)) for t, k in IODIDE], r=0.10)
    assert f"{A_BALLS / exp(LN_A):.1f}" == "2.1"
    words(c, *g(1.55, -2.7), "balls of 0.35 nm, same slope", pos="right", color=MANY)
    c.segment(g(1.55, -2.8), g(1.47, balls(1.47) + 0.08), color=MANY, width=0.6)
    words(c, *g(1.27, -5.7), "slope: 185.7 kJ/mol", pos="right", color=WAY)
    words(c, *g(1.27, -6.3), "$A = 4.4\\times10^{10}$ L/(mol s)", pos="right", color=WAY)
    words(c, *g(1.74, -4.1), "gap: a factor of 2", size=SMALL)
