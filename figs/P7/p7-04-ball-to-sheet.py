"""P7, Chapter 4, fig:lay-ball-to-sheet. The same cloud around a small ball, a larger one, and at a wall."""

import math

from _p7 import CATION, STRUT, page, tint
from _p7_04 import flat_haze

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib import physics as ph

LAM, OUT, Y = 0.62, 3.0, 2.85
BLUE = "#1D4ED8"


def around(c, x, y, a, clip=None):
    """The haze round a ball with the radius a: the shade falls with (a/r) exp(-(r-a)/LAM)."""
    end = a / (a + OUT * LAM) * math.exp(-OUT)
    for k in range(40):
        r = a + OUT * LAM * (1 - k / 40)
        m = r - OUT * LAM / 80
        shade = 0.7 * (a / m * math.exp(-(m - a) / LAM) - end) / (1 - end)
        c.circle((x, y), r, color=None, fill=tint(BLUE, 1 - shade), layer=BACK)


@figure("p7-04-ball-to-sheet", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures. A small plus ball in a round haze of minus charge. A larger ball with a haze of the same thickness. A flat plus wall with "
            "a flat haze in front of it. A bar with the length of the Debye length is the same in all three.")
def grow(c):
    page(c, FULL, 2.2)
    for x, a, words in ((2.0, 0.22, "an ion"), (6.4, 0.95, "a larger ball")):
        around(c, x, Y, a)
        c.circle((x, Y), a, width=0.8, fill=tint(CATION, 0.55), layer=MARK)
        ph.dimension(c, (x + a, Y), (x + a + LAM, Y), r"", color="ink", ext=False)
        c.text((x, 0.3), STRUT + words)
        c.label((x + a + LAM / 2 + 0.1, Y - 0.12), r"\lambda_\mathrm{D}", pos="below", gap=0)
    c.path([(9.9, 0.85), (10.6, 0.85), (10.6, 4.85), (9.9, 4.85)], closed=True, width=0.8, fill=tint(CATION, 0.55))
    flat_haze(c, 10.6, 0.85, 4.85, LAM, out=OUT)
    ph.dimension(c, (10.6, Y), (10.6 + LAM, Y), r"", color="ink", ext=False)
    c.label((10.6 + LAM / 2 + 0.1, Y - 0.12), r"\lambda_\mathrm{D}", pos="below", gap=0)
    c.text((11.3, 0.3), STRUT + "a wall")
