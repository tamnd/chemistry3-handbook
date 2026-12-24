"""I2, Chapter 5, fig:hue-wide. The energy of the two states against the distance from metal to ligand: the arrows have many lengths."""

import math

from _i2_05 import AIMS, BETWEEN, GREY, light, page
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-why-bands-are-wide", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Left: two bowls, energy against the distance from the metal to the ligands. The lower bowl has the electron below; the upper bowl has the electron above, and its lowest "
            "point lies at a longer distance. Three upright arrows go from the lower bowl to the upper one: a long one at a short distance, a middle one, and a short one at a "
            "long distance. Right: the hill of the band, with the same three places marked in colour.")
def why_bands_are_wide(c):
    page(c, FULL, 2.7)
    low = lambda r: 1.15 + 1.5 * (r - 3.0) ** 2
    high = lambda r: 4.0 + 1.5 * (r - 3.75) ** 2
    c.arrow((0.7, 0.8), (0.7, 6.4), width=1.0)
    c.arrow((0.7, 0.8), (6.9, 0.8), width=1.0)
    c.text((3.8, 0.35), r"\strut distance from metal to ligand", gap=0, color="muted")
    c.text((0.85, 6.3), r"\strut energy", pos="right", gap=0, color="muted")
    for f, a, b, hue in ((low, 1.35, 4.45, BETWEEN), (high, 2.5, 5.0, AIMS)):
        pts = [(a + (b - a) * k / 50, f(a + (b - a) * k / 50)) for k in range(51)]
        c.path(pts, color=hue, width=2.0)
    places = ((2.7, 440), (3.0, 493), (3.3, 560))
    for r, nm in places:
        c.arrow((r, low(r)), (r, high(r)), color=light(nm), width=2.2)
    c.text((5.1, 5.9), r"\strut electron above", pos="right", gap=0, color=AIMS)
    c.text((4.85, 2.9), r"\strut electron", pos="right", gap=0, color=BETWEEN)
    c.text((4.85, 2.45), r"\strut below", pos="right", gap=0, color=BETWEEN)
    x = lambda nm: 8.6 + 4.4 * (nm - 390) / 230
    hill = lambda nm: 1.4 + 3.3 * math.exp(-4 * math.log(2) * ((1e7 / nm - 20300) / 4500) ** 2)
    pts = [(x(390 + 230 * k / 60), hill(390 + 230 * k / 60)) for k in range(61)]
    c.polygon([(pts[0][0], 1.4), *pts, (pts[-1][0], 1.4)], fill="#E2E8F0", color=None, width=0)
    c.path(pts, color=GREY, width=1.8)
    c.segment((8.6, 1.4), (13.0, 1.4), width=1.0)
    for _, nm in places:
        c.segment((x(nm), 1.4), (x(nm), hill(nm)), color=light(nm), width=2.2)
        c.text((x(nm), 1.0), r"\strut " + str(nm), gap=0)
    c.text((10.8, 0.45), r"\strut wavelength in nm", gap=0, color="muted")
    c.text((10.8, 5.35), r"\strut the band", gap=0, color="muted")
