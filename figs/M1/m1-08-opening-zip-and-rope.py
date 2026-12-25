"""M1, Chapter 8, fig:cei-opening. A zip that opens from its end, and a rope that tears somewhere."""

from _m1_08 import CAP, FULL, ONE, W, figure, free, math, page, panel, tint, words


@figure("m1-08-opening-zip-and-rope", size=(FULL, 2.0), kind="drawing",
        alt="Two panels. Left: a zip whose slider has moved a part of the way; behind it single balls lie free. Right: a rope of strands that has torn at two places into three pieces of different length.")
def f(c):
    page(c, FULL, 2.0)
    m = W / 2
    panel(c, 0.1, 0.1, m - 0.1, 4.95)
    panel(c, m + 0.1, 0.1, W - 0.1, 4.95)
    words(c, m / 2, 4.55, "a zip")
    words(c, 1.5 * m, 4.55, "an old rope")
    y = 2.35
    for k in range(9):
        x = 3.5 + 0.32 * k
        for s in (-1, 1):
            c.polygon([(x - 0.12, y), (x + 0.12, y), (x + 0.12, y + 0.3 * s), (x - 0.12, y + 0.3 * s)], fill=ONE if s > 0 else tint(ONE, 0.6), color=ONE, width=0.7)
    for s in (-1, 1):
        c.path([(6.2, y + 0.42 * s), (3.35, y + 0.42 * s), (2.3, y + 0.95 * s), (0.9, y + 1.35 * s)], color=CAP, width=2.0)
        c.path([(6.2, y + 0.3 * s), (3.35, y + 0.3 * s)], color=ONE, width=0.7)
    c.polygon([(2.75, y - 0.28), (3.2, y - 0.5), (3.2, y + 0.5), (2.75, y + 0.28)], fill="#F3F4F6", color="ink", width=1.2)
    c.arrow((2.65, y + 1.6), (3.9, y + 1.6), color="ink", width=1.0)
    for p in ((1.0, 2.0), (1.45, 2.6), (1.95, 2.15), (0.75, 2.75), (1.5, 1.8), (2.1, 2.75)):
        free(c, p, 0.13)
    words(c, m / 2, 0.45, "one unit after the other")

    def rope(x0, x1, y0, y1, fray=(True, True)):
        n = 60
        for j in range(3):
            pts = []
            for i in range(n + 1):
                t = i / n
                x = x0 + t * (x1 - x0)
                pts.append((x, y0 + t * (y1 - y0) + 0.17 * math.sin(4.2 * x + 2.09 * j)))
            c.path(pts, color=["#8B6B43", "#B08D57", "#6F5430"][j], width=2.4)
        for on, x, y, s in ((fray[0], x0, y0, -1), (fray[1], x1, y1, 1)):
            for a in (-38, -12, 15, 40) if on else ():
                c.segment((x, y), (x + 0.36 * s * math.cos(math.radians(a)), y + 0.36 * math.sin(math.radians(a))), color="#8B6B43", width=1.1)
    rope(m + 0.35, m + 2.0, 2.75, 2.6, (False, True))
    rope(m + 2.95, m + 3.9, 2.2, 2.35)
    rope(m + 4.75, W - 0.35, 2.55, 2.4, (True, False))
    words(c, 1.5 * m, 0.45, "now here, now there")
