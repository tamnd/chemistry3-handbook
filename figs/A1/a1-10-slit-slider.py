"""A1, Chapter 10, fig:bee-slit-slider. The line for four widths of the band at 685 nm. The web edition moves the band."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, WRONG, page, through_band, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = ((2, ANALYTE, "1.990"), (10, "#0F766E", "1.805"), (20, TITRANT, "1.447"), (40, WRONG, "0.966"))
for wide, _, end in ROWS:
    assert f"{through_band(685, wide, 2.0)[0]:.3f}" == end, (wide, through_band(685, wide, 2.0))


@figure("a1-10-slit-slider", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Reading against true absorbance for four bands of light at 685 nm. At a true absorbance of 2 the band of 2 nm reads 1.990, 10 nm reads 1.805, 20 nm reads 1.447 and 40 nm "
            "reads 0.966. The wider the band, the sooner the line leaves the straight one.")
def slider(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 2), (0, 2), box=(1.0, 1.3, 9.6, 6.7))
    f.axes("", "", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0), xticklabels=("0", "0.5", "1", "1.5", "2"), yticks=(0, 0.5, 1.0, 1.5, 2.0), yticklabels=("0", "0.5", "1", "1.5", "2"), grid=True)
    f.curve(((0, 2), (0, 2)), color="muted", width=0.8)
    t = np.linspace(0, 2, 60)
    for wide, colour, end in ROWS:
        f.curve((t, through_band(685, wide, t)), color=colour, width=2.1)
        y = f(0, float(end))[1]
        c.circle((9.6, y), 0.09, fill=colour, color=None)
        c.text((9.95, y), STRUT + f"{wide} nm: {end}", pos="right", color=colour)
    c.text((9.6, 0.35), STRUT + "true absorbance", pos="left", color="mutedtext")
    yaxis(c, "reading", 7.15)
