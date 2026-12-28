"""T3, Chapter 5, fig:cbr-sledge. A heavy load of oxide and acid comes to fetch two atoms of hydrogen."""

from _t3 import GONE, MASS, arrow, page, says, tint, words
from _t3_05 import PAIR, SLEDGE, bar, hydrogen, molecule

from chb.figlib import figure


@figure("t3-05-two-atoms-for-a-sledge", size=(5.3, 2.7), kind="drawing",
     alt="On the left a rounded molecule with two small white balls of hydrogen that leave it to the right. On the right a long sledge with a high load in two parts, 555 g of chromium trioxide and 816 g of sulfuric acid. Below, two bars to one scale: 17 g of hydrogen is a hair, 1371 g of oxide and acid is long.")
def sledge(c):
    page(c, 5.3, 2.7)
    molecule(c, 2.3, 4.7, pair=False, w=2.6, h=1.0)
    words(c, 2.3, 4.7, "alcohol")
    for s in (0, 1):
        hydrogen(c, 4.15 + 0.38 * s, 4.7, 0.16)
    arrow(c, [(4.85, 4.7), (6.1, 4.7)])
    x0, y0 = 6.7, 4.0
    c.path([(x0 - 0.35, y0 + 0.2), (x0 - 0.2, y0 - 0.12), (x0 + 0.1, y0 - 0.25), (x0 + 5.6, y0 - 0.25)], color="ink", width=2.0)
    for u in (0.6, 2.7, 4.8):
        c.segment((x0 + u, y0 - 0.25), (x0 + u, y0), color="ink", width=1.4)
    c.segment((x0, y0), (x0 + 5.5, y0), color="ink", width=2.0)
    k = 5.0 / 1371
    for a, b, t, col in ((0, 555, ["oxide", "555 g"], "#9A3412"), (555, 1371, ["acid", "816 g"], GONE)):
        c.polygon([(x0 + 0.2 + a * k, y0 + 0.05), (x0 + 0.2 + b * k, y0 + 0.05), (x0 + 0.2 + b * k, y0 + 1.6), (x0 + 0.2 + a * k, y0 + 1.6)], fill=tint(col, 0.75), color=col, width=1.0)
        words(c, x0 + 0.2 + (a + b) / 2 * k, y0 + 0.82, t)
    words(c, 4.35, 5.35, "17 g")
    k = 11.0 / 1371
    for y, m, t in ((2.0, PAIR, "17 g to be fetched"), (0.75, SLEDGE, "1371 g come to fetch it")):
        bar(c, 1.2, y, m * k, 0.42, MASS if m < 100 else GONE, hatch=m > 100)
        words(c, 1.2, y + 0.7, t, pos="right", gap=0)
    says(c, 13.2, 2.7, "computed for 1 kg of product")
