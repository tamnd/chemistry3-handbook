"""S13, Chapter 1, fig:ray-opening. Bits of paper jump to a rubbed balloon, and an old glass tube glows green at its end."""

from _s13_01 import FULL, GLOW, IRON, anode, balloon, cathode, figure, page, tint, tube

BITS = [(-1.25, 0.12, 20), (-0.8, 0.5, 60), (-0.45, 1.0, 10), (-0.1, 0.3, 40), (0.2, 0.85, 75), (0.55, 0.42, 25), (0.95, 0.75, 50),
        (1.3, 0.2, 5), (0.05, 1.32, 15), (-0.95, 1.1, 35)]


@figure("s13-01-opening", size=(FULL, 2.3), kind="story",
        alt="Left: a balloon with a few minus signs hangs over a tray, and small squares of paper fly up from the tray to it. "
            "Right: a long glass tube with a round end. A metal plate with a minus and one with a plus are in its left part, "
            "and the round end at the right glows green.")
def opening(c):
    page(c, FULL, 2.3)
    x, y = 2.55, 4.15
    balloon(c, x, y, 1.15, [(-0.45, -0.55), (0.0, -0.72), (0.42, -0.5), (-0.2, -0.2), (0.25, -0.15)], string=0)
    c.path([(0.45, 0.75), (4.65, 0.75), (4.45, 0.5), (0.65, 0.5)], closed=True, color="ink", width=0.8, fill=tint(IRON, 0.7))
    import math
    for u, v, a in BITS:
        s, t = 0.11, math.radians(a)
        q = [(x + u + s * math.cos(t + math.pi * k / 2), 0.9 + v + s * math.sin(t + math.pi * k / 2)) for k in range(4)]
        c.path(q, closed=True, color="ink", width=0.7, fill="white")
    for k in range(9):
        c.rounded_rect(0.75 + 0.42 * k, 0.76, 0.95 + 0.42 * k, 0.84, 0.01, color="ink", width=0.6, fill="white")
    for u in (-1.6, 1.62):
        c.arrow((x + u, 1.2), (x + u * 0.9, 2.2), color="muted", width=0.8)
    c.text((x, 0.42), "bits of paper", pos="below", gap=2)
    y = 3.1
    end = tube(c, 6.0, y, long=7.0, neck=0.5, belly=1.15)
    cathode(c, 6.55, y)
    anode(c, 7.75, y, h=0.8, neck=0.5)
    c.text((end - 0.3, y + 1.25), "green glow", pos="above", gap=2, color=GLOW)
    c.text((9.4, 1.55), "almost no air inside", pos="below", gap=2)
