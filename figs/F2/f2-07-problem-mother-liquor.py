"""F2, Chapter 7, fig:cry-problem-liquor. 400 g of sugar at three stages: in crystals and in the liquid."""

from _f2_07 import DEEP
from _f2_07_clean import DIRT, PRODUCT, crystals
from _f2_07_curves import SUGAR, at

from chb.figlib import FULL, figure

HOLDS = at(SUGAR, 20) / 100
FIRST = 400 - 160 * HOLDS
SECOND = 40 * HOLDS
assert abs(FIRST - 73.8) < 0.1 and abs(SECOND - 81.5) < 0.1


@figure("f2-07-problem-mother-liquor", size=(FULL, 2.1), panels=3, kind="map",
        alt="Three bars of the same height for 400 grams of sugar. First: all of it is dissolved in 160 grams of water. Second: a small part is crystals, the first crop, and the rest is dissolved. "
            "Third: the first crop, a second crop of about the same size, and the rest dissolved in 120 grams of water. A few dark dots of dirt stay in the liquid each time.")
def stages(*panels):
    words = [("hot", "160 g of water"), ("20 °C", "160 g of water"), ("20 °C, later", "120 g of water")]
    for k, c in enumerate(panels):
        c.view(-3.4, 6.6, -1.6, 8.3)
        h, crops = 7.0, [FIRST, SECOND][:k]
        c.path([(-2.2, 0), (1.8, 0), (1.8, h), (-2.2, h)], closed=True, fill=DEEP, color=None)
        y = 0.0
        for i, m in enumerate(crops):
            z = y + h * m / 400
            c.path([(-2.2, y), (1.8, y), (1.8, z), (-2.2, z)], closed=True, fill="white", color=None)
            crystals(c, lambda u, v: True, (-1.75, 1.35, y + 0.3, z - 0.3), 14, 0.34, 4 + i, 40)
            c.segment((-2.2, z), (1.8, z), color=PRODUCT, width=1.0)
            c.text((2.0, (y + z) / 2), f"crop {i + 1}: ?", pos="right", gap=0, size="small")
            y = z
        for i in range(8):
            c.circle((-1.7 + 0.95 * (i % 4), y + (h - y) * (0.3 + 0.4 * (i // 4))), 0.12, fill=DIRT, color=None)
        c.text((2.0, (y + h) / 2), "400 g" if k == 0 else "liquor: ?", pos="right", gap=0, size="small")
        c.path([(-2.2, 0), (1.8, 0), (1.8, h), (-2.2, h)], closed=True, width=1.0)
        c.text((-0.2, 7.75), words[k][0], gap=0)
        c.text((-0.2, -0.8), words[k][1], gap=0, size="small")
