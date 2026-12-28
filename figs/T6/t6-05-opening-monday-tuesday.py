"""T6, Chapter 5, fig:hys-opening-monday-tuesday. The same tank on two days, at 301 K and at 419 K."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_05 import COLD, HOT, glass, same, share
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-05-opening-monday-tuesday", size=(FULL, 2.9), kind="drawing",
        alt="Two equal stirred tanks with the same feed of 300 kelvins. The left one is called Monday. Its thermometer is low and "
            "blue and shows 301 kelvins, and it is full of violet A. The right one is called Tuesday. Its thermometer is high and "
            "red and shows 419 kelvins, and nearly no A is left in it.")
def views(c):
    page(c, FULL, 2.9)
    for x, day, t, ink, left in ((3.0, "Monday", COLD, REMOVED, 1), (9.7, "Tuesday", HOT, MADE, 0)):
        tank(c, x, 1.7, w=3.1, h=2.6, left=1 - share(t))
        glass(c, x + 1.2, 1.98, 2.9, (t - 290) / 140, ink, r=0.12)
        words(c, x, 6.6, day)
        words(c, x + 1.75, 5.15, f"{t:.0f} K", colour=ink)
        words(c, x, 1.15, "1 percent of A changed" if left else "99 percent of A changed", colour="mutedtext")
        words(c, x - 1.95, 5.25, "300 K")
    same(100 * share(COLD), 1, 0)
    same(100 * share(HOT), 99, 0)
    says(c, 13.2, 0.35, "computed, an invented tank, not to scale")
