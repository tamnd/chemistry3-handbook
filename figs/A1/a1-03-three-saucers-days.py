"""A1, Chapter 3, fig:std-days. The four saucers of the cupboard on the first and on the eighth day."""

from _a1_03 import STRUT, WRONG, crust, heap, page, saucer

from chb.figlib import FULL, figure

SODA = 5.00 - 0.00992 * 7 * (69 - 45)
assert round(SODA, 1) == 3.3


@figure("a1-03-three-saucers-days", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two shelves with four saucers each. On the first day each has a heap of 5.00 g. On the eighth day the sodium hydroxide is a wet crust, the washing soda "
            "has 3.3 g and is dull, and the table salt and the phthalate still have 5.00 g.")
def days(c):
    page(c, FULL, 2.2)
    for y, t in ((3.35, "day 1"), (1.15, "day 8")):
        c.polygon([(1.35, y - 0.12), (13.4, y - 0.12), (13.4, y), (1.35, y)], fill="#D9C7A5", color="#A08A66", width=0.8)
        c.text((0.1, y + 0.45), STRUT + t, pos="right")
    names = ("sodium hydroxide", "washing soda", "table salt", "phthalate")
    for k, n in enumerate(names):
        x = 2.85 + 3.02 * k
        heap(c, x, saucer(c, x, 3.35, 2.3), 1.5, 0.75, seed=k + 1)
        c.text((x, 4.9), STRUT + "5.00 g")
        z = saucer(c, x, 1.15, 2.3)
        if k == 0:
            crust(c, x, z, 1.4, 0.45)
            c.text((x, 2.55), STRUT + "a wet crust", color=WRONG)
        elif k == 1:
            heap(c, x, z, 1.35, 0.52, fill="#EFEFEA", seed=9, grains=60)
            c.text((x, 2.55), STRUT + "3.3 g", color=WRONG)
        else:
            heap(c, x, z, 1.5, 0.75, seed=k + 1)
            c.text((x, 2.55), STRUT + "5.00 g")
        c.text((x, 0.5), STRUT + n)
