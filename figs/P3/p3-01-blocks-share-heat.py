"""P3, Chapter 1, fig:zer-blocks-share-heat. 100 g of water at 50 °C in a metal cup inside 200 g of water at 20 °C: both temperatures against the time.

The model of interactive/blocks-share-heat: the flow of heat is proportional to the difference. The time of the wall is a guess, 2.5 min.
"""

import math

from _p3 import STRUT, page, tint
from _p3_01 import COLD, GREY, WARM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.6
M1, A1, M2, A2, TAU = 100, 50.0, 200, 20.0, 2.5
END = (M1 * A1 + M2 * A2) / (M1 + M2)
assert END == 30 and abs(M1 * 4.18 * (A1 - END) - 8360) < 1e-6 and abs(M2 * 4.18 * (END - A2) - 8360) < 1e-6


@figure("p3-01-blocks-share-heat", size=(W, H), kind="graph",
        alt="Left: a box of foam with 200 grams of cold water, and in it a thin metal cup with 100 grams of warm water. Arrows of heat go from the cup outwards. Right: the temperature against the "
            "time. The warm water falls from 50 degrees, the cold water climbs from 20 degrees, and both end at 30 degrees, not in the middle at 35.")
def share(c):
    page(c, W, H)
    c.polygon([(0.2, 0.9), (4.6, 0.9), (4.6, 4.7), (0.2, 4.7)], fill=tint(GREY, 0.8), color=GREY, width=0.8)
    c.polygon([(0.55, 1.25), (4.25, 1.25), (4.25, 4.35), (0.55, 4.35)], fill=tint(COLD, 0.75), color=COLD, width=0.8)
    c.polygon([(1.55, 1.95), (3.25, 1.95), (3.25, 4.35), (1.55, 4.35)], fill=tint(WARM, 0.75), color="ink", width=1.4)
    c.text((2.4, 3.55), STRUT + "100 g", color="ink")
    c.text((2.4, 3.05), STRUT + "50 °C", color="ink")
    c.text((1.05, 1.62), STRUT + "200 g", pos="right", gap=0)
    c.text((2.55, 1.62), STRUT + "20 °C", pos="right", gap=0)
    for a, b in (((1.75, 2.5), (0.95, 2.5)), ((3.05, 2.5), (3.85, 2.5))):
        c.arrow(a, b, color=WARM, width=1.6)
    c.text((2.4, 0.5), STRUT + "foam keeps the room out", color="mutedtext")
    f = ph.Frame(c, (0, 12), (15, 55), box=(6.2, 1.0, 12.3, 5.6))
    f.axes("t", r"\text{temperature}", "min", "°C", xticks=(0, 3, 6, 9, 12), yticks=(20, 30, 40, 50))
    f.curve(lambda t: END + (A1 - END) * math.exp(-t / TAU), 0, 12, color=WARM)
    f.curve(lambda t: END + (A2 - END) * math.exp(-t / TAU), 0, 12, color=COLD, dash="dashed")
    c.text(f(1.9, 42.5), STRUT + "100 g", pos="right", color=WARM, gap=1)
    c.text(f(2.1, 23.2), STRUT + "200 g", pos="right", color=COLD, gap=1)
    c.text(f(11.9, 33.5), STRUT + "both at 30 °C", pos="left", gap=0)
