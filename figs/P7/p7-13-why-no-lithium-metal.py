"""P7, Chapter 13, fig:pwr-why-no-lithium-metal. Lithium that lands as a metal, and lithium that goes into rooms."""

import math

from _p7_13 import BACK, CARBON, LITHIUM, MARK, STRUT, WATER, bead, box, page, tint

from chb.figlib import FULL, figure


@figure("p7-13-why-no-lithium-metal", size=(FULL, 2.6), kind="drawing",
        alt="Left: a flat layer of metal with one tall, thin tip that reaches far toward a wall. Four arrows end at the tip and only two at the flat part. Right: a stack of carbon sheets with an even edge. Arrows of the same number go into each gap, and balls "
            "of lithium sit in rows between the sheets.")
def metal(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.0, 5.4
    for x in (0.7, 7.4):
        box(c, x + (0.9 if x < 5 else 2.05), y0, x + 4.3, y1, colour=None, fill=tint(WATER, 0.87), layer=BACK)
        box(c, x + 4.3, y0, x + 4.75, y1, colour="muted", fill="white", width=0.7)
        c.text((x + 4.52, 5.75), STRUT + "wall")
    # metal
    x, m = 0.7, 3.1
    tip = [(x, y0), (x + 0.95, y0)]
    for k in range(81):
        y = y0 + (y1 - y0) * k / 80
        tip.append((x + 1.0 + 0.07 * math.sin(6 * y) + 1.9 * math.exp(-(((y - m) / 0.24) ** 2)), y))
    c.path([*tip, (x, y1)], closed=True, color=LITHIUM, width=1.1, fill=tint(LITHIUM, 0.5), layer=MARK)
    for dx, dy, l in ((0.15, 0.75, 0.75), (0.35, 0.28, 0.75), (0.35, -0.28, 0.75), (0.15, -0.75, 0.75)):
        a = (x + 2.95 + dx + 0.55, m + dy * 1.35)
        c.arrow(a, (x + 2.95 - 0.25 + 0.25 * (abs(dy) < 0.5), m + dy * 0.3), width=1.3, layer=MARK)
    for y in (1.6, 4.75):
        c.arrow((x + 2.4, y), (x + 1.3, y), width=1.3, layer=MARK)
    c.text((x + 1.6, 5.75), STRUT + "lithium metal")
    # host
    x = 7.4
    for k in range(7):
        y = y0 + 0.25 + 0.65 * k
        c.segment((x, y), (x + 2.0, y), color=CARBON, width=2.2, layer=MARK)
        if k < 6:
            for i in range(4 if k % 2 else 3):
                bead(c, x + 0.3 + 0.45 * i, y + 0.325, 0.15)
            c.arrow((x + 3.3, y + 0.325), (x + 2.15, y + 0.325), width=1.3, layer=MARK)
    c.text((x + 1.3, 5.75), STRUT + "graphite")
    c.text((2.9, 0.55), STRUT + "the tip gets the most")
    c.text((9.6, 0.55), STRUT + "each guest gets a room")
