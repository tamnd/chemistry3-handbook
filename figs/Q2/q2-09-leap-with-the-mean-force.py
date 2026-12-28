"""Q2, Chapter 9, fig:spr-mean-push. The push during one step, and what two rules take for it."""

from _q2_09 import BACK, FIELD, FULL, MEASURED, SMALL, cos, graph, page, sin, through, tint, words

from chb.figlib import figure


@figure("q2-09-leap-with-the-mean-force", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of the push on a ball in a valley during one long step. The true push falls from 1 to 0.54 along a curve. "
            "Left: the simple rule takes the first push for the whole step, a block that is too high: area 1.00. Right: the better rule "
            "takes the first push and the push at the new place, a block with a sloping top: area 0.75. The true area is 0.84.")
def fig(c):
    page(c, FULL, 2.7)
    new = -1 + 0.5
    assert (round(sin(1), 2), (1 - new) / 2) == (0.84, 0.75)
    for x0, name, top, area in ((1.2, "the simple rule", 1.0, "1.00"), (8.0, "the better rule", -new, "0.75")):
        f = graph(c, (x0, 1.5, x0 + 4.8, 5.3), (0, 1.1), (0, 1.2), (0, 1), (0, 0.5, 1), "time in the step", "push")
        c.path([f(0, 0), f(0, 1), f(1, top), f(1, 0)], closed=True, color=FIELD, width=1.0, fill=tint(FIELD, 0.8), layer=BACK)
        through(c, f, [(0.02 * i, cos(0.02 * i)) for i in range(51)], color=MEASURED, width=1.8)
        words(c, *f(0.45, 0.32), f"area {area}")
        words(c, x0 + 2.4, 0.2, name + ", true area 0.84", size=SMALL)
