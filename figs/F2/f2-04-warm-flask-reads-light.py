"""F2, Chapter 4, fig:wei-warm-flask. The same empty flask at 60 and at 20 degrees, and the air that is in it."""

import math

from _f2_04 import PUSH, WATER, scale, tint, up_arrows

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

R, M, P = 8.314462618, 28.97, 101.325          # J/(mol K), g/mol for dry air, kPa


def air(t):
    """The mass of 100 mL of dry air at t degrees, in milligrams."""
    return 1000 * P * 0.100 * M / (R * (t + 273.15))


assert abs(air(20) - 120.4) < 0.05 and abs(air(60) - 106.0) < 0.05 and abs(air(20) - air(60) - 14.5) < 0.06


@figure("f2-04-warm-flask-reads-light", size=(WIDE, 2.7), kind="drawing",
        alt="Two scales with the same empty flask of 100 millilitres. Left, at 60 degrees: air rises along the flask, the flask holds 106 "
            "milligrams of air, and the scale shows 61.2041 grams. Right, at 20 degrees: the flask holds 120 milligrams of air, and the scale "
            "shows 61.2185 grams.")
def warm_flask(c):
    for x, t, words, colour in ((0, 60, "61.2041 g", PUSH), (7.2, 20, "61.2185 g", WATER)):
        top = scale(c, x, 0, words, w=4.4, h=1.1)
        k = 0.42
        shape = [(0, 0), (0.92, 0), (1, 0.1), (0.99, 0.2), (0.42, 2.2), (0.42, 3.0)]
        pts = [(x + 2.6 * k * r, top + 2.6 * k * z) for r, z in shape] + [(x - 2.6 * k * r, top + 2.6 * k * z) for r, z in reversed(shape)]
        c.path(pts, color=None, closed=True, fill=tint(colour, 0.86))
        c.path(pts[6:] + pts[:6], width=1.0)
        c.text((x, top + 0.75), f"{t} °C", color=colour)
        c.text((x, -0.5), f"{air(t):.0f} mg of air inside")
    c.text((3.6, 5.5), " ", gap=0)
    up_arrows(c, (-1.35, 1.35), 1.6, 4.2)
