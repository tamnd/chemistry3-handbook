"""T2, Chapter 4, fig:mfx-moving-stair. People on a moving stair: the stair carries all of them, and some also walk up or down."""

from _t2 import BACK, GREY, MOLECULES, MOMENTUM, page, tint, words
from _t2_04 import person

from chb.figlib import FULL, figure

A, B = (1.4, 1.0), (10.4, 5.0)
STEPS = 18


@figure("t2-04-moving-stair", size=(FULL, 2.6), kind="drawing",
        alt="A moving stair that goes up to the right with six people on it. A long arrow beside the stair shows that it carries "
            "all. Three people have a short arrow up, two a short arrow down, and one stands.")
def views(c):
    page(c, FULL, 2.6)
    dx, dy = (B[0] - A[0]) / STEPS, (B[1] - A[1]) / STEPS
    run = [(0.3, A[1])]
    for i in range(STEPS):
        run += [(A[0] + dx * i, A[1] + dy * i), (A[0] + dx * i, A[1] + dy * (i + 1))]
    run += [(B[0], B[1]), (11.6, B[1])]
    c.polygon([*run, (11.6, B[1] - 0.45), (B[0] + 0.2, B[1] - 0.45), (A[0] + 0.5, A[1] - 0.35), (0.3, A[1] - 0.35)], color=GREY, width=0.9, fill=tint(GREY, 0.8), layer=BACK)
    for i, way in ((2, 1), (5, -1), (8, 1), (10, 0), (13, -1), (15, 1)):
        x, y = A[0] + dx * (i + 0.5), A[1] + dy * (i + 1)
        person(c, x, y, 1.0, colour=MOLECULES)
        if way:
            p = (x + 0.32 * way, y + 1.05 + 0.14 * way)
            c.arrow(p, (p[0] + 0.62 * way, p[1] + 0.28 * way), color=MOLECULES, width=1.3)
    c.arrow((5.0, 0.95), (9.6, 2.98), color=MOMENTUM, width=2.4)
    words(c, 9.8, 2.6, "the stair carries everybody:", pos="right", colour=MOMENTUM)
    c.text((10.9, 2.05), "$c\\,u$", pos="center", color=MOMENTUM)
    words(c, 0.3, 5.6, "each one also walks, up or down:", pos="right", colour=MOLECULES)
    c.text((2.1, 5.0), "$-D\\,\\mathrm{d}c/\\mathrm{d}x$", pos="center", color=MOLECULES)
