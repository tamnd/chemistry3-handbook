"""P4, Chapter 10, fig:whl-walls. Two ways to end: at the wall of a thin gas, and with two partners in a dense gas."""

from _p4_10 import BACK, FULL, GREY, ball, math, page, tint, way

from chb.figlib import figure

THIN = ((1.2, 3.4), (4.9, 0.8), (1.0, 0.8))
DENSE = tuple((0.55 + 0.98 * i + (0.35 if j % 2 else 0), 0.5 + 0.83 * j) for j in range(5) for i in range(6) if not (i == 5 and j % 2))


@figure("p4-10-walls-and-partners", size=(FULL, 2.6), kind="particles",
        alt="Two vessels. Left, a thin gas with three molecules: the carrier flies past them to the wall and stops there. Right, a dense gas: the "
            "carrier after a short way touches two molecules at once.")
def ends(c):
    page(c, FULL, 2.6)
    for x0, words in ((0.15, "a thin gas: the wall ends it"), (7.2, "a dense gas: two partners end it")):
        c.polygon([(x0, 1.0), (x0 + 6.05, 1.0), (x0 + 6.05, 5.5), (x0, 5.5)], width=2.4, color="ink")
        c.text((x0 + 3.0, 0.45), words, pos="center")
        c.text((x0 + 3.0, 6.1), "wall", pos="center", color="muted")
    for x, y in THIN:
        ball(c, 0.15 + x, 1.0 + y, "B", GREY, 0.27)
    a, b = (2.0, 2.4), (5.85, 4.15)
    way(c, (a[0] + 0.32, a[1] + 0.15), (b[0] - 0.35, b[1] - 0.16), color=BACK, width=1.4)
    ball(c, *a, "X", BACK, 0.27, dot=True)
    ball(c, b[0] + 0.04, b[1], "X", tint(BACK, 0.35), 0.27)
    centre = (10.2, 3.2)
    for x, y in DENSE:
        q = (7.2 + x, 1.0 + y)
        if min(math.dist(q, centre), math.dist(q, (9.3, 2.75))) > 0.88:
            ball(c, *q, "B", GREY, 0.27)
    ball(c, centre[0] + 0.36, centre[1] + 0.46, "B", GREY, 0.27)
    ball(c, centre[0] + 0.36, centre[1] - 0.46, "B", GREY, 0.27)
    way(c, (9.36, 2.85), (centre[0] - 0.34, centre[1] - 0.06), color=BACK, width=1.4)
    ball(c, 9.1, 2.75, "X", BACK, 0.27, dot=True)
    ball(c, centre[0], centre[1], "X", tint(BACK, 0.35), 0.27)
