"""Q2, Chapter 11, fig:chg-highest-level. The highest filled level of ten molecules by two methods beside the measured price of the first electron."""

from _q2_11 import BACK, FORMULA, FULL, GREY, HF, HYBRID, MEASURED, graph, measured, page, price, triangle, words

from chb.figlib import figure


@figure("q2-11-highest-level-and-price", size=(FULL, 3.5), kind="graph",
        alt="Ten rows, one for each molecule, over a scale from 6 to 18 electronvolt. A filled circle is the measured price. The grey triangle of Hartree-Fock stands near it, "
            "mostly to the right. The blue triangle of B3LYP stands far to the left in every row.")
def fig(c):
    page(c, FULL, 3.5)
    t = price()
    order = sorted(t, key=lambda n: t[n][2])
    f = graph(c, (1.8, 1.15, 12.9, 7.9), (6, 19), (0, 10), [6, 8, 10, 12, 14, 16, 18], [], "energy / eV", "")
    for i, n in enumerate(order):
        hf, b3, m, _ = t[n]
        y = 9.5 - i
        c.segment(f(6, y), f(19, y), color="#E5E7EB", width=0.5, layer=BACK)
        words(c, 1.6, f(6, y)[1], rf"$\mathrm{{{FORMULA[n]}}}$", pos="left", gap=0)
        c.segment(f(b3, y), f(m, y), color=HYBRID, width=0.8, layer=BACK)
        c.segment(f(hf, y), f(m, y), color=GREY, width=0.8, layer=BACK)
        triangle(c, f(hf, y), color=HF)
        triangle(c, f(b3, y), color=HYBRID)
        measured(c, [f(m, y)], color=MEASURED)
    for x, s, k in ((7.2, "B3LYP", HYBRID), (12.0, "measured", MEASURED), (16.2, "HF", HF)):
        words(c, f(x, 0)[0], 8.45, s, color=k)
