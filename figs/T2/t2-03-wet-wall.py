"""T2, Chapter 3, fig:cdc-wet-wall. Brick and wool in two orders, and the dew point of the room."""

from _t2_03 import (
    BACK,
    BRICK,
    FULL,
    HEAT,
    MARK,
    WATER,
    WOOL_IN,
    WOOL_OUT,
    boundary,
    degrees,
    falls,
    figure,
    graph,
    hatch,
    page,
    rect,
    says,
    under,
    words,
)
)

DEW = 12                                                            # °C, for air of 20 °C with 60 % of the vapour that it can hold


@figure("t2-03-wet-wall", size=(FULL, 3.0), kind="graph",
        alt="Two cuts through a wall. With the wool outside the boundary of brick and wool has 17 degrees, over the dashed line of the dew point at 12 "
            "degrees. With the wool inside the boundary has 3 degrees, far under the line, and drops of water sit on the cold brick.")
def views(c):
    page(c, FULL, 3.0)
    y0, y1 = 1.2, 6.2
    up = lambda v: y0 + 0.35 + 4.2 * v / 20                         # noqa: E731
    for x, order, name in ((0.7, WOOL_OUT, "wool outside"), (7.3, WOOL_IN, "wool inside")):
        t = falls(order, 20, 0)[1]
        first = 3.0 if order is WOOL_OUT else 1.3
        at = [x + 0.2, x + 0.7, x + 0.7 + first, x + 5.0, x + 5.5]
        spots = ((at[1], at[2], "brick"), (at[2], at[3], "wool")) if order is WOOL_OUT else ((at[1], at[2], "wool"), (at[2], at[3], "brick"))
        for a, b, what in spots:
            if what == "brick":
                rect(c, a, y0, b, y1, colour=BRICK, fill=BRICK, k=0.84, width=1.0, layer=BACK)
            else:
                hatch(c, a, y0, b, y1)
            words(c, (a + b) / 2, 0.8, what)
        c.segment((x, up(DEW)), (x + 5.7, up(DEW)), color=WATER, width=1.1, dash="dashed")
        c.path([(x, up(20))] + [(a, up(v)) for a, v in zip(at, t, strict=True)] + [(x + 5.7, up(0))], color=HEAT, width=2.0)
        c.circle((at[2], up(t[2])), 0.11, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        words(c, x + 2.85, 6.95, name)
        words(c, at[2] + (0.15 if order is WOOL_IN else -0.15), up(t[2]) + (0.35 if order is WOOL_IN else -0.55), f"{t[2]:.0f} °C", pos="right" if order is WOOL_IN else "left",
              colour=HEAT)
        if order is WOOL_IN:
            for d in (5.0, 6.3, 7.4, 8.6, 9.6):
                c.circle((at[2] + 0.11, up(d)), 0.08, fill=WATER, color=WATER, width=0.5, layer=MARK)
                c.path([(at[2] + 0.06, up(d) + 0.05), (at[2] + 0.11, up(d) + 0.2), (at[2] + 0.16, up(d) + 0.05)], closed=True, fill=WATER, color=WATER, width=0.5)
            words(c, at[2] + 0.35, up(7.4), "water collects", pos="right", colour=WATER)
    words(c, 6.45, up(DEW) + 0.35, "12 °C", pos="center", colour=WATER)
    words(c, 0.7, 0.25, "dashed: at 12 °C the air of the room begins to drop its water", pos="right", colour=WATER)
    says(c, 13.2, 0.25, "computed")
