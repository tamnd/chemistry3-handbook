"""I2, Chapter 5, fig:hue-check-vanadium. The first band of vanadium(II) with six water, for a check question."""

import numpy as np
from _i2_05 import AIMS, Strip, band, page, tint
from _i2_numbers import GAP
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-check-gap-of-vanadium", size=(FULL, 1.8), aspect="auto", kind="spectrum",
        alt="A broad hill on an axis from 400 to 1000 nm. Its top lies a little before 800 nm, at 794 nm, behind the red end of the rainbow that is drawn from 400 to 700 nm.")
def check_gap_of_vanadium(c):
    page(c, FULL, 1.8)
    w = np.arange(400, 1001, 4.0)
    s = Strip(c, 0.8, 12.6, 400, 1000)
    s.curve(1.5, 4.0, band(GAP["[V(H2O)6]2+"][0], 3500, w=w), 1.05, color=AIMS, fill=tint(AIMS, 0.85), w=w)
    c.segment((0.8, 1.5), (12.7, 1.5), width=1.0)
    seen = Strip(c, s.x(400), s.x(700))
    seen.rainbow(1.0, 1.4)
    s.ticks(0.95, (400, 500, 600, 700, 800, 900, 1000))
    c.segment((s.x(1e7 / 12600), 1.5), (s.x(1e7 / 12600), 3.9), color="muted", width=1.0, dash="dashed")
    c.text((s.x(1e7 / 12600), 4.25), r"\strut 794 nm", gap=0)
    c.text((s.x(550), 3.3), r"\strut $\mathrm{[V(H_2O)_6]^{2+}}$, first band", gap=0)
