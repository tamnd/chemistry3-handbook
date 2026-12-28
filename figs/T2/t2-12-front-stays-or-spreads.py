"""T2, Chapter 12, fig:mbr-front-stays-or-spreads. Two invented shapes of a loading curve above, and a front at three times below each of them."""

from _t2 import MOLECULES, page, says, tint, words
from _t2_01 import graph
from _t2_12 import SALT, bed, front, held

from chb.figlib import FULL, figure


@figure("t2-12-front-stays-or-spreads", size=(FULL, 3.4), kind="graph",
        alt="Four small graphs. On the left a loading curve that rises steeply and goes flat, and below it a front at three times, "
            "each time equally short. On the right a loading curve that bends up, and below it a front at three times that gets "
            "longer each time.")
def views(c):
    page(c, FULL, 3.4)
    for x, bent, name in ((1.3, False, "steep, then flat"), (8.2, True, "bends up")):
        ink = SALT if bent else MOLECULES
        g = graph(c, (x, 5.65, x + 4.4, 7.5), (0, 1), (0, 1.1), [], [], "gas", "")
        c.path([g(i / 80, (i / 80) ** 2.2 if bent else 9 * (i / 80) / (1 + 8 * (i / 80))) for i in range(81)], color=ink, width=2.1)
        words(c, x + 2.2, 8.15, name)
        words(c, x + 0.15, 7.6, "held", pos="right", colour="mutedtext")
        h = graph(c, (x, 1.95, x + 4.4, 3.7), (0, 1), (0, 1.1), [], [], "place in the bed", "")
        words(c, x + 0.15, 3.82, "gas", pos="right", colour="mutedtext")
        for i, mid in enumerate((0.22, 0.5, 0.78)):
            w = (0.1, 0.24, 0.42)[i] if bent else 0.1
            c.path([h(k / 300, front(k / 300, mid, w)) for k in range(301)], color=tint(ink, (0.55, 0.3, 0.0)[i]), width=1.9)
        words(c, x + 2.2, 4.3, "three times, one after the other", colour="mutedtext")
    words(c, 3.5, 0.45, "the front stays short", colour=MOLECULES)
    words(c, 10.1, 0.45, "the front gets longer", colour=SALT)
    says(c, 13.2, 0.45, "invented")
