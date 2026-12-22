"""P1, Chapter 1, fig:ato-oil-on-a-pond. A teaspoon of oil on half an acre, and the layer from the side."""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

AREA, OIL = 2000.0, 5e-6                                  # m2 and m3
THICK = OIL / AREA * 1e9                                  # nm
CHAIN = 17 * 0.1265                                       # nm: 18 atoms of carbon in a zigzag, 0.1265 nm along the chain for each bond
assert f"{THICK:.1f}" == "2.5" and f"{CHAIN:.1f}" == "2.2" and round(2 * math.sqrt(AREA / math.pi)) == 50


@figure("p1-01-oil-on-a-pond", size=(FULL, 2.6), panels=2, ratios=(1, 1.25), kind="particles",
        alt="Left, a pond from above with small waves and a round calm patch 50 metres wide. Right, a cut through the "
            "surface, enlarged: on the water stands one row of long chains side by side, 2.5 nanometres high, and air is "
            "above them.")
def oil(a, b):
    a.view(-3.1, 3.1, -2.6, 2.6)
    a.path([(-3, -2.1), (3, -2.1), (3, 2.1), (-3, 2.1)], closed=True, fill=tint(MARK, 0.75), color=None)
    for j in range(9):
        y = -1.9 + 0.47 * j
        for i in range(8):
            x = -2.8 + 0.74 * i + 0.3 * (j % 2)
            if math.hypot(x + 0.2, y) > 1.65 and x + 0.4 < 3:
                a.path([(x + 0.05 * t, y + 0.07 * math.sin(math.pi * t / 4)) for t in range(9)], color=MARK, width=0.8)
    a.circle((0, 0), 1.4, fill="white", color=None)
    a.circle((0, 0), 1.4, fill=tint(GRAIN, 0.8), color=GRAIN, width=0.8)
    a.arrow((-1.35, 0), (1.35, 0), both=True, width=0.9)
    a.text((0, 0.35), "50 m")
    a.text((0, -0.45), "calm")
    a.caption = "the pond from above"
    b.view(-1.4, 6.0, -1.55, 3.65)
    b.path([(-0.2, -1.3), (5.9, -1.3), (5.9, 0), (-0.2, 0)], closed=True, fill=tint(MARK, 0.75), color=None)
    b.text((2.9, -0.65), "water")
    for i in range(13):
        x = 0.15 + 0.46 * i
        b.path([(x + (0.07 if k % 2 else -0.07), 0.22 + k * 2.2 / 17) for k in range(18)], color=GRAIN, width=1.3)
        b.circle((x, 0.08), 0.13, fill=tint(GRAIN, 0.4), color=GRAIN, width=0.7)
    b.arrow((-0.55, 0), (-0.55, 2.5), both=True, width=0.9)
    b.text((-0.65, 1.25), "2.5 nm", pos="left")
    b.text((2.9, 3.05), "air")
    b.caption = "the layer from the side"
