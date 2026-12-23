"""A1, Chapter 10, fig:bee-top-or-flank. A mistake of 2 nm at the top of a band and on its flank."""

import numpy as np
from _a1_10 import ANALYTE, BLUE_INK, STRUT, W, WRONG, eps, page, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NMS = np.arange(640, 711, 1.0)
SHARE = eps(NMS) / eps(664)
at_top, at_flank = (100 * (eps(nm + 1) / eps(nm - 1) - 1) for nm in (664, 685))
assert abs(at_top) < 1 and round(at_flank) == -15, at_flank


@figure("a1-10-top-or-flank", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The band of methylene blue from 640 to 710 nm. At the top, near 664 nm, two lines 2 nm apart meet the curve at the same height. On the flank, near 685 nm, two lines 2 nm "
            "apart meet it at heights that differ by 15 percent of the first.")
def top_or_flank(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (640, 710), (0, 1.15), box=(1.35, 1.35, W - 0.3, 6.4))
    f.axes("", "", "", "", xticks=(640, 650, 660, 670, 680, 690, 700, 710), xticklabels=("640", "650", "660", "670", "680", "690", "700", "710"),
           yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1"), grid=True)
    f.curve((NMS, SHARE), color=BLUE_INK, width=2.4)
    for nm, colour in ((664, ANALYTE), (685, WRONG)):
        for w in (nm - 1, nm + 1):
            s = eps(w) / eps(664)
            c.segment(f(w, 0), f(w, s), color=colour, width=1.3, dash="solid" if w < nm else "dashed")
            c.segment(f(w, s), f(695.5 if nm == 685 else 671, s), color=colour, width=0.8, dash="solid" if w < nm else "dashed")
    c.text(f(671.5, 1.0), STRUT + r"less than 1\,\% apart", pos="right", color=ANALYTE)
    c.text(f(696, eps(685) / eps(664)), STRUT + r"15\,\% apart", pos="right", color=WRONG)
    c.text((W - 0.3, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    yaxis(c, "absorbance, as a share of the top", 6.9)
