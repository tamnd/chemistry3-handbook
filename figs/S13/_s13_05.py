"""Shared by the figures of S13, Chapter 5: a drawn flame and burner, a wavy packet of light, and the numbers of the chapter.

The wavelengths are single values from the NIST Handbook of Basic Atomic Spectroscopic Data (sansonetti2005), in air.
"""

import math

from chb.figlib import FILL, tint

HC = 1239.84                    # eV nm; the text says 1240
FLAME = {"Li": "#E11D48", "Na": "#F59E0B", "K": "#A78BDA", "Ca": "#EA580C", "Sr": "#DC2626", "Ba": "#7FB58A", "Cu": "#22A35A",
         "gas": "#3B82F6"}      # colours for a drawing, close to those of the photographs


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


__all__ = ["FLAME", "HC", "burner", "flame", "ripple"]
