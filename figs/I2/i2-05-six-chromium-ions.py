"""I2, Chapter 5, fig:hue-six-chromium. The first band of six complexes of chromium(III) on one axis of wavenumbers."""

import math

from _i2_05 import digits, formula, light, page, tint
from _i2_complex import HUE
from _i2_numbers import GAP, nanometres
from chb.figlib import FULL, figure

COLOURS = "real"
SIX = (("[CrCl6]3-", "[CrCl_6]^{3-}", "Cl"), ("[CrF6]3-", "[CrF_6]^{3-}", "F"), ("[Cr(H2O)6]3+", "[Cr(H_2O)_6]^{3+}", "H2O"),
       ("[Cr(NH3)6]3+", "[Cr(NH_3)_6]^{3+}", "NH3"), ("[Cr(en)3]3+", "[Cr(en)_3]^{3+}", "N"), ("[Cr(CN)6]3-", "[Cr(CN)_6]^{3-}", "CN"))


@figure("i2-05-six-chromium-ions", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Six rows above one axis from 10,000 to 30,000 per centimetre, with the rainbow under it from red to violet. Each row has one hill, the first band of a complex of "
            "chromium(III): chloride at 13,000, fluoride at 16,050, water at 17,400, ammonia at 21,500, en at 21,600 and cyanide at 26,600.")
def six_chromium_ions(c):
    page(c, FULL, 3.4)
    x = lambda v: 2.9 + 9.3 * (v - 10000) / 20000
    base = 1.75
    for k, (name, tex, ligand) in enumerate(SIX):
        y, gap = base + 1.1 * (5 - k), GAP[name][0]
        pts = [(x(10000 + 200 * j), y + 0.85 * math.exp(-4 * math.log(2) * ((10000 + 200 * j - gap) / 3000) ** 2)) for j in range(101)]
        c.polygon([(pts[0][0], y), *pts, (pts[-1][0], y)], fill=tint(HUE[ligand], 0.8), color=None, width=0)
        c.path(pts, color=HUE[ligand], width=1.6)
        c.segment((x(10000), y), (x(30000), y), color="light", width=0.8)
        c.text((2.7, y + 0.3), r"\strut " + formula(tex), pos="left", gap=0)
        c.text((x(gap) + (1.05 if gap < 25000 else -1.05), y + 0.62), r"\strut " + digits(gap), pos="right" if gap < 25000 else "left", gap=0, color=HUE[ligand])
    n = 80
    a, b = 1e7 / 700, 25000
    for k in range(n):
        u, v = a + k * (b - a) / n, a + (k + 1) * (b - a) / n
        c.polygon([(x(u), 1.15), (x(v) + 0.01, 1.15), (x(v) + 0.01, 1.6), (x(u), 1.6)], fill=light(2e7 / (u + v)), color=None, width=0)
    for v in range(10000, 30001, 5000):
        c.segment((x(v), 1.1), (x(v), 1.0), width=0.9)
        c.text((x(v), 0.72), r"\strut " + digits(v), gap=0)
    c.segment((x(10000), 1.1), (x(30000), 1.1), width=1.0)
    c.text((x(20000), 0.28), r"\strut first band in cm$^{-1}$", gap=0, color="muted")
    assert round(nanometres(13000)) == 769 and round(nanometres(26600)) == 376
