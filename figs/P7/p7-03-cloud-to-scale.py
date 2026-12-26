"""P7, Chapter 3, fig:com-cloud-to-scale. Four clouds on one scale: 30.4, 9.63, 3.04 and 0.963 nm."""

import math

from _p7 import CATION, STRUT, page
from _p7_03 import haze, thick

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

SCALE = 0.15                                                              # cm for one nm


@figure("p7-03-cloud-to-scale", size=(FULL, 2.75), kind="drawing",
        alt="Four clouds on one scale, each with a ring at the Debye length. At the left a quarter of the cloud of 0.0001 mol/kg, with a radius of "
            "30.4 nm. Then the cloud of 0.001 with 9.6 nm, of 0.01 with 3.0 nm and of 0.1 mol/kg with 1.0 nm. The ion is a point in all of them.")
def scale(c):
    page(c, FULL, 2.75)
    lam = [SCALE * thick(i) for i in (1e-4, 1e-3, 1e-2, 0.1)]
    y = 3.3
    x0, y0 = 0.35, 1.45
    haze(c, x0, y0, lam[0], out=1.16, a0=0, a1=90, start=0.03, dark=0.85, steps=40)
    arc = [(x0 + lam[0] * math.cos(math.radians(t)), y0 + lam[0] * math.sin(math.radians(t))) for t in range(0, 91, 2)]
    c.path(arc, width=0.9, dash="dashed")
    c.circle((x0, y0), SCALE * 0.1, color=CATION, width=0.2, fill=CATION, layer=MARK)
    c.text((2.6, 0.95), STRUT + "0.0001 mol/kg")
    c.text((2.6, 0.45), STRUT + "30.4 nm, a quarter of it")
    for x, r, words, size in ((7.65, lam[1], "0.001 mol/kg", "9.63 nm"), (10.6, lam[2], "0.01 mol/kg", "3.04 nm"),
                              (12.6, lam[3], "0.1 mol/kg", "0.96 nm")):
        haze(c, x, y, r, out=1.5 if r > 1 else 2.2, dark=0.85)
        c.circle((x, y), r, width=0.9, dash="dashed" if r > 0.3 else "solid")
        c.circle((x, y), SCALE * 0.1, color=CATION, width=0.2, fill=CATION, layer=MARK)
        c.text((x, 0.95), STRUT + words)
        c.text((x, 0.45), STRUT + size)
    ph.dimension(c, (10.5, 5.9), (12.0, 5.9))
    c.text((11.25, 6.0), STRUT + "10 nm", pos="above", gap=1)
