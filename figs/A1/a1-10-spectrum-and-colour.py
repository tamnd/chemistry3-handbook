"""A1, Chapter 10, fig:bee-spectrum. The measured spectrum of methylene blue, with the colours of the light under it."""

import numpy as np
from _a1_10 import ANALYTE, BLUE_INK, STRUT, W, eps, page, rainbow, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
C = 1.0e-5
NMS = np.arange(380, 761, 2.0)
TOP = float(NMS[np.argmax(eps(NMS))])
assert TOP == 664 and round(100 * (1 - 10 ** (-C * eps(664)))) in (79, 80, 81, 82) and round(100 * 10 ** (-C * eps(450))) == 97


@figure("a1-10-spectrum-and-colour", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Absorbance of methylene blue against wavelength from 380 to 760 nm. It is near zero in the violet, blue and green, rises from 550 nm, has a shoulder near 615 nm and "
            "its top of 0.74 at 664 nm, and falls to zero at 720 nm. A band of colours lies under the axis.")
def spectrum(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (380, 760), (0, 0.8), box=(1.35, 1.55, W - 0.3, 6.6))
    rainbow(c, f, 1.27, 1.53, 380, 760)
    f.axes("", "", "", "", xticks=(400, 450, 500, 550, 600, 650, 700, 750), xticklabels=("",) * 8, yticks=(0, 0.2, 0.4, 0.6, 0.8),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8"), grid=True)
    for nm in (400, 450, 500, 550, 600, 650, 700, 750):
        c.text((f(nm, 0)[0], 0.95), STRUT + str(nm))
    f.curve((NMS, C * eps(NMS)), color=BLUE_INK, width=2.4)
    x, y = f(664, C * eps(664))
    c.circle((x, y), 0.1, fill=ANALYTE, color=None)
    c.text((x - 0.2, y + 0.12), STRUT + "664 nm: four fifths taken", pos="left", color=ANALYTE)
    a, b = f(450, C * eps(450))
    c.circle((a, b), 0.1, fill=ANALYTE, color=None)
    c.arrow((a, b + 1.0), (a, b + 0.18), color="muted", width=0.9)
    c.text((a, b + 1.3), STRUT + r"450 nm: 97\,\% come through", color=ANALYTE)
    c.text((W - 0.3, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    yaxis(c, "absorbance", 7.1)
