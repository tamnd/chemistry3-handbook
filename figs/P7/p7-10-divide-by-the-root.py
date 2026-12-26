"""P7, Chapter 10, fig:duk-divide-by-the-root. The peaks against the root of the speed, and six curves that fall on one."""

import math

from _p7 import page
from _p7_10 import SPEEDS, draw, duck, names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVES = [(v, *duck(v)) for v in SPEEDS]
TOPS = [(math.sqrt(v), max(p[1] for p in curve)) for v, curve, _ in CURVES]
K = TOPS[0][1] / TOPS[0][0]
assert all(abs(y - K * x) < 2e-3 for x, y in TOPS) and round(K, 2) == 0.71


@figure("p7-10-divide-by-the-root", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left: six dots, the peak against the root of the scan speed, on a straight line from zero to 0.9 milliamperes for each square centimetre at a root of 1.26. Right: the current density divided by the root of "
            "the speed against the potential; the six curves lie on each other as one duck with a peak at 0.71.")
def root(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 1.4), (0, 1), box=(1.35, 1.25, 6.15, 6.3))
    f.axes("", "", "", "", xticks=(0, 0.5, 1), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.12)
    names(c, f, r"root of the speed, $\sqrt{\mathrm{V/s}}$", r"peak, mA/cm$^2$", down=0.85, up=0.2)
    f.curve(([0, 1.35], [0, 1.35 * K]), color="accent", width=2.0)
    for x, y in TOPS:
        spot(c, f, x, y)
    g = ph.Frame(c, (-200, 200), (-0.6, 0.8), box=(7.8, 1.25, 12.6, 6.3))
    g.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-0.4, 0, 0.4, 0.8), over=0.12)
    names(c, g, "potential past the middle, mV", "current / root of the speed", down=0.85, up=0.2)
    zero(c, g)
    for v, curve, n in CURVES:
        draw(c, g, [(x, y / math.sqrt(v)) for x, y in curve], n, heads=(0.42, 0.42) if v == 1.6 else (0, 0))
