"""T2, Chapter 7, fig:hxr-sweeping-away. Fast flow keeps a wall clean, slow corners get dirty."""

from _t2_07 import BACK, COLD, FULL, MARK, STEEL, STILL, arrow, figure, page, rect, tint, words


@figure("t2-07-sweeping-away", size=(FULL, 2.7), kind="drawing",
        alt="Two cuts along a wall. Left, fast water: long arrows, a thin even layer of grains, some of them pulled off. Right, slow water in front of a plate: short arrows and a thick heap of "
            "grains in the corner.")
def views(c):
    page(c, FULL, 2.7)
    for x, title in ((0.6, "fast: about 2 m/s"), (7.3, "slow, with a corner")):
        rect(c, x, 1.9, x + 5.7, 5.3, colour=None, fill=COLD, k=0.9, width=0, layer=BACK)
        rect(c, x, 1.55, x + 5.7, 1.9, colour=STEEL, fill=STEEL, k=0.4, width=0.6)
        words(c, x + 2.85, 6.0, title)
    for y, n in ((4.8, 2.6), (4.0, 2.2), (3.2, 1.6)):
        for a in (0.9, 3.6):
            arrow(c, (a, y), (a + 0.86 * n, y), COLD, 2.0)
    for k in range(30):
        c.circle((0.75 + 0.187 * k, 1.99), 0.085, fill=tint(STILL, 0.4), color=STILL, width=0.5, layer=MARK)
    for a, y in ((1.8, 2.35), (3.4, 2.5), (5.0, 2.4)):
        c.circle((a, y), 0.085, fill=tint(STILL, 0.4), color=STILL, width=0.5, layer=MARK)
        c.arrow((a + 0.15, y + 0.03), (a + 0.65, y + 0.2), color=STILL, width=1.0)
    rect(c, 11.0, 1.9, 11.15, 4.2, colour=STEEL, fill=STEEL, k=0.2, width=0.6)
    arrow(c, (7.6, 4.8), (8.4, 4.8), COLD, 2.0)
    arrow(c, (9.0, 4.8), (9.8, 4.8), COLD, 2.0)
    arrow(c, (10.5, 4.8), (11.5, 4.7), COLD, 2.0)
    arrow(c, (7.6, 3.6), (8.1, 3.6), COLD, 1.6)
    arrow(c, (9.0, 3.5), (9.5, 3.7), COLD, 1.6)
    row = 0
    left = 7.5
    while left < 10.8 and row < 9:
        a = left
        while a < 10.93:
            c.circle((a, 1.99 + 0.165 * row), 0.085, fill=tint(STILL, 0.4), color=STILL, width=0.5, layer=MARK)
            a += 0.187
        row += 1
        left = 10.92 - 0.187 * max(round((3.4 - 0.62 * row + 0.03 * row * row) / 0.187), 0) if row > 1 else 7.5
    words(c, 3.45, 0.85, "the stream takes loose grains along", colour="mutedtext")
    words(c, 10.15, 0.85, "in the corner they settle", colour="mutedtext")
