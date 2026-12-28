"""T3, Chapter 10, fig:lca-tornado. The still picture of the moving figure with one change at a time, at 25 percent."""

from _t3 import GREY, MASS, page, says, words
from _t3_10 import CHANGES, SHIRT, bar

from chb.figlib import figure


@figure("t3-10-lca-tornado", size=(5.3, 3.1), kind="graph", aspect="auto",
        alt="Bars to both sides of 4.26 kilograms, the longest on top. Factor of new cloth: from 3.42 to 5.10. Factor of the grid: 4.06 to 4.47. Energy of the dryer: 4.09 to 4.43. Energy of the washing: 4.22 to 4.30. The landfill and the lorry can hardly be seen.")
def fig(c):
    page(c, 5.3, 3.1)
    base, part, k, x0 = sum(SHIRT), 0.25, 3.0, 8.5
    for i, (name, v) in enumerate(CHANGES.items()):
        y, w = 5.75 - 0.85 * i, v * part * k
        words(c, 0.3, y + 0.28, name, pos="right")
        bar(c, x0 - w, y, w, 0.56, GREY, hatch=True)
        bar(c, x0, y, w, 0.56, MASS)
        words(c, x0 - w - 0.12, y + 0.28, f"{base - v * part:.2f}", pos="left")
        words(c, x0 + w + 0.12, y + 0.28, f"{base + v * part:.2f}", pos="right")
    c.segment((x0, 1.2), (x0, 6.7), width=1.3)
    words(c, x0, 7.1, f"{base:.2f} kg CO$_2$e")
    words(c, x0 - 2.6, 7.1, "25\\% less")
    words(c, x0 + 2.6, 7.1, "25\\% more")
    says(c, 13.2, 0.45, "computed with one input changed at a time")
