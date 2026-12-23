"""O1, Chapter 12, fig:rad-error-new. A wrong picture with a new photon for each molecule, and the chain with one photon."""

import numpy as np
from _o1_12 import CL, IN, WRONG, page, tint, way, words
from _o1 import cross, hook

from chb.figlib import FULL, figure

H = 2.6
LILAC = "#7C3AED"


def photon(c, x, y, length=0.8):
    t = np.linspace(0, 1, 60)
    c.path([(x, y + length * (1 - 0.8 * u)) if u > 0.98 else (x + 0.09 * np.sin(22 * u), y + length * (1 - 0.8 * u)) for u in t], color=LILAC, width=1.2, arrow="->")


def box(c, x, y, text, colour, dot=True):
    w = 0.62 if dot else 0.5
    c.rounded_rect(x - w, y - 0.31, x + w, y + 0.31, 0.1, fill=tint(colour, 0.8), color=colour, width=0.9)
    c.label((x, y), r"\mathrm{%s}" % text + (r"\,{\bullet}" if dot else ""), pos="center")


@figure("o1-12-error-new-radical-each-time", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, a wrong picture: three times a photon makes a chlorine atom, the atom turns into a methyl radical, and behind each methyl radical "
            "stands a question mark. Below, one photon makes one chlorine atom. A line goes on from the chlorine atom to a methyl radical, to a "
            "chlorine atom, to a methyl radical and to a chlorine atom, and on to thousands of turns.")
def error_new(c):
    page(c, FULL, H)
    y = 4.75
    cross(c, 0.45, y)
    for k in range(3):
        x = 1.75 + 3.95 * k
        photon(c, x, y + 0.42)
        box(c, x, y, "Cl", CL)
        way(c, x + 0.72, y, 0.5)
        box(c, x + 1.94, y, "CH_3", IN)
        words(c, x + 2.8, y, "$?$", WRONG)
    words(c, 12.95, 6.25, "three photons, three molecules, and three radicals that nobody asks about", WRONG, pos="left")
    y = 1.6
    hook(c, 0.45, y)
    photon(c, 1.75, y + 0.42)
    c.path([(1.75, y), (12.6, y)], color="accent", width=3.0, arrow="->")
    for k, name in enumerate(("Cl", "CH_3", "Cl", "CH_3", "Cl")):
        box(c, 1.75 + 2.2 * k, y, name, CL if name == "Cl" else IN)
    for k, (into, out) in enumerate((("CH_4", "HCl"), ("Cl_2", "CH_3Cl")) * 2):
        x = 2.85 + 2.2 * k
        c.path([(x - 0.3, y + 0.72), (x - 0.03, y + 0.1)], color="muted", width=0.8, arrow="->")
        c.path([(x + 0.03, y - 0.1), (x + 0.3, y - 0.62)], color="muted", width=0.8, arrow="->")
        c.label((x - 0.3, y + 0.95), r"\mathrm{%s}" % into, pos="center")
        c.label((x + 0.3, y - 0.88), r"\mathrm{%s}" % out, pos="center")
    words(c, 12.95, 3.2, "one photon, and the single electron never gets lost", "accent", pos="left")
