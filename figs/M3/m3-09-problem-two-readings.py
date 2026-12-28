"""M3, Chapter 9, fig:lum-problem-readings. Five invented readings of the light in a fibre."""

import math

from _m3_09 import page, plot, ring, says

from chb.figlib import FULL, figure

H = 2.7
READ = {10: 0.64, 20: 0.40, 30: 0.26, 40: 0.158, 50: 0.101}
assert abs(10 * math.log10(READ[10] / READ[50]) / 40 - 0.2) < 0.002


@figure("m3-09-problem-two-readings", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five open rings in a graph of the power, on a scale of powers of ten from 0.01 to 1 milliwatt, against the distance from 0 to 60 kilometres. They lie nearly on one straight line that falls from 0.64 at 10 kilometres "
            "to 0.10 at 50.")
def readings(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.25, 12.3, 5.75), (0, 60), (-1.5, 0.1), range(0, 61, 10), (-1.0, math.log10(0.2), math.log10(0.5), 0), "distance in km", "power in mW", grid=True, ytick=lambda v: f"{10**v:.1f}")
    for u, v in READ.items():
        ring(c, *at(u, math.log10(v)), r=0.11)
    says(c, 13.3, 0.25, "invented", pos="left")
