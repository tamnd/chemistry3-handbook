"""A1, Chapter 10, fig:bee-slit. Three bands of light on the spectrum of methylene blue, and the line that each of them gives."""

import numpy as np
from _a1_10 import ANALYTE, BLUE_INK, PRODUCT, STRUT, W, WRONG, eps, page, through_band, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BANDS = ((665, 20, PRODUCT, "solid"), (685, 20, WRONG, "solid"), (685, 2, ANALYTE, "dashed"))
TABLE = {(665, 20): "0.957 1.909", (685, 20): "0.848 1.447", (685, 2): "0.998 1.990"}
for (m, w), words in TABLE.items():
    assert " ".join(f"{v:.3f}" for v in through_band(m, w, (1.0, 2.0))) == words, (m, w, through_band(m, w, (1.0, 2.0)))


@figure("a1-10-slit-wide-slit-narrow", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Left, the band of methylene blue with three strips of light: 20 nm wide at the top near 665 nm, 20 nm wide on the flank at 685 nm and 2 nm wide in its middle. Right, the "
            "readings against the true absorbance up to 2. Two lines stay near the diagonal. The line for 20 nm on the flank bends down to 1.45.")
def slits(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (630, 710), (0, 1.12), box=(0.75, 1.3, 6.1, 7.0))
    for m, w, colour, _ in BANDS:
        a, b = f(m - w / 2, 0)[0], f(m + w / 2, 0)[0]
        c.polygon([(a, 1.3), (b, 1.3), (b, 7.0), (a, 7.0)], fill=colour, color=None, opacity=0.22 if w == 20 else 0.55, layer=0)
    f.axes("", "", "", "", xticks=(640, 660, 680, 700), xticklabels=("640", "660", "680", "700"), yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1"))
    nm = np.arange(630, 711, 1.0)
    f.curve((nm, eps(nm) / eps(664)), color=BLUE_INK, width=2.2)
    c.text((f(665, 0)[0], 7.3), STRUT + "20 nm", color=PRODUCT)
    c.text((f(685, 0)[0], 7.3), STRUT + "20 nm", color=WRONG)
    c.text((6.1, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    c.arrow((5.55, 5.6), (f(686, 0)[0] + 0.05, 5.6), color=ANALYTE, width=0.9)
    c.text((5.2, 6.05), STRUT + "2 nm", pos="right", color=ANALYTE)
    g = ph.Frame(c, (0, 2), (0, 2), box=(7.85, 1.3, W - 0.3, 7.0))
    g.axes("", "", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0), xticklabels=("0", "0.5", "1", "1.5", "2"), yticks=(0, 0.5, 1.0, 1.5, 2.0), yticklabels=("0", "0.5", "1", "1.5", "2"), grid=True)
    g.curve(((0, 2), (0, 2)), color="muted", width=0.8)
    t = np.linspace(0, 2, 60)
    for m, w, colour, dash in BANDS:
        g.curve((t, through_band(m, w, t)), color=colour, width=2.0, dash=dash)
    c.text((W - 0.35, g(0, 0.72)[1]), STRUT + "20 nm, flank", pos="left", color=WRONG)
    c.text((g(1.36, 0)[0], g(0, 1.8)[1]), STRUT + "20 nm, top", pos="left", color=PRODUCT)
    c.text((W - 0.3, 0.35), STRUT + "true absorbance", pos="left", color="mutedtext")
    yaxis(c, "reading", 7.3, x=7.4)
