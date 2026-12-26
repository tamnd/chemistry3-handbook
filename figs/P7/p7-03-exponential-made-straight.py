"""P7, Chapter 3, fig:com-exponential-made-straight. What the straight line costs: for one kind of ion, and for the charge."""

import math

from _p7 import STRUT, page
from _p7_03 import bend, names, thick

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NEAR, FAR = bend(0.5, thick(0.1)), bend(1.0, thick(0.1))
assert round(NEAR, 2) == 0.85 and round(FAR, 2) == 0.25 and round(math.sinh(NEAR) / NEAR, 2) == 1.13


@figure("p7-03-exponential-made-straight", size=(FULL, 2.75), kind="graph",
        alt="Two graphs against x from 0 to 1.2. Left: the curve e to the minus x falls from 1 to 0.30, the dashed line 1 minus x falls to -0.2. At "
            "x = 0.85, an ion at 0.5 nm, they have 0.43 and 0.15. Right: the difference of the curves reaches 3.0 at 1.2 and the dashed line 2x "
            "reaches 2.4. At 0.85 they have 1.91 and 1.70.")
def straight(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 1.2), (-0.2, 1), box=(1.3, 1.35, 6.0, 5.75))
    f.axes("", "", "", "", xticks=(0, 0.4, 0.8, 1.2), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.15)
    names(c, f, r"$x = e\varphi/k_\mathrm{B}T$", "ions of the same sign", down=0.85, up=0.25)
    f.curve(lambda x: math.exp(-x), 0, 1.2)
    f.curve(lambda x: 1 - x, 0, 1.2, color="ink", dash="dashed", width=1.1)
    for x in (NEAR, FAR):
        c.circle(f(x, math.exp(-x)), 0.075, color="accent", fill="accent")
        c.circle(f(x, 1 - x), 0.075, fill="white")
        c.segment(f(x, 1 - x), f(x, math.exp(-x)), width=0.6)
    c.text(f(NEAR, math.exp(-NEAR)), STRUT + "at 0.5 nm", pos="above", gap=4)
    c.text(f(FAR, math.exp(-FAR)), STRUT + "at 1.0 nm", pos="above right", gap=2)
    c.label(f(0.5, 0.36), r"1 - x", pos="center")
    c.label(f(0.62, 0.70), r"\mathrm{e}^{-x}", pos="center", color="accent")
    g = ph.Frame(c, (0, 1.2), (0, 3), box=(8.1, 1.35, 12.8, 5.75))
    g.axes("", "", "", "", xticks=(0, 0.4, 0.8, 1.2), yticks=(0, 1, 2, 3), over=0.15)
    names(c, g, r"$x = e\varphi/k_\mathrm{B}T$", "charge", down=0.85, up=0.25)
    g.curve(lambda x: 2 * math.sinh(x), 0, 1.19)
    g.curve(lambda x: 2 * x, 0, 1.2, color="ink", dash="dashed", width=1.1)
    for x in (NEAR, FAR):
        c.circle(g(x, 2 * x), 0.075, fill="white")
        c.circle(g(x, 2 * math.sinh(x)), 0.075, color="accent", fill="accent")
    c.label(g(0.8, 2.5), r"\mathrm{e}^{x} - \mathrm{e}^{-x}", pos="center", color="accent")
    c.label(g(0.95, 1.55), r"2x", pos="center")
