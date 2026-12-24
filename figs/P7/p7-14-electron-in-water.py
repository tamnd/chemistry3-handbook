"""P7, Chapter 14, fig:abs-electron-in-water. A fast way and a slow way out of the water."""

import math

from _p7 import ELECTRON, STRUT, WATER, electron, page
from _p7_04 import water
from _p7_14 import COUPLES, level, say, tint

from chb.figlib import BACK, FULL, figure

LIGHT, POTENTIAL = 3.7, -2.88                   # eV [luckhaus2017], V [wikipediasolvatedelectron2026]
SLOW = -level(POTENTIAL)
assert round(SLOW, 2) == 1.56 and round(LIGHT - SLOW, 1) == 2.1 and POTENTIAL < COUPLES["Na"]
FREE = ((-1.25, 0.75, 75), (0.0, 1.3, 200), (1.3, 0.7, 250), (-1.0, -0.75, 30), (0.2, -0.1, 330), (1.05, -1.2, 140))     # when nothing holds the six molecules


@figure("p7-14-electron-in-water", size=(FULL, 2.75), kind="three-views",
        alt="Three views. Left: an electron in a hole between six molecules of water, and each of them points one hydrogen at it. Middle: light has taken the electron out for 3.7 electronvolts, and the six molecules still point at the empty hole. "
            "Right: after a slow way for 1.56 electronvolts the six molecules stand in all ways, and the hole is gone.")
def ways(c):
    page(c, FULL, 2.75)
    for n, title in enumerate(("in the water", "fast: light", "slow: at rest all the way")):
        x0 = 0.2 + 4.45 * n
        x, y = x0 + 2.08, 2.3
        c.text((x, 6.6), STRUT + r"\textbf{" + title + "}")
        c.path([(x0, 0.2), (x0 + 4.16, 0.2), (x0 + 4.16, 4.4), (x0, 4.4)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        c.segment((x0, 4.4), (x0 + 4.16, 4.4), color=WATER, width=0.7)
        near = 1.42
        for k in range(6):
            a = 60 * k
            t = math.radians(a)
            if n < 2:
                water(c, x + near * math.cos(t), y + near * math.sin(t), a + 180 + (52.2 if k % 2 else -52.2), s=0.62)
            else:
                water(c, x + FREE[k][0], y + FREE[k][1], FREE[k][2], s=0.62)
        if n == 0:
            c.circle((x, y), 0.55, color=ELECTRON, width=0.7, dash="dotted", fill=tint(ELECTRON, 0.8))
            electron(c, x, y)
        else:
            electron(c, x, 5.75)
            if n == 1:
                c.circle((x, y), 0.55, color=ELECTRON, width=0.7, dash="dotted")
            c.arrow((x, y if n == 1 else 4.45), (x, 5.55), color="accent", width=1.2)
            say(c, (x, 5.0), "3.7 eV" if n == 1 else "1.56 eV", color="accent", gap=5)
