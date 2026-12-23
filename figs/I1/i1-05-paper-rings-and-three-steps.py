"""I1, Chapter 5, Section 6: the paper with three holes and the five balls of clay, at half the size of the lab."""

import math

from _i1_05 import FINE, SHADE, M, page
from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
HOLES = ((4, 1.45), (5, 2.0), (6, 3.0))                                        # cm on the table
BALLS = dict(zip(M, (1.4, 1.9, 2.7, 2.9, 3.3), strict=True))


@figure("i1-05-lab-clay-ring", size=(0.95 * FULL, 2.45), kind="drawing",
        alt="Top, a sheet of paper with three round holes. Around the first stand four small red circles, around the second five, and "
            "around the third six. The holes are 1.45, 2.0 and 3.0 centimetres wide. Under the paper lie five balls of clay in five colours: "
            "Li 1.4, Na 1.9, K 2.7, Rb 2.9 and Cs 3.3 centimetres.")
def lab(c):
    page(c, 0.95 * FULL, 2.45)
    c.fixed = 1.0                                                              # one centimetre of the drawing is one on the page
    c.polygon([(0.2, 2.6), (12.4, 2.6), (12.6, 6.1), (0.4, 6.1)], fill="#FBF5E6", width=1.0)
    for (n, d), x in zip(HOLES, (2.0, 5.9, 10.2), strict=True):
        r, y = d / 4, 4.6
        c.circle((x, y), r, fill="#64748B", width=1.1)
        for i in range(n):
            a = 90 + 360 * i / n
            c.circle((x + (r + 0.3) * _cos(a), y + (r + 0.3) * _sin(a)), 0.18, fill=el.colour("O"), width=0.6)
        c.text((x, 2.95), f"{n} oxygen, {d} cm", size=FINE)
    for m, x in zip(M, (1.0, 3.4, 6.0, 8.7, 11.4), strict=True):
        r = BALLS[m] / 4
        c.circle((x, 1.45), r, fill=SHADE[m], width=0.9)
        c.label((x, 1.45), rf"\mathrm{{{m}}}", pos="center", size=FINE, color="white" if m in ("K", "Cs", "Rb", "Li") else "ink")
        c.text((x, 0.3), f"{BALLS[m]} cm", size=FINE)


def _cos(a):
    return math.cos(math.radians(a))


def _sin(a):
    return math.sin(math.radians(a))
