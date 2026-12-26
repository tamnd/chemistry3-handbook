"""T2, Chapter 11, fig:scd-wash-against-the-solid. Three washing steps in counter-flow, with the share of the dirt that is left in the solid
after each step (ex:scd-counter-flow)."""

from _t2 import SUGAR, WATER, page, tint, words
from _t2_01 import rect
from _t2_11 import SAND
from chb.figlib import FULL, figure


@figure("t2-11-wash-against-the-solid", size=(FULL, 2.6), kind="apparatus",
        alt="Three boxes in a row. The solid enters on the left and leaves on the right, and it gets paler. Clean water enters on "
            "the right and leaves on the left, and it gets darker. After the three steps 75, 50 and 25 percent of the dirt is left.")
def views(c):
    page(c, FULL, 2.6)
    c1, c2, c3 = 0.75, 0.5, 0.25
    assert 1 + c2 == 2 * c1 and c1 + c3 == 2 * c2 and c2 == 2 * c3
    xs = (2.5, 6.0, 9.5)
    for i, (x, s) in enumerate(zip(xs, (c1, c2, c3), strict=True)):
        rect(c, x, 2.1, x + 1.5, 4.7, colour="ink", fill=SUGAR, k=1 - 0.75 * s, width=1.2)
        words(c, x + 0.75, 3.4, f"step {i + 1}")
        words(c, x + 2.5, 1.25, f"{100 * s:.0f} % left", colour=SUGAR)
    for x0, x1, s in ((0.4, 2.5, 1), (4.0, 6.0, c1), (7.5, 9.5, c2), (11.0, 13.1, c3)):
        c.arrow((x0 + 0.05, 2.6), (x1 - 0.08, 2.6), color=SAND, width=2.6)
    for x0, x1, s in ((13.1, 11.0, 0), (9.5, 7.5, c3), (6.0, 4.0, c2), (2.5, 0.4, c1)):
        c.arrow((x0 - 0.05, 4.2), (x1 + 0.08, 4.2), color=tint(SUGAR, 1 - s) if s > 0.3 else WATER, width=2.6)
    words(c, 0.4, 5.3, "dirty water out", pos="right", colour=SUGAR)
    words(c, 13.1, 5.3, "clean water in", pos="left", colour=WATER)
    words(c, 0.4, 2.05, "solid in", pos="right", colour=SAND)
    words(c, 0.4, 1.25, "100 %", pos="right", colour=SUGAR)
    words(c, 13.1, 2.05, "solid out", pos="left", colour=SAND)
