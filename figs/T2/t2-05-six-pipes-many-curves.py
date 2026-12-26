"""T2, Chapter 5, fig:cnv-six-pipes-many-curves. The 74 points of Stanton and Pannell: friction against speed."""

from _t2 import says, words
from _t2_05 import INK, SHAPE, logs, mark, page, points

from chb.figlib import FULL, figure


def legend(c, x, y):
    for i, (d, shape) in enumerate(SHAPE.items()):
        mark(c, (x, y - 0.45 * i), shape, "ink")
        words(c, x + 0.25, y - 0.45 * i, f"{d:.0f} mm" if d > 100 else f"{d:.1f} mm", pos="right")
    for i, (name, ink) in enumerate(INK.items()):
        mark(c, (x, y - 3.15 - 0.45 * i), "circle", ink, r=0.11)
        words(c, x + 0.25, y - 3.15 - 0.45 * i, name, pos="right", colour=ink)


@figure("t2-05-six-pipes-many-curves", size=(FULL, 3.2), kind="graph",
        alt="A cloud of points on axes in powers of ten. The points form several slanted rows, one for each fluid and each pipe. The "
            "rows for oil lie highest, those for water in the middle and those for air lowest and farthest to the right.")
def views(c):
    page(c, FULL, 3.2)
    g = logs(c, (1.7, 1.4, 10.4, 7.2), (-1.5, 2), (-2, 4), "mean speed in m/s", "friction at the wall in Pa")
    for fluid, d, u, tau, _, _ in points():
        mark(c, g(u, tau), SHAPE[d], INK[fluid])
    words(c, 11.9, 7.0, "width of the pipe")
    legend(c, 11.3, 6.5)
    says(c, 13.2, 0.35, "measured")
