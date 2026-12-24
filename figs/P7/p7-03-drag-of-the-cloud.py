"""P7, Chapter 3, fig:com-drag-of-the-cloud. The two brakes on a plus ion that walks to the right."""

import math

from _p7 import ANION, CATION, STRUT, ion, page
from _p7_03 import haze

from chb.figlib import FULL, figure


@figure("p7-03-drag-of-the-cloud", size=(FULL, 2.6), kind="drawing",
        alt="Left: a plus ion with an arrow to the right. All round it, in the haze of its cloud, arrows point to the left. Right: the same ion with an arrow "
            "to the right, and the middle of its haze lies behind it at the left. An arrow from the ion to the middle of the haze is the pull "
            "back.")
def brakes(c):
    page(c, FULL, 2.6)
    y, lam = 3.5, 1.05
    x = 3.3
    haze(c, x, y, lam, out=2.1, dark=0.6)
    c.circle((x, y), lam, color="muted", width=0.7, dash="dashed")
    for dy in (-1.5, -0.9, 0.9, 1.5):
        w = 0.8 * math.exp(-abs(dy) / 2.2)
        for dx in (-0.75, 0.95):
            c.arrow((x + dx + 0.5 * w, y + dy), (x + dx - 0.5 * w, y + dy), color=ANION, width=1.1)
    for dx in (-1.55, 1.75):
        c.arrow((x + dx + 0.3, y), (x + dx - 0.3, y), color=ANION, width=1.1)
    ion(c, x, y, 1, 0.2)
    c.arrow((x + 0.25, y), (x + 1.1, y), color=CATION, width=1.8)
    c.text((x, 6.2), STRUT + "first brake: wind from the front")
    c.text((x, 0.55), STRUT + "cloud and water flow to the left")
    x = 10.2
    haze(c, x - 0.55, y, lam, out=2.1, dark=0.6)
    c.circle((x - 0.55, y), lam, color="muted", width=0.7, dash="dashed")
    c.circle((x - 0.55, y), 0.08, color=ANION, width=1.2, fill="white")
    ion(c, x, y, 1, 0.2)
    c.arrow((x + 0.25, y), (x + 1.1, y), color=CATION, width=1.8)
    c.segment((x - 0.55, y - 0.1), (x - 0.55, y - 1.35), color=ANION, width=0.6)
    c.text((x - 0.55, y - 1.4), STRUT + "middle of the cloud", pos="below", color=ANION, gap=1)
    c.arrow((x, y + 0.45), (x - 0.6, y + 0.45), color=ANION, width=1.8)
    c.text((x - 0.3, y + 1.1), STRUT + "pull back", pos="above", color=ANION, gap=1)
    c.text((x, 6.2), STRUT + "second brake: the cloud comes late")
    c.text((x, 0.55), STRUT + "the ion walks on, the haze is behind")
