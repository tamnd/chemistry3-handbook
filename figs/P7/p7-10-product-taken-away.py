"""P7, Chapter 10, fig:duk-product-taken-away. The cobalt couple without and with bromobutane."""

import math

from _p7 import STRUT, page
from _p7_10 import cobalt, draw, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def divided(speed, amount):
    return [(e, i / math.sqrt(float(speed))) for e, i in cobalt(speed, amount)]


WITHOUT, WITH = divided("0.2", "0"), divided("0.1", "20")
assert abs(min(p[1] for p in WITHOUT) / min(p[1] for p in WITH) - 1) < 0.04


@figure("p7-10-product-taken-away", size=(FULL, 3.3), kind="graph",
        alt="Two measured curves, the current divided by the root of the scan speed. Dashed, without bromobutane: a first peak down to minus 40 and a second one up to 27. Solid, with bromobutane: the first peak is nearly the same, "
            "minus 41, but on the way back there is only a small hill of 7.")
def away(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (-1.6, -0.95), (-45, 32), box=(1.5, 1.25, 12.6, 7.25))
    f.axes("", "", "", "", xticks=(-1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1), yticks=(-40, -20, 0, 20), over=0.12)
    names(c, f, "potential against ferrocene, V", "current / root of the speed", down=0.85, up=0.2)
    zero(c, f)
    draw(c, f, WITHOUT, len(WITHOUT) // 2, colour="ink", width=1.7, dash="dashed", heads=(0, 0))
    draw(c, f, WITH, len(WITH) // 2, width=2.2, heads=(0.36, 0.42))
    c.text(f(-1.21, 26), STRUT + "without bromobutane", pos="right", gap=4)
    c.text(f(-1.325, 4), STRUT + "with bromobutane", pos="above left", gap=4, color="accent")
