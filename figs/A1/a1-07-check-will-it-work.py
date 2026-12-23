"""A1, Chapter 7, fig:edt-check-works. Magnesium at three pH values, for the check. A is pH 9, B is pH 10, C is pH 7."""

from _a1_07 import ANALYTE, INDICATOR, PRODUCT, STRUT, curve, draw, graph, logk, page

from chb.figlib import FULL, figure

ROWS = (("A", 9, PRODUCT, "dashed"), ("B", 10, ANALYTE, "solid"), ("C", 7, INDICATOR, "dash dot"))
assert [f"{logk('Mg', p):.1f}" for _, p, _, _ in ROWS] == ["7.5", "8.4", "5.5"]


@figure("a1-07-check-will-it-work", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three curves of pMg against the volume of EDTA. At 25 mL curve A stands at 7.5, curve B at 8.4 and curve C at 5.5. B has the highest cliff at 12.5 mL, and C has nearly none.")
def works(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 25), (2, 9), (1.0, 1.1, 11.8, 5.5), range(0, 26, 5), range(2, 10), x="volume of EDTA in mL", y="pMg")
    for name, p, colour, dash in ROWS:
        k = logk("Mg", p)
        draw(c, f, curve(k), colour, 2.4, dash)
        c.text((12.05, f(0, k)[1]), STRUT + name, pos="right", gap=0, color=colour)
