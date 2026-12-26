"""T2, Chapter 8, fig:eqs-buckets-against-the-shirt. Three tubs in counter-flow with the soap in each volume."""

from _t2 import WATER
from _t2_08 import SUGAR, page, shirt, tub, tubs, words

from chb.figlib import FULL, figure


@figure("t2-08-buckets-against-the-shirt", size=(FULL, 2.75), kind="drawing",
        alt="Three tubs. Shirts go from left to right, water goes from right to left. A volume behind the first tub holds 32.5 "
            "percent, behind the second 10 percent, behind the third 2.5 percent. The dirty water that leaves holds 32.5 percent in "
            "each of its three volumes.")
def views(c):
    page(c, FULL, 2.75)
    shirt(c, 1.0, 4.5, 1.25, 1.0)
    words(c, 1.0, 3.45, "100 \\%", colour=SUGAR)
    for i, x in enumerate((2.5, 5.9, 9.3)):
        k = tubs(3)[i]
        tub(c, x, 1.7, 2.0, 1.9, k)
        shirt(c, x + 1.0, 2.65, 1.0, k)
        shirt(c, x + 2.7, 4.5, 1.25, k)
        words(c, x + 2.7, 5.45, f"{100 * k:.3g} \\%", colour=SUGAR)
        words(c, x + 1.0, 0.45, f"tub {i + 1}")
        c.path([(x - 0.05 if i else 1.75, 4.75), (x + 0.75, 4.75), (x + 0.75, 3.35)], color="ink", width=1.3, arrow="->")
        c.path([(x + 1.25, 3.35), (x + 1.25, 4.75), (x + 1.95, 4.75)], color="ink", width=1.3, arrow="->")
        if i < 2:
            c.arrow((x + 3.35, 2.1), (x + 2.0, 2.1), color=WATER, width=2.0)
    c.arrow((12.5, 2.1), (11.3, 2.1), color=WATER, width=2.0)
    words(c, 12.3, 1.3, ["clean", "water"], colour=WATER)
    c.arrow((2.5, 2.1), (1.2, 2.1), color=WATER, width=2.0)
    words(c, 1.0, 1.3, ["dirty", "water"], colour=WATER)
