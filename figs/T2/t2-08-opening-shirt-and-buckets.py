"""T2, Chapter 8, fig:eqs-opening-shirt-and-buckets. Three ways to wash with the same water; the numbers come from the model of the stage."""

from _t2 import WATER
from _t2_08 import SUGAR, against, in_parts, page, shirt, tub, tubs, words

from chb.figlib import FULL, figure


@figure("t2-08-opening-shirt-and-buckets", size=(FULL, 3.45), kind="drawing",
        alt="Three rows. A soapy shirt goes through one large tub and keeps 25 percent of the soap. A second goes through three small "
            "tubs with clean water and keeps 12.5 percent. In the third row shirts go to the right and water goes to the left through "
            "three tubs, and 2.5 percent stays.")
def views(c):
    page(c, FULL, 3.45)
    rows = (7.05, 4.35, 1.55)
    for y, name, end in zip(rows, ("(a)", "(b)", "(c)"), (against(1), in_parts(3), against(3)), strict=True):
        words(c, 0.45, y, name)
        shirt(c, 1.6, y, 1.25, 1.0)
        shirt(c, 11.75, y, 1.25, end)
        words(c, 11.75, y - 1.05, f"{100 * end:.3g} \\% stays", colour=SUGAR)
        c.arrow((2.4, y + 0.1), (3.1, y + 0.1), color="ink", width=1.2)
        c.arrow((10.3, y + 0.1), (11.0, y + 0.1), color="ink", width=1.2)
    tub(c, 4.5, 6.3, 4.4, 1.5, against(1))
    words(c, 6.7, 5.95, "all three volumes at once")
    for i, x in enumerate((3.4, 5.85, 8.3)):
        tub(c, x, 3.75, 1.7, 1.2, 0.5 ** (i + 1))
        words(c, x + 0.85, 3.4, "one volume")
        if i < 2:
            c.arrow((x + 1.8, 4.45), (x + 2.35, 4.45), color="ink", width=1.2)
    for i, x in enumerate((3.4, 5.85, 8.3)):
        tub(c, x, 0.95, 1.7, 1.2, tubs(3)[i])
        if i < 2:
            c.arrow((x + 1.8, 1.85), (x + 2.35, 1.85), color="ink", width=1.2)
            c.arrow((x + 2.35, 1.3), (x + 1.8, 1.3), color=WATER, width=1.6)
    c.arrow((9.15, 0.2), (9.15, 0.9), color=WATER, width=1.6)
    words(c, 8.95, 0.4, "clean water", colour=WATER, pos="left")
    c.arrow((4.25, 0.9), (4.25, 0.2), color=WATER, width=1.6)
    words(c, 4.45, 0.4, "dirty water", colour=WATER, pos="right")
