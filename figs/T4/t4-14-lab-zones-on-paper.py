"""T4, Chapter 14, fig:rtk-lab-zones-on-paper. The empty map of the paper lab, with a grid. Everything on it is invented."""

from _t4_14 import (
    AIR,
    BACK,
    FILL,
    FULL,
    GREEN,
    GREY,
    HOUSE,
    MARK,
    WATER,
    WRONG,
    arrow,
    figure,
    layer,
    lot,
    math,
    page,
    plant,
    rect,
    says,
    tint,
    words,
)


@figure("t4-14-lab-zones-on-paper", size=(FULL, 3.5), kind="map",
        alt="An empty map of 26 by 14 squares, one square is 250 metres. A plant stands near the middle, a river runs from the north to the south on its right, a road crosses from the west to the east, an old village with eight houses lies in the northwest. Arrows show the wind from the southwest.")
def views(c):
    page(c, FULL, 3.5)
    x0, y0, s, nx, ny = 0.3, 0.85, 0.5, 26, 14
    rect(c, x0, y0, x0 + s * nx, y0 + s * ny, colour="ink", fill=GREEN, k=0.96, width=1.2, layer=BACK)
    for i in range(1, nx):
        c.segment((x0 + s * i, y0), (x0 + s * i, y0 + s * ny), color=tint(GREY, 0.6), width=0.4, layer=BACK)
    for j in range(1, ny):
        c.segment((x0, y0 + s * j), (x0 + s * nx, y0 + s * j), color=tint(GREY, 0.6), width=0.4, layer=BACK)
    n = 40
    pts = [(x0 + s * (18 + 0.7 * math.sin(5 * i / n)), y0 + s * ny * i / n) for i in range(n + 1)]
    c.path([*pts, *[(x + 0.42, y) for x, y in reversed(pts)]], closed=True, color=None, fill=tint(WATER, 0.5), layer=FILL)
    c.segment((x0, y0 + s * 4), (x0 + s * nx, y0 + s * 4), color=GREY, width=3.0, layer=FILL)
    words(c, x0 + s * 1.2, y0 + s * 3.4, "road", pos="right", colour="mutedtext", gap=0)
    words(c, x0 + s * 20.2, y0 + s * 12.5, "river", pos="right", colour=WATER, gap=0)
    plant(c, x0 + s * 12, y0 + s * 6.7, 0.6)
    c.circle((x0 + s * 12, y0 + s * 7), 0.07, color=WRONG, width=0.8, fill=WRONG, layer=MARK)
    lot(c, [x0 + s * a for a in (1.5, 2.5, 3.5, 4.5)], [y0 + s * b for b in (11.2, 12.2)], 0.3)
    words(c, x0 + s * 3, y0 + s * 10.4, "old village", colour=HOUSE)
    arrow(c, [(x0 + s * 1, y0 + s * 0.5), (x0 + s * 2.6, y0 + s * 2.1)], "mass", colour=AIR, width=2.2)
    words(c, x0 + s * 3.2, y0 + s * 1.1, "wind, most often", pos="right", colour=AIR, gap=0)
    c.segment((x0 + s * 21, y0 + s * 1.2), (x0 + s * 25, y0 + s * 1.2), color="ink", width=2.0)
    words(c, x0 + s * 23, y0 + s * 2.0, "1,000 m")
    words(c, 0.3, 0.4, "one square is 250 m", pos="right", gap=0)
    says(c, 13.3, 0.4, "invented")
