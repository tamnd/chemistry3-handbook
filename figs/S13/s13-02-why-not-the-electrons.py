"""S13, Chapter 2, fig:foi-football. A football meets a drop of water: the masses have the ratio of an alpha particle and an
electron, about 7300 to 1. The two sizes are to scale: 430 g and 22 cm, and a drop of 0.06 g, which is 4.8 mm wide."""

import math

from _s13 import page

from chb.figlib import WIDE, figure, tint

BALL, DROP = 430.0, 430.0 / 7294.3               # g
assert round(DROP, 2) == 0.06
WIDTH = 2 * (3 * DROP / (4 * math.pi)) ** (1 / 3)        # cm, a round drop of water
assert abs(WIDTH - 0.48) < 0.01


@figure("s13-02-why-not-the-electrons", size=(WIDE, 1.3), kind="drawing",
        alt="A football of 430 g flies towards a drop of water of 0.06 g. The path of the ball goes on in a straight line after "
            "the drop.")
def football(c):
    page(c, WIDE, 1.3)
    y, r = 1.75, 1.1
    x = 2.0
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    five = [(x + 0.4 * math.cos(math.radians(90 + 72 * k)), y + 0.4 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    c.polygon(five, fill="#1F2937", color="ink", width=0.6)
    for k, p in enumerate(five):
        a = math.radians(90 + 72 * k)
        c.segment(p, (x + 0.75 * math.cos(a), y + 0.75 * math.sin(a)), color="ink", width=0.7)
        for s in (-22, 22):
            b = a + math.radians(s)
            c.segment((x + 0.75 * math.cos(a), y + 0.75 * math.sin(a)), (x + 1.08 * math.cos(b), y + 1.08 * math.sin(b)), color="ink", width=0.7)
    c.arrow((x + r + 0.1, y), (6.0, y), color="ink", width=1.6)
    c.circle((6.35, y), r * WIDTH / 22, fill=tint("#1D4ED8", 0.4), color="#1D4ED8", width=0.5)
    c.arrow((6.7, y), (10.3, y), color="ink", width=1.6, dash="dashed")
    c.text((x, 0.6), "430 g", pos="below", gap=1)
    c.text((6.35, y - 0.1), "0.06 g", pos="below", gap=3)
