"""P1, Chapter 8, fig:pul-problem-unknown-ladder. The first six ionization energies of an element without a name, on a log
axis. NIST Atomic Spectra Database, version 5.12, read on 2026-12-22."""

import math

from _p1_08 import LEFT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

PRICES = (10.4867, 19.7695, 30.2026, 51.4439, 65.0251, 220.43)       # eV
JUMPS = [b / a for a, b in zip(PRICES, PRICES[1:], strict=False)]
assert max(JUMPS) == JUMPS[4] and round(JUMPS[4], 1) == 3.4


@figure("p1-08-problem-unknown-ladder", size=(WIDE, 2.7), kind="graph",
        alt="The energies to take six electrons from an atom, one after the other, on a log axis: 10.5, 19.8, 30.2, 51.4, 65.0 "
            "and 220 electronvolts. The largest jump comes between the fifth and the sixth.")
def unknown(c):
    f = ph.Frame(c, (0, 6.8), (0.7, 2.6), box=(0, 0, 7.8, 4.4))
    f.axes(r"\text{electron taken}", r"\text{price}", "", "eV", xticks=range(1, 7), yticks=(1, 1.30103, 1.69897, 2, 2.30103), grid=False,
           yticklabels=["10", "20", "50", "100", "200"])
    pts = [(i, math.log10(e)) for i, e in enumerate(PRICES, 1)]
    f.curve(([x for x, _ in pts], [y for _, y in pts]), color="muted", width=0.8)
    for (x, y), e in zip(pts, PRICES, strict=True):
        c.point(f(x, y), color=LEFT, r=2.6)
        c.label(f(x, y), f"{e:.1f}" if e < 100 else f"{e:.0f}", pos="above left", gap=3, size="footnotesize", tick=True)
