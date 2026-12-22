"""P1, Chapter 12, fig:mag-share-of-s. The share of s that a measured angle asks for."""

import math

import numpy as np
from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def share(angle):
    k = -math.cos(math.radians(angle))
    return 100 * k / (1 + k)


# the angles of Chapter 11
ANGLES = ((r"\mathrm{H_2Te}", 90.3), (r"\mathrm{H_2S}", 92.1), (r"\mathrm{H_2O}", 104.5), (r"\mathrm{NH_3}", 106.7),
          (r"\mathrm{CH_4}", 109.47))
assert [round(share(a)) for _, a in ANGLES] == [1, 4, 20, 22, 25] and round(share(120)) == 33 and round(share(180)) == 50


@figure("p1-12-share-of-s", size=(FULL, 2.6), kind="graph",
        alt="A curve of the share of s in two equal mixes against the angle between them: 0 percent at 90 degrees, 25 at 109.5, "
            "33 at 120 and 50 at 180. Points on the curve: H2Te at 90.3 degrees with 1 percent, H2S at 92.1 with 4, H2O at "
            "104.5 with 20, NH3 at 106.7 with 22 and CH4 at 109.5 with 25 percent.")
def share_of_s(c):
    f = ph.Frame(c, (85, 125), (0, 38), box=(0, 0, 10.4, 4.6))
    f.axes(r"\text{angle}", r"\text{share of s}", "°", r"\%", xticks=(90, 100, 110, 120), yticks=(0, 10, 20, 30), grid=False)
    xs = np.linspace(90, 124, 200)
    f.curve((xs, [share(x) for x in xs]), color=DOWN)
    for name, a in ANGLES:
        c.point(f(a, share(a)), r=2.4, color=UP)
        c.label(f(a, share(a)) if a > 91 else f(89.7, 2.0), name, pos=-40 if a == 106.7 else 135 if a > 91 else "left", gap=4)
    c.point(f(120, share(120)), r=2.4, color=DOWN, hollow=True)
    c.label(f(120, share(120)), r"\mathrm{sp^2}", pos=-40, gap=4)
    c.label(f(109.47, 25), r"\mathrm{sp^3}", pos=-40, gap=4)
