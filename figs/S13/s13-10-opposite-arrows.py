"""S13, Chapter 10, fig:tre-opposite-arrows. The main groups: the size grows one way, and the price the other way."""

from _s13 import page
from _s13_10 import DOWN, PRICE, RADIUS, ROWS

from chb.figlib import FULL, figure

COST = "#B3471B"
assert RADIUS["Rb"] == max(RADIUS[s] for r in ROWS.values() for s in r) and PRICE["Rb"] == min(PRICE[s] for r in ROWS.values() for s in r)


@figure("s13-10-opposite-arrows", size=(FULL, 2.3), kind="periodic-table",
        alt="The main groups of the rows 2 to 5 as a small table. A green arrow goes from the upper right to the lower left: larger. A brown arrow goes from the lower left to the upper right: a higher "
            "price for the first electron.")
def arrows(c):
    page(c, FULL, 2.3)
    w, h, x0, y0 = 0.98, 0.8, 2.8, 5.0
    for n, names in ROWS.items():
        for i, s in enumerate(names):
            x, y = x0 + w * i, y0 - h * (n - 2)
            c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, color="muted", width=0.5)
            c.label((x, y), rf"\mathrm{{\vphantom{{Mg}}{s}}}", pos="center")
    c.arrow((x0 + 7 * w, 1.72), (x0 - 0.5, 1.72), color=DOWN, width=2.2)
    c.arrow((1.7, y0 + 0.4), (1.7, 2.2), color=DOWN, width=2.2)
    c.text((x0 + 3.4 * w, 1.25), "larger atom", color=DOWN)
    c.arrow((x0 - 0.5, 0.75), (x0 + 7.4 * w, 0.75), color=COST, width=2.2)
    c.text((x0 + 3.4 * w, 0.3), "higher price of the first electron", color=COST)
    c.arrow((11.0, 2.2), (11.0, y0 + 0.4), color=COST, width=2.2)
    c.text((11.3, 4.0), "higher", pos="right", color=COST)
    c.text((11.3, 3.5), "price", pos="right", color=COST)
    c.text((1.4, 4.0), "larger", pos="left", color=DOWN)
    c.text((1.4, 3.5), "atom", pos="left", color=DOWN)
