"""O1, Chapter 11, fig:cjg-lab-differences. Two forecasts of the near share against the temperature, and the shares of two books."""

import math

import numpy as np
from _o1_11 import FAR, HILLS, NEAR, SHARES_A, SHARES_B, VALLEYS, R, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.0


def share(difference, celsius):
    r = math.exp(difference / (R * (celsius + 273.15)))
    return 100 * r / (1 + r)


assert [round(share(HILLS, t)) for t in (-80, -15, 40)] == [78, 72, 69] and [round(share(-VALLEYS, t)) for t in (0, 60)] == [12, 16]


@figure("o1-11-lab-two-differences", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of the near product in percent against the temperature from minus 80 to 80 degrees. The upper line, only the hills count, falls from 78 to "
            "67. The lower line, only the valleys count, rises from 6 to 18. Measured points lie on or near the upper line up to 0 degrees and near the lower "
            "one from 40 degrees on. At 40 degrees both books have the same share.")
def differences(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-80, 80), (0, 100), box=(1.5, 1.35, 12.9, 7.1))
    c.path([(1.5, 7.2), (1.5, 1.35), (13.0, 1.35)], color="ink", width=0.9)
    for v in range(0, 101, 25):
        c.segment(f(-80, v), f(-80, v) - np.array([0.1, 0]), color="ink", width=0.9)
        words(c, 1.28, f(-80, v)[1], str(v), pos="left")
    for v in range(-80, 81, 20):
        c.segment(f(v, 0), f(v, 0) - np.array([0, 0.1]), color="ink", width=0.9)
        words(c, f(v, 0)[0], 1.0, str(v).replace("-", "\u2212"))
    words(c, 7.2, 0.4, "temperature in °C", "mutedtext")
    words(c, 1.75, 6.9, "share of the near product in percent", "mutedtext", "right")
    ts = np.linspace(-80, 80, 80)
    for d, colour in ((HILLS, NEAR), (-VALLEYS, FAR)):
        c.path([tuple(f(t, share(d, t))) for t in ts], color=colour, width=1.6)
    words(c, f(-78, 0)[0], f(0, 85)[1], "only the hills count", NEAR, "right")
    words(c, f(-78, 0)[0], f(0, 15)[1], "only the valleys count", FAR, "right")
    for source, filled in ((SHARES_B, False), (SHARES_A, True)):
        for t, (near, _) in source.items():
            wide = 0.2 if not filled and SHARES_A.get(t, (None,))[0] == near else 0.13      # a ring round the dot of the other book
            c.circle(f(t, near), wide, fill="ink" if filled else "white", color="ink", width=1.0)
    c.circle((10.0, 4.4), 0.13, fill="ink", color="ink")
    words(c, 10.25, 4.4, "first book", pos="right")
    c.circle((10.0, 3.9), 0.13, fill="white", color="ink", width=1.0)
    words(c, 10.25, 3.9, "second book", pos="right")
