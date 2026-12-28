"""T3, Chapter 10, fig:lca-then-yield. The second pass, with 90 percent in each step."""

from _t3 import GONE, MASS, WRONG, page, says, words
from _t3_10 import NEW, OLD, bar

from chb.figlib import figure


@figure("t3-10-then-the-yield", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="Two stacked bars of what goes in for one kilogram. Older road 4.70 kilograms: 1.00 product, 1.50 left over on paper, 2.21 more because of the yield of 53.1 percent. Road of 1992 1.77 kilograms: 1.00, 0.29 and 0.48, yield 72.9 percent.")
def fig(c):
    page(c, 5.3, 2.8)
    k = 2.3
    for y, t, r in ((4.3, "older road", OLD), (1.9, "road of 1992", NEW)):
        words(c, 0.5, y + 1.5, f"{t}: yield of the whole road {100 * r['yield']:.1f}\\%", pos="right")
        x = 0.5
        for v, ink, hatch in ((1.0, MASS, False), (1 / r["ae"] - 1, GONE, True), (r["feed"] - 1 / r["ae"], WRONG, True)):
            bar(c, x, y, v * k, 0.8, ink, hatch=hatch)
            words(c, x + v * k / 2, y + 1.05, f"{v:.2f}")
            x += v * k
        words(c, x + 0.12, y + 0.4, f"{r['feed']:.2f} kg", pos="right")
    words(c, 0.5, 1.2, "from the left: product, left over on paper, lost with the yield", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "computed with our yield of 90\\%; an upper limit")
