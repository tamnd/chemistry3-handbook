"""O1, Chapter 12, fig:rad-light. One portion of light splits a chlorine molecule. The strip shows which wavelengths are enough."""

import math

import numpy as np
from _o1_12 import BR, CL, STEPS, arrow, atom, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
NAH = 0.119626566                                   # N_A h c in J m/mol


def limit(kj):
    """The longest wavelength in nm whose portion of light holds kj per mole."""
    return NAH / (kj * 1e3) * 1e9


LINES = [("Cl_2", limit(242.6), CL), ("Br_2", limit(STEPS["bromine"]["bond_x_x_kj"]), BR)]
assert [round(v) for _, v, _ in LINES] == [493, 620]


def colour(nm):
    """About the colour of light, for a strip in print."""
    stops = [(380, (0.35, 0.1, 0.5)), (430, (0.3, 0.2, 0.85)), (470, (0.15, 0.45, 0.95)), (500, (0.1, 0.7, 0.65)), (530, (0.2, 0.75, 0.25)),
             (575, (0.93, 0.85, 0.15)), (605, (0.95, 0.55, 0.12)), (640, (0.85, 0.2, 0.15)), (700, (0.55, 0.08, 0.08))]
    xs = [s for s, _ in stops]
    rgb = [np.interp(nm, xs, [v[i] for _, v in stops]) for i in range(3)]
    return "#%02X%02X%02X" % tuple(int(round(255 * v, 6)) for v in rgb)


@figure("o1-12-light-splits-chlorine", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, a wave of light comes from the left to a chlorine molecule of two balls, and two chlorine atoms with one dot each fly apart. "
            "Below, a strip of the colours from 380 to 700 nanometres. Light left of 493 nanometres, violet and blue, can split chlorine. Light "
            "left of 620 nanometres can split bromine.")
def light_splits_chlorine(c):
    page(c, FULL, H)
    y = 5.55
    xs = np.linspace(0.8, 3.5, 200)
    c.path([(x, y + 0.32 * math.sin(2 * math.pi * (x - 0.8) / 0.54)) for x in xs] + [(3.75, y)], color="#1D4ED8", width=1.4, arrow="->")
    words(c, 2.2, y - 0.85, "one portion of light")
    atom(c, 4.75, y, 0.5, "Cl", tint(CL, 0.25))
    atom(c, 5.65, y, 0.5, "Cl", tint(CL, 0.25))
    arrow(c, (6.75, y), (7.9, y))
    atom(c, 9.3, y, 0.5, "Cl", tint(CL, 0.25), dot=0)
    atom(c, 11.6, y, 0.5, "Cl", tint(CL, 0.25), dot=180)
    for s, x in ((-1, 8.65), (1, 12.25)):
        arrow(c, (x, y), (x + 0.45 * s, y), "muted")
    words(c, 10.45, y - 0.85, "two chlorine atoms")
    # the strip
    x0, k = 0.9, 11.6 / 340
    at = lambda nm: x0 + k * (nm - 370)
    for nm in range(380, 700, 4):
        c.polygon([(at(nm), 1.35), (at(nm + 4), 1.35), (at(nm + 4), 1.85), (at(nm), 1.85)], fill=colour(nm + 2), color=None)
    for nm in range(400, 701, 50):
        c.segment((at(nm), 1.35), (at(nm), 1.22), color="ink", width=0.8)
        words(c, at(nm), 0.92, str(nm))
    words(c, at(540), 0.35, "wavelength in nm")
    for i, (name, nm, col) in enumerate(LINES):
        yy = 2.25 + 0.75 * i
        c.segment((at(nm), 1.3), (at(nm), yy + 0.2), color=col, width=1.3)
        c.path([(at(nm), yy), (at(376), yy)], color=col, width=1.3, arrow="->")
        c.label((at(nm) + 0.15, yy), r"\mathrm{%s}\;%d\;\mathrm{nm}" % (name, round(nm)), pos="right", color=col)
