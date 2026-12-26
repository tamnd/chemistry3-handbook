"""T3, Chapter 3, fig:cta-wrong-yield. Waste against yield for four atom economies."""

from _t3 import GONE, page, says, words
from _t3_03 import Paper, e_of

from chb.figlib import figure


@figure("t3-03-error-high-yield-little-waste", size=(5.3, 3.2), kind="graph",
        alt="Kilograms of waste for one kilogram of product against the yield from 40 to 100 percent. Four falling lines for the atom economies 25, 40, 60 and 100 percent. At a yield of 100 percent they end at 3.0, 1.5, 0.67 and 0.")
def waste(c):
    page(c, 5.3, 3.2)
    f = Paper(c, (1.6, 9.8), (1.6, 7.1), (40, 100), (0, 8))
    f.bottom([40, 50, 60, 70, 80, 90, 100], "yield in percent", grid=True)
    f.left([0, 2, 4, 6, 8], "waste, kg for 1 kg of product", grid=True)
    for ae, dash in ((0.25, "solid"), (0.40, "dashed"), (0.60, "solid"), (1.0, "dashed")):
        pts = [f.at(y, e_of(ae, y / 100)) for y in range(40, 101) if e_of(ae, y / 100) <= 8]
        c.path(pts, color=GONE, width=1.6, dash=dash)
        e = e_of(ae, 1.0)
        words(c, f.at(100, 0)[0] + 0.15, f.at(100, e)[1] + (0.12 if ae == 1 else 0), f"AE {100 * ae:.0f}\\%: {e:.2f} kg", pos="right", colour=GONE)
    says(c, 13.2, 0.4, "computed without excess")
