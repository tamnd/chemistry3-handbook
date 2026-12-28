"""T6, Chapter 2, fig:rfd-how-the-laws-end. The product of three reactions over 240 minutes: order 1 with 0.02, order 2 with the same first rate, order 1 with half of it."""

from _t6 import TANK, curve, mol, page, plot, says, words
from _t6_02 import ONE, TWO, law, same

from chb.figlib import FULL, figure


@figure("t6-02-how-the-laws-end", size=(FULL, 3.4), kind="graph",
        alt="Three curves of product against time up to 240 minutes. The plain and the dotted one start with the same slope, and "
            "the plain one reaches 0.99 while the dotted one reaches 0.83. The dashed one starts with half of the slope, crosses "
            "the dotted one and reaches 0.91.")
def views(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.4, 1.5, 12.6, 7.1), (0, 250), (0, 1.05), (0, 60, 120, 180, 240), (0, 0.25, 0.5, 0.75, 1), "time, min", "product, mol/L", ytick=lambda v: f"{v:g}")
    sorts = ((1, 0.02, ONE, "solid", 0.99), (2, 0.02, TWO, "dotted", 0.83), (1, 0.01, TANK, "dashed", 0.91))
    for n, k, ink, dash, end in sorts:
        same(1 - law(n, k)(240), end, 2)
        curve(c, at, lambda t, n=n, k=k: 1 - law(n, k)(t), 0, 245, colour=ink, dash=dash, width=1.8)
    for y, (n, k, ink, dash, _) in zip((0.40, 0.28, 0.16), sorts, strict=True):
        c.segment(at(130, y), at(146, y), color=ink, dash=dash, width=1.8)
        words(c, *at(149, y), f"order {n}, first rate {k:.2f}", pos="right", colour=ink)
    same(0.02 * 1, 0.02, 2)
    words(c, *at(130, 0.51), "first rate in mol/(L min)", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed, 1.00 mol/L at the start")
