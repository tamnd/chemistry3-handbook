"""Q2, Chapter 11, fig:chg-highest. The highest filled level against the measured price of the first electron."""

from _q2_11 import BACK, FORMULA, FULL, GREY, HF, HYBRID, PRICE, SMALL, computed, graph, levels, page, spread, words

from chb.figlib import figure


@figure("q2-11-highest-level-and-electron-out", size=(FULL, 3.1), kind="graph",
        alt="A graph with a line of equal values and two sets of open rings for ten molecules. The grey rings of Hartree-Fock lie near the line, most of them over it. The blue rings of "
            "B3LYP lie far below it, in a row that goes along with the line.")
def fig(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.3, 1.25, 13.0, 6.85), (10, 16.2), (6, 18), range(10, 17), range(6, 19, 2), "measured, eV", "highest filled level with its sign turned, eV")
    c.segment(f(10, 10), f(16.2, 16.2), color=GREY, width=1.0, dash="dashed")
    p = sorted(PRICE, key=PRICE.get)
    x = [f(PRICE[s], 0)[0] for s in p]
    for s, u in zip(p, spread(x, 0.86)):
        a, b = f(PRICE[s], -levels(s, "HF")[0]), f(PRICE[s], -levels(s, "B3LYP")[0])
        c.segment(a, b, color=GREY, width=0.4, layer=BACK)
        computed(c, [a], color=HF)
        computed(c, [b], color=HYBRID)
        words(c, u, 1.5, rf"$\mathrm{{{FORMULA[s]}}}$", size=SMALL)
    words(c, 1.6, 6.5, "Hartree-Fock", pos="right", color=HF)
    words(c, 12.8, f(0, 8.9)[1], "B3LYP", pos="left", color=HYBRID)
