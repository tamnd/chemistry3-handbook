"""P7, Chapter 10, fig:duk-cobalt-root. The first peak of the cobalt couple against the root of the scan speed."""

import math

from _p7 import STRUT, page
from _p7_10 import COBALT, cobalt_peaks, measured, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = [(math.sqrt(float(v)), -cobalt_peaks()[v][1]) for v in COBALT]
K = sum(x * y for x, y in DOTS) / sum(x * x for x, _ in DOTS)
assert all(abs(y / (K * x) - 1) < 0.015 for x, y in DOTS), [y / K / x for x, y in DOTS]
FILM = DOTS[0][1] / DOTS[0][0] ** 2


@figure("p7-10-cobalt-root", size=(FULL, 3.1), kind="graph",
        alt="The height of the first peak in microamperes against the root of the scan speed. Six dots from 18 at 0.45 to 57 at 1.41 lie on a straight line through zero. A dashed curve through the first dot bends up and leaves the "
            "picture at a root of about 0.95.")
def root(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 1.5), (0, 80), box=(1.5, 1.25, 12.6, 6.7))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4), yticks=(0, 20, 40, 60, 80), over=0.12)
    names(c, f, r"root of the scan speed, $\sqrt{\mathrm{V/s}}$", "first peak, µA", down=0.85, up=0.2)
    f.curve(([0, 1.48], [0, 1.48 * K]), color="accent", width=2.0)
    xs = [0.01 * k for k in range(150) if FILM * (0.01 * k) ** 2 <= 79]
    f.curve((xs, [FILM * x * x for x in xs]), color="ink", width=1.6, dash="dashed")
    measured(c, [f(*p) for p in DOTS], r=0.1)
    c.text(f(0.84, 64), STRUT + "a film would do this", pos="left", gap=4)
    c.text(f(1.0, 38.5), STRUT + "a walk does this", pos=315, gap=4, color="accent")
