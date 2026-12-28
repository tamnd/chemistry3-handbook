"""T3, Chapter 10, fig:lca-three-accounts. Three accounts of one jar of jam, for a problem."""

from _t3 import GREY, MASS, box, link, page, says, words
from _t3_10 import JAM, bar

from chb.figlib import figure


@figure("t3-10-problem-three-accounts", size=(5.3, 3.3), kind="graph", aspect="auto",
        alt="A chain of six boxes for a jar of jam with kilograms of carbon dioxide equivalent: fruit 0.4, cooking 0.3, glass 0.5, shop 0.2, fridge 0.6, end 0.1. Under it three bars from three firms: A 1.2, B 2.1, C 0.8.")
def fig(c):
    page(c, 5.3, 3.3)
    b = [box(c, 1.35 + 2.15 * k, 7.0, 1.7, 1.1, [t, f"{v:.1f}"]) for k, (t, v) in enumerate(JAM)]
    for p, q in zip(b, b[1:]):
        link(c, p, q)
    for i, (n, v) in enumerate((("A", 1.2), ("B", 2.1), ("C", 0.8))):
        y = 4.6 - 1.25 * i
        words(c, 0.9, y + 0.4, f"firm {n}")
        bar(c, 1.7, y, v * 4.5, 0.8, MASS)
        words(c, 1.85 + v * 4.5, y + 0.4, f"{v:.1f} kg CO$_2$e", pos="right")
    c.segment((1.7, 1.8), (1.7, 5.7), width=0.8)
    says(c, 13.2, 0.5, "invented numbers")
