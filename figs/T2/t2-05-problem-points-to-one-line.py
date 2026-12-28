"""T2, Chapter 5, fig:cnv-problem-points-to-one-line. Six measurements of stantonpannell1914 and empty axes for the reader."""

from _t2 import says, words
from _t2_05 import INK, SHAPE, friction, logs, mark, page, points

from chb.figlib import FULL, figure

ASKED = (("water", 12.55, 1.70, 9.66), ("water", 12.55, 2.43, 17.7), ("air", 28.55, 6.07, 0.170), ("air", 28.55, 16.45, 1.00), ("air", 126.2, 10.0, 0.292), ("air", 126.2, 13.4, 0.484))
ALL = [(fluid, d, u, t) for fluid, d, u, t, _, _ in points()]
for one in ASKED:
    assert any(a[:2] == one[:2] and abs(a[2] / one[2] - 1) < 0.006 and abs(a[3] / one[3] - 1) < 0.006 for a in ALL), one


@figure("t2-05-problem-points-to-one-line", size=(FULL, 2.9), kind="graph",
        alt="On the left six points in three groups on axes of the speed and the friction: two for water in a narrow pipe and four for air "
            "in two wider pipes. On the right empty axes of the friction factor and the Reynolds number with one falling line.")
def views(c):
    page(c, FULL, 2.9)
    g = logs(c, (1.2, 1.5, 6.1, 6.4), (0, 1.5), (-1, 1.5), "mean speed in m/s", "friction in Pa", xs=(0, 1), ys=(-1, 0, 1))
    for fluid, d, u, t in ASKED:
        mark(c, g(u, t), SHAPE[d], INK[fluid], r=0.11)
    words(c, *g(3.4, 8.5), ["water,", "12.55 mm"], pos="right", colour=INK["water"])
    words(c, *g(1.15, 0.45), ["air,", "28.55 mm"], pos="right", colour=INK["air"])
    words(c, *g(14, 0.2), ["air,", "126.2 mm"], pos="right", colour=INK["air"])
    f = logs(c, (8.0, 1.5, 13.0, 6.4), (4, 5.4), (-2, -1.3), "Reynolds number", r"\strut friction factor $f$", xs=(4, 5), ys=(-2, -1.6990, -1.3979),
             yword=lambda k: f"{10**k:.2f}")
    c.path([f(10**(4 + 0.02 * k), friction(10**(4 + 0.02 * k))) for k in range(71)], color="ink", width=1.6)
    says(c, 13.2, 7.2, "measured and computed")
