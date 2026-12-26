"""I2, Chapter 5, fig:hue-check-kind. Four invented bands on a scale of strength, for a check question."""

import math

from _i2_05 import GREY, light, page, tint
from chb.figlib import FULL, figure

COLOURS = "real"
BANDS = (("A", 0.03, 420, 6), ("B", 12, 600, 45), ("C", 600, 660, 40), ("D", 6000, 380, 30))


@figure("i2-05-check-which-kind", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Four hills on one axis from 350 to 750 nm. The upright axis is the strength from 0.01 to 10,000 with a factor of ten from mark to mark. A: strength 0.03 at 420 nm, narrow. B: 12 at 600 "
            "nm, broad. C: 600 at 660 nm. D: 6000 at 380 nm.")
def check_which_kind(c):
    page(c, FULL, 2.4)
    x = lambda nm: 2.2 + 10.6 * (nm - 350) / 400
    y = lambda v: 1.45 + 0.7 * (math.log10(max(v, 0.01)) + 2)
    for k, word in enumerate(("0.01", "0.1", "1", "10", "100", "1000", "10,000")):
        c.segment((x(350), 1.45 + 0.7 * k), (x(750), 1.45 + 0.7 * k), color="light", width=0.7)
        c.text((x(350) - 0.15, 1.45 + 0.7 * k), r"\strut " + word, pos="left", gap=0)
    for name, high, nm, half in reversed(BANDS):
        pts = [(x(w), y(high * math.exp(-0.5 * ((w - nm) / half) ** 2))) for w in range(350, 751, 2)]
        keep = [p for p in pts if p[1] > 1.451]
        c.polygon([(keep[0][0], 1.45), *keep, (keep[-1][0], 1.45)], fill=tint(light(max(400, nm)), 0.75), color=None, width=0)
        c.path(keep, color=GREY, width=1.5)
        c.text((x(nm), y(high) + (0.3 if name == "A" else -0.38)), rf"\strut \textbf{{{name}}}", gap=0)
    c.segment((x(350), 1.45), (x(750), 1.45), width=1.0)
    for nm in range(400, 701, 100):
        c.segment((x(nm), 1.45), (x(nm), 1.33), width=0.9)
        c.text((x(nm), 1.0), r"\strut " + str(nm), gap=0)
    c.text((7.5, 0.4), r"\strut wavelength in nm; upright: strength in L/(mol cm)", gap=0, color="muted")
