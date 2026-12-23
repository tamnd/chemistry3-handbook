"""P4, Chapter 7, fig:hit-stay. The distance of two partners against the time: balls that touch and part, and partners that stay."""

from _p4_07 import FULL, INK, ONE, READY, frame, label, math, np, page

from chb.figlib import figure

H = 2.35
def stay(t):
    if t < 2:
        return 1 + 1.15 * (2 - t)
    if t < 8.2:
        return 1.28 + 0.24 * math.sin(6.1 * (t - 2) - 1.2) + 0.09 * math.sin(14.7 * (t - 2))
    return 1.28 + 1.15 * (t - 8.2)


@figure("p4-07-partners-that-stay", size=(FULL, H), kind="graph",
        alt="Two graphs of the distance between two partners against the time. For hard balls the distance falls in a straight line to the diameter d and "
            "rises again at once. For partners that attract each other it falls, then goes up and down near d many times, and at last rises.")
def partners_that_stay(c):
    page(c, FULL, H)
    for x0, head in ((1.0, "hard balls"), (7.7, "partners that attract each other")):
        f = frame(c, (0, 10), (0, 3.4), (x0, 0.95, x0 + 5.0, 4.8))
        c.arrow(f(0, 0), (x0 + 5.35, 0.95), width=0.8)
        c.arrow(f(0, 0), (x0, 5.15), width=0.8)
        c.segment(f(0, 1), f(10, 1), color="muted", width=0.6, dash="dashed")
        label(c, *f(0, 1), r"$d$", "muted", "left", 4)
        label(c, x0 + 0.1, 5.25, "distance", "muted")
        label(c, x0 + 5.3, 0.55, "time", "muted", "left")
        label(c, x0 + 3.1, 5.7, head, INK, "center", size="")
        if x0 < 5:
            f.curve(([0.5, 5, 9.5], [1 + 1.15 * 1.9, 1, 1 + 1.15 * 1.9]), color=ONE, width=1.8)
            c.point(f(5, 1), color=ONE, r=2.4)
            label(c, *f(5, 0.55), "one touch, about 0.5 ps", ONE, "center")
        else:
            ts = np.linspace(0.3, 9.9, 500)
            f.curve((ts, [stay(t) for t in ts]), color=READY, width=1.8)
            label(c, *f(5.1, 0.55), "many turns, no fixed time", READY, "center")
