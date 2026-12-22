"""P1, Chapter 7, fig:per-pes-lithium. The spectrum of lithium atoms: two electrons deep, one near the surface."""

import math

from _p1_07 import LEVELS, WARM, spectrum

from chb.figlib import WIDE, figure


@figure("p1-07-pes-lithium", size=(WIDE, 1.9), kind="spectrum",
        alt="The spectrum of lithium. A peak for two electrons stands at 64.4 eV and a peak for one electron at 5.4 eV. A "
            "bracket says: twelve times deeper.")
def pes_lithium(c):
    a, b = (LEVELS["Li"][k][0] for k in ("1s", "2s"))
    assert round(a / b) == 12
    f = spectrum(c, "Li", (0, 0, 8.4, 2.6), lo=3, hi=200, top=2.9, ticks=(200, 100, 50, 20, 10, 5), s=0.017)
    p, q = f(math.log10(a) - 0.07, 0.35), f(math.log10(b) + 0.07, 0.35)
    c.arrow(tuple(q), tuple(p), width=1.0, color=WARM)
    c.text(tuple((p + q) / 2), "12 times deeper", pos="above", color=WARM)
    c.view(-0.4, 8.8, -1.35, 2.75)
