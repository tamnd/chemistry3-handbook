"""A2, Chapter 3, fig:twp-full. One chlorine atom with a detector that follows, and with one that is full at half of the height."""

from _a2_03 import FULL, MASS, STRUT, WRONG, figure, page, small


@figure("a2-03-full-detector", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two pairs of bars. On the left 100 and 32. On the right a dashed line cuts the first bar at half of its height, "
            "and the part above it is open with a dashed edge. The second bar is as before. The ratio on the paper is now 100 "
            "to 64.")
def full_detector(c):
    page(c, FULL, 2.6)
    for x0, words, full in ((0.6, "the detector follows", False), (7.2, "the detector is full", True)):
        s = small(c, (x0, x0 + 5.6, 1.3, 5.1), (50 if full else 100, 32), room=1.4, width=16)
        c.text((x0 + 2.8, 0.38), STRUT + (r"on the paper: \textbf{100 : 64}" if full else r"on the paper: \textbf{100 : 32}"))
        c.text((x0 + 2.8, 6.1), STRUT + words)
        c.text((s.x(0), 0.95), STRUT + "M")
        c.text((s.x(2), 0.95), STRUT + "M+2")
        if full:
            c.segment((x0, s.y(0.5)), (x0 + 5.6, s.y(0.5)), color=WRONG, width=1.6, dash="dashed")
            c.polygon([(s.x(0) - 0.28, s.y(0.5)), (s.x(0) + 0.28, s.y(0.5)), (s.x(0) + 0.28, s.y(1)), (s.x(0) - 0.28, s.y(1))], color=MASS, width=1.0, dash="dotted")
            c.text((s.x(0) + 0.5, s.y(0.78)), STRUT + "these ions were not counted", pos="right", gap=0)
