"""Shared by the figures of S13, Chapter 5: a drawn flame and burner, a wavy packet of light, and the numbers of the chapter.

The wavelengths are single values from the NIST Handbook of Basic Atomic Spectroscopic Data (sansonetti2005), in air.
"""

import math

from _s13_lines import Scale

from chb.figlib import FILL, tint

HC = 1240.0                     # eV nm, the number of the text; with more digits it is 1239.84
FLAME = {"Li": "#E11D48", "Na": "#F59E0B", "K": "#A78BDA", "Ca": "#EA580C", "Sr": "#DC2626", "Ba": "#7FB58A", "Cu": "#22A35A",
         "gas": "#3B82F6"}      # colours for a drawing, close to those of the photographs
LINES = {"H": (656.28, 486.13, 434.05, 410.17),
         "He": (706.52, 667.82, 587.56, 501.57, 492.19, 471.31, 447.15, 402.62),
         "Li": (670.78, 610.35, 460.28),
         "Ne": (703.24, 692.95, 659.90, 650.65, 640.22, 638.30, 633.44, 626.65, 621.73, 616.36, 614.31, 607.43, 603.00, 588.19, 585.25, 540.06),
         "Na": (589.59, 589.00),
         "Hg": (579.07, 576.96, 546.07, 435.83, 404.66)}
NAMES = {"H": "hydrogen", "He": "helium", "Li": "lithium", "Ne": "neon", "Na": "sodium", "Hg": "mercury"}


def flame(c, x, y, h, colour, w=None, layer=FILL):
    """A drawn flame with its foot at (x, y): a pale one with a stronger one inside. w is half of its width."""
    w = w or 0.24 * h
    for wide, high, k in ((w, h, 0.45), (0.58 * w, 0.62 * h, 0.05)):
        side = [(wide * math.sin(math.pi * (i / 24) ** 0.62) ** 0.9 + 0.3 * wide * (1 - i / 24), y + high * i / 24) for i in range(25)]
        c.path([(x + d, v) for d, v in side] + [(x - d, v) for d, v in side[::-1]], closed=True, color=None, fill=tint(colour, k), layer=layer)


def burner(c, x, y, h=1.0, w=0.4):
    """A gas burner with its mouth at (x, y): a tube of the height h on a foot."""
    c.path([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], closed=True, color="ink", width=0.8, fill="light")
    c.path([(x - 1.5 * w, y - h - 0.18), (x + 1.5 * w, y - h - 0.18), (x + w, y - h), (x - w, y - h)], closed=True, color="ink", width=0.8, fill="light")
    c.segment((x + w / 2, y - 0.8 * h), (x + 1.7 * w, y - 0.8 * h), color="ink", width=2.2)


def ripple(c, a, b, colour, waves=5, high=0.12, width=1.3):
    """One packet of light from a to b, drawn as a short wave with a point. The drawing is a sign, not a path."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy)
    u, n = (dx / d, dy / d), (-dy / d, dx / d)
    m = 14 * waves
    pts = []
    for i in range(m + 1):
        s, q = (d - 0.22) * i / m, high * math.sin(math.pi * i / m) ** 0.5 * math.sin(2 * math.pi * waves * i / m)
        pts.append((a[0] + s * u[0] + q * n[0], a[1] + s * u[1] + q * n[1]))
    c.path(pts, color=colour, width=width)
    e = (b[0] - 0.22 * u[0], b[1] - 0.22 * u[1])
    c.arrow(e, b, color=colour, width=width)


def strip(c, x0, x1, y, h, el, lo=390, hi=720, width=1.6):
    """A dark strip with the lines of one or more elements. It gives the scale back, for an axis under it."""
    s = Scale(c, (x0, y, x1, y + h), lo, hi, dark=True)
    for e in el if isinstance(el, (list, tuple)) else (el,):
        for w in LINES[e] if isinstance(e, str) else (e,):
            s.line(w, width=width)
    return s


def packet(nm):
    """The energy in eV of one packet of light with this wavelength in nm."""
    return HC / nm


INK = {"yellow": "#B7791F", "red": "#DC2626", "blue": "#2563EB", "green": "#15803D", "violet": "#7C3AED"}   # light as ink on white paper


HYDROGEN = (-13.6, -3.40, -1.51, -0.85, -0.54, -0.38)     # the steps 1 to 6 of the hydrogen atom in eV
SEEN = {3: 656, 4: 486, 5: 434, 6: 410}                    # the drops to step 2 with their wavelengths in nm


def step(c, x0, x1, y, label="", side="right", color="ink", width=1.6):
    """A step of the ladder of one atom: a level line with its words beside it. A height is an energy, and no place."""
    c.segment((x0, y), (x1, y), color=color, width=width)
    if label:
        c.text((x1 + 0.12, y) if side == "right" else (x0 - 0.12, y), label, pos=side, gap=0, size="small")


__all__ = ["FLAME", "HC", "HYDROGEN", "INK", "LINES", "NAMES", "SEEN", "burner", "flame", "packet", "ripple", "step", "strip"]
