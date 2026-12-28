"""T3, Chapter 10, fig:lca-packs. The packs of a week by mass and by climate."""

from _t3 import GONE, GREY, MASS, WATER, block, page, ruler, says, words
from _t3_10 import WEEK, bar

from chb.figlib import figure


@figure("t3-10-packs-on-a-table", size=(5.3, 3.1), kind="drawing",
        alt="Three rows for plastic, glass and paper. On the left heaps of squares by mass: 120, 300 and 200 grams, one square is 20 grams. On the right bars by climate factor: 0.38, 0.42 and 0.27 kilograms.")
def fig(c):
    page(c, 5.3, 3.1)
    words(c, 4.0, 7.3, "on the scale")
    words(c, 10.4, 7.3, "times its factor, kg CO$_2$e")
    for y, (n, ink) in zip((5.6, 3.9, 2.2), (("plastic", GONE), ("glass", WATER), ("paper", GREY))):
        m, fac = WEEK[n]
        words(c, 0.4, y + 0.35, n, pos="right")
        r, t = block(c, 2.1, y, m * 1000, 20, 0.36, cols=8, colour=ink)
        words(c, r + 0.15, y + 0.35, f"{1000 * m:.0f} g", pos="right")
        bar(c, 7.3, y, m * fac * 10, 0.72, ink, hatch=n == "glass")
        words(c, 7.45 + m * fac * 10, y + 0.36, f"{m * fac:.2f}", pos="right")
    ruler(c, 0.4, 0.75, "20 g", 0.36)
    says(c, 13.2, 0.45, "our week, factors of 2025")
