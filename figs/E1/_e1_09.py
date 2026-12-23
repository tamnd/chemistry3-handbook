"""Shared by the figures of Chapter 9 of E1: the colours of stone and rust, and small pictures of things of the house.

Limestone is pale grey with a darker line, rust is brown. An ion is a ball with its symbol: calcium and iron are purple,
an ion with a minus is grey, and a hydrogen ion is red. Sizes are in centimetres.
"""

import math

from _e1 import METAL, PLUS, WATER, ion, polar

from chb.figlib import BACK, FILL, MARK, tint
from chb.figlib import chem as ch

STONE, RUST, IRON, ANION = "#7A6F5B", "#A8501E", "#5B6470", "#5B6470"
GOOD, BAD, WATER_BAR = "#0F6868", "#BE123C", "#0284C7"
CA, FE2, FE3 = r"\mathrm{Ca^{2+}}", r"\mathrm{Fe^{2+}}", r"\mathrm{Fe^{3+}}"
CO3, HCO3, H = r"\mathrm{CO_3^{2-}}", r"\mathrm{HCO_3^-}", r"\mathrm{H^+}"


def quad(c, x0, y0, x1, y1, **kw):
    """An upright rectangle."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


def calcium(c, p, r=0.36):
    ion(c, p, CA, r, METAL)


def carbonate(c, p, r=0.36):
    ion(c, p, CO3, r, ANION)


def bicarbonate(c, p, r=0.44):
    ion(c, p, HCO3, r, ANION)


def proton(c, p, r=0.25):
    ion(c, p, H, r, PLUS)


def gas(c, p, r=0.2, turn=0.0):
    """A molecule of carbon dioxide, with the balls of the other volumes."""
    ch.molecule(c, p, "CO2", r=r, turn=turn, show="none")


def crystal(c, x, y, cols, rows, step=0.74, r=0.35, out=()):
    """The edge of a crystal from calcium and carbonate in turn, with the ball at the lower left at (x, y). out has the
    (column, row) of balls that are gone. Gives the place of each ball."""
    at = {}
    for j in range(rows):
        for i in range(cols):
            p = at[i, j] = (x + step * i, y + step * j)
            if (i, j) not in out:
                (carbonate if (i + j) % 2 else calcium)(c, p, r)
    return at


def crust(c, x0, x1, y, high, seed=0, colour=STONE):
    """A rough layer on a floor at the height y, about `high` thick."""
    n = max(4, round((x1 - x0) / 0.32))
    top = [(x0 + (x1 - x0) * k / n, y + high * (1 + 0.22 * math.sin(2.7 * k + seed) + 0.1 * math.sin(5.9 * k))) for k in range(n + 1)]
    c.path([(x0, y), *top, (x1, y)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.62), layer=FILL)


def kettle(c, x, y, s=1.0, fill=0.0, layer=0.0, seed=0):
    """A kettle in section, 3 cm wide and 2.6 cm high for s=1, with its floor from (x, y). fill is the height of the water as a share,
    and layer is the height of the crust in cm. Gives the place on the page of a point of the kettle."""

    def p(a, b):
        return x + s * a, y + s * b

    if fill:
        h = 2.2 * fill
        c.path([p(0.06, 0.06), p(2.94, 0.06), p(2.94 - 0.14 * h, h), p(0.06 + 0.14 * h, h)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
        c.segment(p(0.06 + 0.14 * h, h), p(2.94 - 0.14 * h, h), color=WATER, width=0.9, layer=FILL)
    if layer:
        crust(c, x + 0.1 * s, x + 2.9 * s, y + 0.05 * s, layer, seed)
    c.path([p(2.62, 2.35), p(0.38, 2.35), p(0, 0), p(3, 0), p(2.76, 1.5), p(3.42, 2.4), p(3.12, 2.42), p(2.66, 1.95)], color="ink", width=1.4)
    c.path([p(1.1, 2.35), p(1.1, 2.55), p(1.9, 2.55), p(1.9, 2.35)], color="ink", width=1.1)
    c.path([p(0.3, 2.05), p(-0.6, 1.9), p(-0.6, 0.55), p(0.1, 0.5)], color="ink", width=2.4)
    return p


def drop(c, p, r=0.3, colour=WATER):
    """A drop that hangs or falls, with its point above."""
    pts = [polar(p, a, r) for a in range(150, 391, 12)]
    c.path([(p[0], p[1] + 1.9 * r), *pts], closed=True, color=colour, width=0.9, fill=tint(colour, 0.75))


def cross(c, p, s=0.22, colour=BAD, width=2.2):
    """No."""
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color=colour, width=width, layer=MARK)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color=colour, width=width, layer=MARK)


def hook(c, p, s=0.22, colour=GOOD, width=2.2):
    """Yes."""
    c.path([(p[0] - s, p[1]), (p[0] - 0.25 * s, p[1] - 0.75 * s), (p[0] + s, p[1] + 0.8 * s)], color=colour, width=width, layer=MARK)


def name_in_photo(c, photo, at, text, to):
    """Words beside a photograph's detail, with a line to the pixel `at` that lies on the picture; `to` is in centimetres."""
    x, y = photo.p(at)
    q = (x + to[0], y + to[1])
    c.segment((x, y), q, color="white", width=2.4, layer=MARK)
    c.segment((x, y), q, width=0.8, layer=MARK)
    c.point((x, y), r=1.6)
    side = ("right" if to[0] > 0 else "left") if abs(to[0]) > abs(to[1]) else ("above" if to[1] > 0 else "below")
    c.label(q, text, pos=side, math=False, halo=True)


__all__ = ["ANION", "BAD", "CA", "CO3", "FE2", "FE3", "GOOD", "H", "HCO3", "IRON", "METAL", "RUST", "STONE", "WATER_BAR", "bicarbonate", "calcium", "carbonate",
           "cross", "crust", "crystal", "drop", "gas", "hook", "ion", "kettle", "name_in_photo", "proton", "quad"]
