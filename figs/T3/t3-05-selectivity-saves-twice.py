"""T3, Chapter 5, fig:cbr-saves-twice. Side product and lost solvent at 90 and at 98 percent."""

from _t3 import GONE, STRUT, WATER, page, says
from _t3_05 import Paper, bar, beside, side

from chb.figlib import figure


@figure("t3-05-selectivity-saves-twice", size=(5.3, 2.1), kind="graph", aspect="auto",
     alt="Two bars. At a selectivity of 0.90 there are 0.11 kg of side product and 0.56 kg of lost solvent for one kilogram of product, 0.67 together. At 0.98 there are 0.02 and 0.10, 0.12 together.")
def twice(c):
    page(c, 5.3, 2.1)
    p = Paper(c, (2.4, 12.0), (1.35, 4.0), (0, 0.8), (2, 0))
    p.bottom((0, 0.2, 0.4, 0.6, 0.8), "kilograms for 1 kg of product", grid=True)
    k = p.at(1, 0)[0] - p.at(0, 0)[0]
    for i, s in enumerate((0.90, 0.98)):
        q, a, b = p.at(0, i + 0.5), side(s) * k, 5 * side(s) * k
        bar(c, q[0], q[1] - 0.32, a, 0.64, GONE, hatch=True)
        bar(c, q[0] + a, q[1] - 0.32, b, 0.64, WATER)
        c.text((q[0] - 0.15, q[1]), STRUT + f"$S$ = {s:.2f}", pos="left", gap=0)
        beside(c, (q[0] + a + b, q[1]), f"{6 * side(s):.2f}", "right", 0.15)
    c.text((p.at(0, 0)[0], 4.35), STRUT + "side product", pos="right", gap=0, color=GONE)
    c.text((p.at(side(0.9), 0)[0] + 1.2, 4.35), STRUT + "lost solvent, our 5 kg for 1 kg", pos="right", gap=0, color=WATER)
    says(c, 13.2, 4.95, "computed")
