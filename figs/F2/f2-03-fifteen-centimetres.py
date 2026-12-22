"""F2, Chapter 3, fig:eha-fifteen-centimetres. A hood and a person seen from above: the air curls between the body and the opening."""

from _f2_03 import GOOD, LIQUID, SKIN, STEEL, place, spline, vapour

from chb.figlib import WIDE, figure, tint

AIR = "#3B78A8"
SCALE = 3.6 / 0.75          # units for a metre: the hood is 0.75 m deep
LINE = 0.15 * SCALE


@figure("f2-03-fifteen-centimetres", size=(WIDE, 2.9), kind="drawing",
        alt="Seen from above. A person stands before the opening of a hood. Arrows of air pass on both sides of the person into the hood and to the back. Between the chest and "
            "the opening two arrows turn round. A bottle at the front edge stands there and its vapour dots drift to the chest. A second bottle stands behind a dashed line, "
            "15 cm behind the opening, and its dots go to the back.")
def fifteen(c):
    c.view(0, 10.7, 0, 7.3)
    x0, x1, y0 = 1.6, 8.4, 3.0
    y1 = y0 + 3.6
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(AIR, 0.93), color=None)
    c.path([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], width=1.4)
    c.segment((x0 + 0.1, y1 - 0.45), (x1 - 0.1, y1 - 0.45), color=STEEL, width=2.0)
    c.segment((x0, y0 + LINE), (x1, y0 + LINE), color=GOOD, width=1.2, dash="dashed")
    c.segment((x1 + 0.3, y0), (x1 + 0.3, y0 + LINE), color=GOOD, width=0.9, arrow="<->")
    c.text((x1 + 0.35, y0 + LINE / 2), "15 cm", pos="right", gap=3, color=GOOD)
    c.text((x1 + 0.12, y1 - 0.45), "baffle", pos="right", gap=3)
    for side in (-1, 1):
        for d, e in ((1.75, 2.0), (2.6, 2.8)):
            c.path(spline([(5 + side * (d + 0.05), 0.5), (5 + side * d, 1.6), (5 + side * (d - 0.15), 3.2), (5 + side * e * 0.85, 5.2), (5 + side * e * 0.8, 5.95)], 7),
                   color=AIR, width=0.9, arrow="->")
        c.path(spline([(5 + side * 1.35, 2.35), (5 + side * 1.1, 3.05), (5 + side * 0.6, 3.15), (5 + side * 0.35, 2.75), (5 + side * 0.75, 2.5)], 7), color=LIQUID, width=1.1, arrow="->")
    body = spline([(-1.3, 0), (-1.0, 0.42), (0, 0.5), (1.0, 0.42), (1.3, 0), (1.0, -0.4), (0, -0.48), (-1.0, -0.4)], 7, closed=True)
    c.polygon(place(body, (5, 1.75)), fill="white", width=1.0)
    c.circle((5, 1.85), 0.42, fill=tint(STEEL, 0.35), color=STEEL, width=0.9)
    c.polygon([(4.88, 2.24), (5.12, 2.24), (5, 2.42)], fill=tint(SKIN, 0.6), color=SKIN, width=0.6)
    for x, y in ((5.0, y0 + 0.28), (5.0, y0 + 1.65)):
        c.circle((x, y), 0.25, fill=tint(LIQUID, 0.55), width=1.0)
        c.circle((x, y), 0.1, fill="white", width=0.8)
    vapour(c, (5, 3), [(-0.4, 0.2), (0.45, 0.1), (-0.75, -0.1), (0.75, -0.2), (-0.35, -0.25), (0.3, -0.35), (1.0, -0.45)])
    vapour(c, (5, 4.65), [(0.05, 0.45), (-0.2, 0.7), (0.25, 0.9), (0, 1.15), (0.35, 1.3)])
    c.text((0.1, 1.2), "air of", pos="right", gap=0)
    c.text((0.1, 0.75), "the room", pos="right", gap=0)
