"""P4, Chapter 15, fig:clo-check-fork. A fork with equal roads, and three drawings to choose from."""

from _p4_15 import FULL, HIDDEN, HOI, IOD, IOD2, NEW, OLD, card, page, pill, road, tint

from chb.figlib import figure


@figure("p4-15-check-the-fork",
        size=(FULL, 2.0),
        aspect="auto",
        kind="mechanism",
        alt="Four small forks. The first one is the fork before the change: from HOI two roads of equal width, forward and back. A:"
        " equal roads again, both as before. B: the forward road is twice as wide as the way back. C: the way back is twice as "
        "wide as the forward road.")
def check_the_fork(c):
    page(c, FULL, 2.0)
    for x, name, a, b in ((0.1, "before", 1, 1), (3.6, "A", 1, 1), (7.0, "B", 2, 1), (10.4, "C", 1, 2)):
        card(c, x, 0.15, x + 2.95, 4.3, "muted" if name == "before" else "light", tint("ink", 0.97) if name == "before" else "white")
        c.text((x + 1.48, 4.65), name, pos="center")
        pill(c, x + 0.65, 2.2, HOI, HIDDEN, 1.0, 0.7)
        road(c, (x + 1.0, 2.6), (x + 1.95, 3.55), 0.3 * a, NEW, 0.28)
        road(c, (x + 1.0, 1.8), (x + 1.95, 0.85), 0.3 * b, OLD, 0.28)
        c.label((x + 2.3, 3.75), IOD2, pos="center", color=NEW)
        c.label((x + 2.3, 0.65), IOD, pos="center", color=OLD)
