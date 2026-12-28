"""T2, Chapter 3, fig:cdc-row-of-resistances. The wall with wool outside, as boxes whose lengths are the resistances."""

from _t2_03 import BRICK, FULL, GREY, HEAT, MARK, STILL, WATER, WOOL_OUT, degrees, falls, figure, flux, graph, page, rect, words


@figure("t2-03-row-of-resistances", size=(FULL, 2.7), kind="graph",
        alt="A row of four boxes: air 0.125, brick 0.36, wool 2.5 and air 0.04. Their lengths are to scale, so the wool is by far the "
            "longest. Over the row one straight line falls evenly from 20 degrees to 0 degrees.")
def views(c):
    page(c, FULL, 2.7)
    x0, scale = 1.3, 11.6 / sum(WOOL_OUT)
    j, t = falls(WOOL_OUT, 20, 0)
    up = lambda v: 2.9 + 3.0 * v / 20                               # noqa: E731
    x = x0
    edge = [x0]
    for r, ink, name in zip(WOOL_OUT, (WATER, BRICK, STILL, WATER), ("", "brick", "wool", ""), strict=True):
        rect(c, x, 1.25, x + r * scale, 2.2, colour=ink, fill=ink, k=0.75, width=1.0)
        if name:
            words(c, x + r * scale / 2, 1.73, name)
        x += r * scale
        edge.append(x)
    flux(c, (0.35, 1.72), (x0 - 0.05, 1.72), "heat", width=1.6)
    flux(c, (x + 0.02, 1.72), (x + 0.6, 1.72), "heat", width=1.6)
    for a, v in zip(edge, t, strict=True):
        c.segment((a, 2.2), (a, up(v)), color=GREY, width=0.6, dash="dashed")
        c.circle((a, up(v)), 0.09, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
    c.segment((edge[0], up(20)), (edge[-1], up(0)), color=HEAT, width=1.8)
    c.segment((edge[0], up(0)), (edge[-1], up(0)), color=GREY, width=0.7)
    words(c, edge[0] - 0.1, up(20), "20 °C", pos="left", colour=HEAT)
    words(c, edge[2] + 0.12, up(t[2]) + 0.22, f"{t[2]:.0f} °C behind the brick", pos="right", colour=HEAT)
    words(c, edge[-1] - 0.05, up(0) + 0.65, "0 °C", pos="left", colour=HEAT)
    for a, b, name in ((edge[0], edge[1], "0.125"), (edge[1], edge[2], "0.36"), (edge[2], edge[3], "2.5"), (edge[3], edge[4], "0.04")):
        words(c, (a + b) / 2, 0.85, name)
    words(c, 7.1, 0.3, "resistance in m² K/W, the lengths are to scale")
    words(c, edge[0], 0.3, "air", colour=WATER)
    words(c, edge[-1], 0.3, "air", colour=WATER)
