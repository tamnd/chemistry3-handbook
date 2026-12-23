"""A1, Chapter 11, fig:cal-why-slope. Dye in water, dye in soup where a partner holds a fifth of it, and twice as much dye."""

import numpy as np
from _a1_04 import places
from _a1_11 import STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
PARTNERS = 24


def dye(c, x, y, free=True):
    c.circle((x, y), 0.12, n=20, fill="#F2C40F" if free else "#E8E4D0", color="#8A6A00", width=0.7)


def partner(c, x, y, full):
    """A partner is a grey crescent; a held dye lies in its notch."""
    a = np.radians(np.linspace(35, 325, 18))
    r = 0.18
    c.path([(x + r * np.cos(t), y + r * np.sin(t)) for t in a], color="#6B7280", width=2.4)
    if full:
        dye(c, x + 0.02, y, False)


def box(c, x0, y0, w, h, free, held, partners, seed, ground):
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=ground, color="light", width=0.8)
    at = places(free + partners, (x0 + 0.28, y0 + 0.28, x0 + w - 0.28, y0 + h - 0.28), 0.42, seed)
    for k, (x, y) in enumerate(at):
        if k < free:
            dye(c, x, y)
        else:
            partner(c, x, y, k < free + held)


@figure("a1-11-why-the-slope-changes", size=(FULL, 3.1), aspect="auto", kind="particles",
        alt="Three boxes. In water twenty yellow dye molecules, all free. In the soup twenty dye molecules and many grey partners in the form of a crescent: sixteen dyes are free and four pale ones lie in a partner. "
            "Below, the soup with forty dye molecules: thirty-two are free and eight are held. Four of five are free in both.")
def slope(c):
    page(c, FULL, 3.1)
    w, h = 6.5, 2.75
    box(c, 0.1, 4.2, w, h, 20, 0, 0, 3, "#EFF6FB")
    box(c, 6.86, 4.2, w, h, 16, 4, PARTNERS, 5, "#FBF1EC")
    box(c, 6.86, 0.65, w, h, 32, 8, PARTNERS, 8, "#FBF1EC")
    c.text((3.35, 7.3), STRUT + "in water")
    c.text((10.1, 7.3), STRUT + "in the soup")
    c.text((3.35, 3.85), STRUT + "20 of 20 are free", color="mutedtext")
    c.text((10.1, 3.85), STRUT + "16 of 20 are free", color="mutedtext")
    c.text((10.1, 0.28), STRUT + "32 of 40 are free", color="mutedtext")
    c.text((6.5, 1.35), STRUT + "twice as much dye", pos="left")
    c.arrow((6.3, 1.0), (6.8, 1.0), color="muted", width=1.2)
    dye(c, 0.45, 2.85)
    c.text((0.8, 2.85), STRUT + "free dye: it takes light", pos="right")
    partner(c, 0.45, 2.2, True)
    c.text((0.8, 2.2), STRUT + "held dye: no signal", pos="right")
