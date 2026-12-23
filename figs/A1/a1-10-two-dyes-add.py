"""A1, Chapter 10, fig:bee-two-dyes. A yellow and a blue dye, and the sum of their absorbances at each wavelength."""

import numpy as np
from _a1_10 import BLUE_INK, BRILLIANT, STRUT, TARTRAZINE, W, YELLOW_INK, hump, page, rainbow, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
NMS = np.arange(380, 721, 2.0)
TOP_YELLOW, TOP_BLUE = 8 * TARTRAZINE, 5 * BRILLIANT
assert f"{TOP_YELLOW:.3f}" == "0.424" and f"{TOP_BLUE:.3f}" == "0.815"
yellow = lambda nm: TOP_YELLOW * hump(nm, 426, 42)
blue = lambda nm: TOP_BLUE * (hump(nm, 630, 24) * 0.75 + 0.25 * hump(nm, 618, 42) * hump(630, 618, 42) ** -1 + 0.13 * hump(nm, 410, 18))
assert yellow(630) < 1e-4 and abs(blue(630) - TOP_BLUE) < 1e-3


@figure("a1-10-two-dyes-add", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Absorbance against wavelength. The yellow dye has one band with its top of 0.42 at 426 nm. The blue dye has a tall band with its top of 0.82 at 630 nm and a "
            "small one near 410 nm. The black curve is their sum, and it is higher than the yellow one near 410 nm.")
def add(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (380, 720), (0, 1.0), box=(1.35, 1.55, W - 0.3, 6.45))
    rainbow(c, f, 1.33, 1.53, 380, 720)
    f.axes("", "", "", "", xticks=(400, 450, 500, 550, 600, 650, 700), xticklabels=("",) * 7, yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0"), grid=True)
    for nm in (400, 450, 500, 550, 600, 650, 700):
        c.text((f(nm, 0)[0], 1.03), STRUT + str(nm))
    f.curve((NMS, yellow(NMS) + blue(NMS)), color="ink", width=2.6)
    f.curve((NMS, yellow(NMS)), color=YELLOW_INK, width=1.6, dash="dashed")
    f.curve((NMS, blue(NMS)), color=BLUE_INK, width=1.6, dash="dashed")
    c.text(f(470, 0.27), STRUT + "yellow dye", pos="right", color=YELLOW_INK)
    c.text(f(583, 0.42), STRUT + "blue dye", pos="left", color=BLUE_INK)
    c.text(f(455, 0.47), STRUT + "both in one glass", pos="right")
    c.text((W - 0.3, 0.42), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    yaxis(c, "absorbance", 6.95)
