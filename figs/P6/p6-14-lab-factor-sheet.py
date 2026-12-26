"""P6, Chapter 14, fig:top-factor-sheet. The sheet of the lab, with 1000/T from zero on."""

from _p6_14 import BACK, ENERGY, FULL, graph, GREY, IODIDE, LN_A, log, measured, page, rect, SMALL, tint, words

from chb.figlib import figure


@figure("p6-14-lab-factor-sheet", size=(FULL, 3.6), kind="graph",
        alt="Squared paper with the logarithm of the rate constant from minus 16 to 30 against 1000/T from 0 to 2. Nine filled dots "
        "stand between 1.28 and 1.80. The left part up to 1.2 is empty.")
def f(c):
    page(c, FULL, 3.6)
    g = graph(c, (1.6, 1.35, 12.9, 8.3), (0, 2), (-20, 32), (0, 0.5, 1, 1.5, 2), range(-20, 31, 10), "1000 K/$T$",
              "$\\ln k_\\mathrm{r}$, with $k_\\mathrm{r}$ in L/(mol s)")
    for i in range(1, 20):
        c.segment(g(0.1 * i, -20), g(0.1 * i, 32), color=tint(GREY, 0.75), width=0.4, layer=BACK)
    for i in range(-18, 32, 2):
        c.segment(g(0, i), g(2, i), color=tint(GREY, 0.75), width=0.4, layer=BACK)
    points = [(1000 / t, log(k)) for t, k in IODIDE]
    assert len(points) == 9 and points and -16 < min(y for _, y in points) and max(y for _, y in points) < 1 and 20 < LN_A < 30
    measured(c, [g(*q) for q in points], r=0.09)
    rect(c, g(0.42, 0)[0], g(0, 3.2)[1], g(1.13, 0)[0], g(0, 6.8)[1], color="white", fill=None, width=0.1)
    words(c, *g(1.54, 6.2), "nine measured points", size=SMALL)
    words(c, *g(0.08, 29.2), "read $\\ln A$ on this axis", pos="right", size=SMALL, color=ENERGY)
    c.segment(g(0, -20), g(0, 32), color=ENERGY, width=1.8)
