"""F2, Chapter 13, fig:was-closed. A funnel that was left in a waste bottle, and the same bottle with its cap."""

from _f2_01 import HOT
from _f2_13 import GOOD, SOLVENT, STEEL, waste, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-closed-but-for-the-pour", size=(0.9 * FULL, 2.5), kind="drawing",
        alt="Left: a waste bottle in a tray with a funnel left in its neck; dots of vapour rise from the funnel and run down over the edge of the bench. Right: the same bottle with its "
            "cap on, the clean funnel beside it, and no dots.")
def closed(c):
    c.view(0, 12.06, 0, 5.6)
    for x0 in (0.3, 6.5):
        c.segment((x0, 1.5), (x0 + 5.1, 1.5), width=1.1)
        x = x0 + 1.9
        c.path([(x - 1.15, 2.0), (x - 1.1, 1.55), (x + 1.1, 1.55), (x + 1.15, 2.0)], color=STEEL, width=1.6)
        waste(c, x, 1.62, 1.6, 2.7, 0.5, SOLVENT)
    x = 2.2
    c.polygon([(x - 0.5, 4.02), (x + 0.5, 4.02), (x + 0.5, 4.42), (x - 0.5, 4.42)], fill="white", color=None)
    c.path([(x - 0.65, 5.0), (x - 0.13, 4.4), (x - 0.13, 3.75), (x + 0.13, 3.75), (x + 0.13, 4.4), (x + 0.65, 5.0)], closed=True, fill="white", width=1.1)
    for k, (u, v) in enumerate(((2.1, 5.2), (2.5, 5.3), (2.95, 5.2), (3.2, 4.8), (3.4, 4.3), (3.35, 3.7), (3.6, 3.2), (3.55, 2.6), (3.9, 2.2), (4.3, 1.9), (4.75, 1.75), (5.2, 1.65), (5.62, 1.3), (5.7, 0.95),
                                (3.05, 4.4), (3.9, 2.8), (4.5, 2.2), (5.0, 1.95))):
        c.circle((u, v), 0.07, fill=HOT, color=None)
    c.path([(10.1, 1.55), (10.62, 2.15), (10.62, 2.75), (10.88, 2.75), (10.88, 2.15), (11.4, 1.55)], closed=True, fill="white", width=1.1)
    words(c, 2.6, 0.5, "the funnel stays in: an open bottle", color=HOT)
    words(c, 9.05, 0.5, "the cap is on, until the next pour", color=GOOD)
