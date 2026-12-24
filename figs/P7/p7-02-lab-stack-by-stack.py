"""P7, Chapter 2, fig:sit-lab-stack-by-stack. The pile of the home lab with two pairs, from the side."""

from _p7 import COPPER, STRUT, WATER, ZINC, page
from _p7_02 import dial, slab

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
H = 0.42


@figure("p7-02-lab-stack-by-stack", size=(FULL, 2.5), kind="apparatus",
        alt="Two pairs on a plate: zinc, wet paper, copper, zinc, wet paper, copper. The zinc ends stick out to the left and the copper "
            "ends to the right. The black wire of a meter for volts goes to the lowest zinc, the red wire to the highest copper. A "
            "resistor of 100 ohm is joined between the same two ends with dashed wires.")
def stack(c):
    page(c, FULL, 2.5)
    x0, x1, y = 4.7, 8.7, 1.05
    c.path([(x0 - 1.3, y - 0.22), (x1 + 1.3, y - 0.22), (x1 + 1.3, y), (x0 - 1.3, y)], closed=True, width=0.7, fill="white")
    c.text(((x0 + x1) / 2, y - 0.25), STRUT + "dry plastic plate", pos="below", gap=1)
    ends = []
    for k in range(2):
        slab(c, x0 - 0.9, x1, y, y + H, ZINC, "zinc")
        ends.append((x0 - 0.9, y + H / 2))
        slab(c, x0, x1, y + H, y + 2 * H, WATER, "wet paper", light=0.72)
        slab(c, x0, x1 + 0.9, y + 2 * H, y + 3 * H, COPPER, "copper")
        ends.append((x1 + 0.9, y + 2.5 * H))
        if k == 0:
            c.arrow((x1 + 1.7, y + 3 * H), (x1 + 0.95, y + 3 * H), width=0.8)
            c.text((x1 + 1.75, y + 3 * H), STRUT + "metal on metal", pos="right", gap=1)
        y += 3 * H
    low, high = ends[0], ends[-1]
    top = 5.35
    ph.wire(c, [low, (1.0, low[1]), (1.0, top), (6.25, top)])
    c.path([high, (12.4, high[1]), (12.4, top), (7.15, top)], color="#BE123C", width=1.1)
    dial(c, 6.7, top, "", 0.45)
    c.text((3.2, top), STRUT + "black wire", pos="above", gap=2)
    c.text((10.2, top), STRUT + "red wire", pos="above", color="#BE123C", gap=2)
    m = 4.25
    c.path([(2.0, low[1]), (2.0, m), (6.0, m)], width=0.8, dash="dashed")
    c.path([(7.4, m), (11.4, m), (11.4, high[1])], width=0.8, dash="dashed")
    c.circle((2.0, low[1]), 0.06, width=0.5, fill="ink")
    c.circle((11.4, high[1]), 0.06, width=0.5, fill="ink")
    ph.resistor(c, (6.0, m), (7.4, m), iec=True, size=0.95)
    c.text((7.6, m), STRUT + "100 ohm, second reading", pos="above right", gap=1)
