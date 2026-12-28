"""M2, Chapter 8, fig:mse-three-fillings. Two metals and two solids with a gap, from the filling of their bands."""

from _m2_08 import ANTI, FULL, axis, figure, page, rungs, say


@figure("m2-08-three-fillings", size=(FULL, 2.9), kind="graph",
        alt="Four pairs of bands. First: one band, half full. Second: a full band that reaches higher than the bottom of the next band, so that both are partly full. Third: a full "
            "band, a small gap and an empty band. Fourth: a full band, a large gap and an empty band. The first two are marked as conductors, the other two have a gap.")
def fillings(c):
    page(c, FULL, 2.9)
    axis(c, 0.55, 1.5, 6.3)
    names = (("half full",), ("full, with", "an overlap"), ("full, with", "a small gap"), ("full, with", "a large gap"))
    for x, n in zip((2.3, 5.2, 8.4, 11.5), names, strict=True):
        say(c, x, 1.1, *n)
    rungs(c, 2.3, 1.6, 1.8, 4.8, 0.5)
    rungs(c, 4.75, 0.85, 1.8, 4.2, 9 / 12, n=12)
    rungs(c, 5.72, 0.85, 3.2, 6.0, 2 / 14)
    rungs(c, 8.4, 1.6, 1.8, 3.4, 1, n=9)
    rungs(c, 8.4, 1.6, 4.0, 5.8, 0, n=10)
    rungs(c, 11.5, 1.6, 1.8, 3.0, 1, n=7)
    rungs(c, 11.5, 1.6, 5.1, 6.1, 0, n=6)
    for x0, x1, y in ((1.2, 3.4, 3.3), (4.2, 6.3, 3.6)):
        c.segment((x0, y), (x1, y), color=ANTI, width=1.1, dash="dashed")
    say(c, 3.75, 6.75, "free seats just above the last electron")
    say(c, 9.95, 6.75, "the next free seat is across the gap")
    c.segment((7.0, 0.5), (7.0, 6.9), color="muted", width=0.6)
