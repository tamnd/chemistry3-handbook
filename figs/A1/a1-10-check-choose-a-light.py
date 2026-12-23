"""A1, Chapter 10, fig:bee-check-light. The spectra of two invented dyes P and Q."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, hump, page, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NM = np.linspace(420, 680, 521)
P = 0.10 * hump(NM, 520, 24) + 0.035 * hump(NM, 600, 22)
Q = 0.085 * hump(NM, 510, 21)
assert abs(NM[P.argmax()] - 520) < 1 and NM[Q.argmax()] == 510 and Q[NM > 580].max() < 0.0005 and abs(P[NM == 600][0] - 0.035) < 0.001


@figure("a1-10-check-choose-a-light", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Absorbance for 1 mg/L against wavelength from 420 to 680 nm. P has its top of 0.10 at 520 nm and a second, lower top of 0.035 at 600 nm. Q has its top of 0.085 at 510 nm and is zero "
            "beyond 580 nm.")
def choose(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (420, 680), (0, 0.12), box=(1.35, 1.3, W - 0.3, 6.0))
    f.axes("", "", "", "", xticks=range(420, 681, 20), xticklabels=[str(v) if v % 40 == 20 else "" for v in range(420, 681, 20)],
           yticks=(0, 0.04, 0.08, 0.12), yticklabels=("0", "0.04", "0.08", "0.12"), grid=True)
    f.curve((NM, P), color=ANALYTE, width=2.2)
    f.curve((NM, Q), color=TITRANT, width=2.2)
    c.text(f(543, 0.085), STRUT + "P", pos="right", color=ANALYTE)
    c.text(f(487, 0.062), STRUT + "Q", pos="left", color=TITRANT)
    c.text((W - 0.3, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    yaxis(c, "absorbance for 1 mg/L", 6.45)
