"""T3, Chapter 3, fig:cta-lines. Yield against atom economy with lines of equal waste."""

from _t3 import GONE, page, says, words
from _t3_03 import Paper, dot, e_of

from chb.figlib import figure


@figure("t3-03-lines-of-equal-waste", size=(5.3, 3.6), kind="graph",
        alt="A map with the atom economy from 20 to 100 percent to the right and the yield from 20 to 100 percent upward. Five curved lines join the points with the same waste for one kilogram of product: 0.25, 0.5, 1, 2 and 5 kilograms. A dot at 40 and 95 is marked as the opening reaction, 1.63 kilograms.")
def lines(c):
    page(c, 5.3, 3.6)
    f = Paper(c, (1.5, 11.6), (1.3, 8.2), (20, 100), (20, 100))
    f.bottom([20, 40, 60, 80, 100], "atom economy in percent", grid=True)
    f.left([20, 40, 60, 80, 100], "yield in percent", grid=True)
    for e, dash in ((0.25, "solid"), (0.5, "dashed"), (1, "solid"), (2, "dashed"), (5, "solid")):
        k = 100 * 100 / (1 + e)
        lo = max(20.0, k / 100)
        pts = [f.at(a, k / a) for a in [lo + (min(100.0, k / 20) - lo) * i / 80 for i in range(81)]]
        c.path(pts, color=GONE, width=1.5, dash=dash)
        a = min(100.0, k / 20)
        q = f.at(a, k / a)
        if a >= 100:
            words(c, q[0] + 0.12, q[1], f"{e:g} kg", pos="right", colour=GONE)
        else:
            words(c, q[0] + 0.1, q[1] + 0.25, f"{e:g} kg", pos="right", colour=GONE)
    p = f.at(40, 95)
    dot(c, p)
    words(c, p[0] + 0.25, p[1] - 0.35, ["the opening,", f"{e_of(0.40, 0.95):.2f} kg"], pos="right")
    says(c, 13.2, 0.3, "computed without excess")
