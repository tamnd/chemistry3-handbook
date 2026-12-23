"""A1, Chapter 10, fig:bee-two-spectra. Two pairs of spectra, and the same curves divided by their highest value. The dyes are invented."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, hump, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NM = np.linspace(400, 700, 301)
ONE = 0.80 * hump(NM, 540, 32) + 0.34 * hump(NM, 605, 26)
OTHER = 0.36 * hump(NM, 556, 40) + 0.05 * hump(NM, 470, 30)
PAIRS = ((ONE, OTHER), (ONE, 0.4 * ONE))
assert np.ptp(PAIRS[1][1] / PAIRS[1][0]) < 1e-12 and np.ptp(OTHER / ONE) > 0.5


@figure("a1-10-one-dye-two-spectra", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two columns, each with a high and a low spectrum. Below, each curve is divided by its highest value. In the left column the two curves still differ in place and width. In "
            "the right column they become one curve.")
def two(c):
    page(c, FULL, 3.4)
    for k, pair in enumerate(PAIRS):
        x0 = 1.0 + 6.65 * k
        for j, (y0, y1) in enumerate(((4.75, 7.9), (1.3, 4.0))):
            f = ph.Frame(c, (400, 700), (0, 1.05), box=(x0, y0, x0 + 5.5, y1))
            f.axes("", "", "", "", xticks=(400, 500, 600, 700), xticklabels=("400", "500", "600", "700") if j else ("",) * 4, yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1"), grid=True)
            for curve, colour, dash in ((pair[0], ANALYTE, "solid"), (pair[1], TITRANT, "dashed" if j else "solid")):
                f.curve((NM, curve / curve.max() if j else curve), color=colour, width=2.0, dash=dash)
    for x in (1.15, 7.8):
        c.text((x, 8.25), STRUT + "absorbance", pos="right", color="mutedtext")
        c.text((x, 4.33), STRUT + "divided by the highest value", pos="right", color="mutedtext")
    c.text((W - 0.3, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
