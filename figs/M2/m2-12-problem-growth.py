"""Five invented points of a growing layer, for a problem."""

from _m2_making import *

POINTS = ((1, 1.3), (4, 2.4), (9, 3.7), (16, 4.9), (25, 6.0))


@figure("m2-12-problem-growth", size=(3.96, 2.9), aspect="auto", kind="graph",
        alt="The thickness of a layer in micrometres against the time in hours. The points: 1.3 at 1 hour, 2.4 at 4 hours, 3.7 at 9 hours, 4.9 at 16 hours, 6.0 at 25 hours.")
def growth(c):
    page(c, 3.96, 2.9)
    at = plot(c, 0.9, 1.25, 8.6, 5.2, (0, 27), (0, 7), [0, 5, 10, 15, 20, 25], [0, 1, 2, 3, 4, 5, 6, 7], "time in h", "thickness in µm")
    for t, y in POINTS:
        p = at(t, y)
        c.circle(p, 0.11, fill="white", color=TEAL, width=1.8)
        words(c, p[0] + 0.2, p[1] - 0.22, f"{y:.1f}", "right", TEAL)
    note(c, 0.9, 0.35, "invented", "right")
