"""S13, Chapter 1, fig:ray-heavy-light. A light ball and a heavy ball in the same wind, from above."""

from _s13_01 import IRON, WIDE, figure, page, tint


@figure("s13-01-heavy-ball-light-ball", size=(WIDE, 1.9), kind="drawing",
        alt="Two balls of the same size fly from left to right through a wind that blows upward in the picture. The table tennis ball "
            "is carried far to the side. The steel ball leaves its straight line only a little.")
def balls(c):
    page(c, WIDE, 1.9)
    for i in range(5):
        x = 3.3 + 1.0 * i
        for y in (0.55, 2.75):
            c.arrow((x, y), (x, y + 0.75), color="muted", width=0.8)
    c.text((9.4, 0.85), "wind", pos="center", color="mutedtext")
    for y, k, fill, name in ((2.95, 0.022, "white", "table tennis ball"), (0.95, 0.004, tint(IRON, 0.25), "steel ball")):
        x0, x1 = 1.0, 8.4
        c.segment((x0, y), (x1, y), color="muted", width=0.7, dash="dashed")
        pts = [(x0 + (x1 - x0) * i / 40, y + k * ((x1 - x0) * i / 40) ** 2) for i in range(41)]
        c.curve(pts, color="ink", width=1.2)
        for i in (0, 20, 40):
            c.circle(pts[i], 0.2, color="ink", width=0.8, fill=fill)
        c.text((0.7, y - 0.3), name, pos="below right", gap=1)
