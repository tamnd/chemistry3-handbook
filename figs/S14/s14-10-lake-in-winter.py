"""S14, Chapter 10, fig:ice-lake-in-winter. A lake in autumn, when it is mixed, and in winter, with layers under the ice."""

import math

from _s14 import page
from _s14_10 import ICE_FILL, ICE, WET

from chb.figlib import BACK, FILL, FULL, figure, tint

GROUND = "#8B7355"
W, TOP, DEEP = 6.05, 5.1, 3.6


def bowl(x0, y):
    """Half the width of the lake at the height y."""
    return W / 2 * (1 - 0.42 * ((TOP - y) / DEEP) ** 2.2)


def layer(c, x0, y1, y2, fill):
    m = x0 + W / 2
    ys = [y1 + (y2 - y1) * k / 12 for k in range(13)]
    c.path([(m - bowl(x0, y), y) for y in ys] + [(m + bowl(x0, y), y) for y in reversed(ys)], closed=True, color=None, fill=fill, layer=FILL)


def fish(c, x, y, s=1.0, way=1):
    body = [(x + way * s * 0.34 * math.cos(t), y + s * 0.13 * math.sin(t)) for t in [2 * math.pi * k / 24 for k in range(24)]]
    c.path([(x - way * s * 0.28, y), (x - way * s * 0.55, y + 0.15 * s), (x - way * s * 0.55, y - 0.15 * s)], closed=True, fill="#6B7280", color="#374151", width=0.7)
    c.path(body, closed=True, fill="#9CA3AF", color="#374151", width=0.7)
    c.circle((x + way * s * 0.2, y + 0.03 * s), 0.022, fill="ink", width=0.2)


@figure("s14-10-lake-in-winter", size=(FULL, 2.8), kind="drawing",
        alt="Two cuts through a lake. In autumn arrows go down with the cooled water and up with the warmer water, and all of it is near 4 °C. In winter a sheet of ice lies on top "
            "at 0 °C, under it the water is near 0 °C, further down 2 °C and at the bottom 4 °C, where two fish stay.")
def lake(c):
    page(c, FULL, 2.8)
    for x0 in (0.35, 7.05):
        c.path([(x0, TOP + 0.35), *[(x0 + W / 2 - bowl(x0, TOP - DEEP * k / 20), TOP - DEEP * k / 20) for k in range(21)],
                *[(x0 + W / 2 + bowl(x0, TOP - DEEP * (1 - k / 20)), TOP - DEEP * (1 - k / 20)) for k in range(21)], (x0 + W, TOP + 0.35), (x0 + W, 0.95), (x0, 0.95)],
               closed=True, fill=tint(GROUND, 0.6), color=None, layer=BACK)
    # autumn: one colour, and the water goes round
    x0 = 0.35
    c.text((x0, 6.75), "(a)", pos="right", gap=0)
    c.text((x0 + W / 2, 6.35), "cold air", size="small")
    layer(c, x0, TOP, TOP - DEEP, tint(WET, 0.72))
    c.segment((x0, TOP), (x0 + W, TOP), color=WET, width=1.1)
    for x, way in ((x0 + 1.75, -1), (x0 + W / 2, 1), (x0 + W - 1.75, -1)):
        a, b = (TOP - 0.4, TOP - 2.9)
        c.arrow((x, a if way < 0 else b), (x, b if way < 0 else a), color=WET if way < 0 else "#B3471B", width=2.0)
    c.text((x0 + 1.55, TOP - 1.7), "sinks", pos="left", gap=0, size="small", color=WET)
    c.text((x0 + W / 2 + 0.15, TOP - 1.7), "rises", pos="right", gap=0, size="small", color="#B3471B")
    c.text((x0 + W / 2, TOP - 3.3), "4 °C at the end", size="small")
    c.text((x0 + W / 2, 0.45), "autumn: mixed", size="small")
    # winter: layers
    x0 = 7.05
    c.text((x0, 6.75), "(b)", pos="right", gap=0)
    c.text((x0 + W / 2, 6.35), "frost", size="small")
    n = 12
    for k in range(n):
        layer(c, x0, TOP - 0.45 - (DEEP - 0.45) * k / n, TOP - 0.45 - (DEEP - 0.45) * (k + 1) / n, tint(WET, 0.9 - 0.32 * k / n))
    c.polygon([(x0 + 0.03, TOP - 0.45), (x0 + W - 0.03, TOP - 0.45), (x0 + W, TOP + 0.05), (x0, TOP + 0.05)], fill=ICE_FILL, color=ICE, width=1.1)
    c.text((x0 + W / 2, TOP - 0.2), "ice", size="small")
    c.text((x0 + W / 2, TOP - 0.85), "0 °C", size="small")
    c.text((x0 + W / 2, TOP - 1.95), "2 °C", size="small")
    c.text((x0 + W / 2, TOP - 3.25), "4 °C, the densest", size="small")
    fish(c, x0 + 1.75, TOP - 2.65)
    fish(c, x0 + 4.45, TOP - 2.55, way=-1)
    c.text((x0 + W / 2, 0.45), "winter: in layers", size="small")
