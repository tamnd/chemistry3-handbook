"""T2, Chapter 8, fig:eqs-leftover-goes-home. Three pots over each other: each keeps its leftover, or lets it flow down."""

from _t2 import STILL, WATER
from _t2_08 import CHAIN, page, pot, words

from chb.figlib import FULL, figure


@figure("t2-08-leftover-goes-home", size=(FULL, 3.45), kind="apparatus",
        alt="Two towers of three pots. On the left only vapour climbs, and the leftovers with 39, 51 and 63 percent of A stay. On the "
            "right the leftover of each pot also flows down into the pot below it.")
def views(c):
    page(c, FULL, 3.45)
    for x, name in ((2.6, "each keeps its leftover"), (9.4, "it flows down one floor")):
        words(c, x + 0.9, 8.3, name)
        for i in range(3):
            y = 0.75 + 2.5 * i
            z, v, _ = CHAIN[i]
            pot(c, x, y, 1.8, 1.55, z, up=v, fire=i == 0)
            if i < 2:
                c.arrow((x + 0.55, y + 1.55), (x + 0.55, y + 2.5), color=WATER, width=1.8)
            if x > 5:
                continue
            words(c, x - 0.25, y + 1.15, f"{100 * v:.0f} \\%", pos="left", colour=WATER)
            words(c, x - 0.25, y + 0.35, f"{100 * z:.0f} \\%", pos="left", colour=STILL)
        c.arrow((x + 0.55, 7.3), (x + 0.55, 7.95), color=WATER, width=1.8)
    for i in (1, 2):
        y = 0.75 + 2.5 * i
        c.path([(11.2, y + 0.35), (11.75, y + 0.35), (11.75, y - 1.35), (11.2, y - 1.35)], color=STILL, width=1.8, arrow="->")
    words(c, 6.45, 6.0, "vapour", colour=WATER)
    words(c, 6.45, 5.3, "liquid", colour=STILL)
