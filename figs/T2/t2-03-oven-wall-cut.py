"""T2, Chapter 3, fig:cdc-oven-wall-cut. The wall of an oven with 2, 5 and 10 cm of wool."""

from _t2_03 import BACK, FULL, HEAT, MARK, STEEL, degrees, falls, figure, graph, hatch, oven, page, rect, says, words


@figure("t2-03-oven-wall-cut", size=(FULL, 3.0), kind="graph",
        alt="Three cuts through the wall of an oven of 200 degrees with 2, 5 and 10 centimetres of wool. The temperature falls along a straight line in "
            "the wool. The outer faces have 56, 36 and 29 degrees. A dashed line marks 45 degrees.")
def views(c):
    page(c, FULL, 3.0)
    y0, y1 = 1.2, 6.5
    up = lambda v: y0 + 5.0 * v / 210                               # noqa: E731
    x = 1.45
    for cm in (2, 5, 10):
        w = 0.34 * cm
        t = oven(cm)
        hot = x + 0.6
        rect(c, x, y0, hot, y1, colour=None, fill=HEAT, k=0.8, width=0, layer=BACK)
        hatch(c, hot, y0, hot + w, y1)
        for a in (hot - 0.05, hot + w - 0.05):
            rect(c, a, y0, a + 0.1, y1, colour=STEEL, fill=STEEL, k=0.2, width=0.4)
        c.path([(x, up(200)), (hot, up(200)), (hot + w, up(t)), (hot + w + 0.4, up(20)), (hot + w + 0.75, up(20))], color=HEAT, width=2.0)
        c.circle((hot + w, up(t)), 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        words(c, hot + w + 0.15, up(t) + 0.75, f"{t:.0f} °C", pos="right", colour=HEAT)
        words(c, hot + w / 2, 0.8, f"{cm} cm")
        x = hot + w + 1.4
    c.segment((1.4, up(45)), (12.7, up(45)), color="ink", width=1.0, dash="dashed")
    words(c, 1.35, up(45), "45 °C", pos="left")
    words(c, 1.35, up(200), "200 °C", pos="left", colour=HEAT)
    words(c, 1.35, up(20), "20 °C", pos="left")
    words(c, 7.2, 7.1, "in the oven on the left, in the kitchen on the right, wool between")
    says(c, 13.2, 0.25, "computed")
