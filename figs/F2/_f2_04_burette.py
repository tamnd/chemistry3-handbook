"""Shared by the figures of F2, Section 4.5: the lower end of a burette, enlarged. In millimetres, as wide as in the real glass, but shorter."""

import math

from _f2_04 import STEEL, WATER, tint

R, BORE, TIP = 5.75, 2.6, 0.6          # inner radius of the tube, of the tap and at the end of the tip
OUTLINE = [(TIP, 0), (BORE, 10), (BORE, 30), (R, 35), (R, 200)]
TAP = (21.0, 27.0)


def radius(z):
    for (r0, z0), (r1, z1) in zip(OUTLINE, OUTLINE[1:], strict=False):
        if z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return R


def held(z0, z1, n=4000):
    """The volume in mL between two heights above the tip."""
    dz = (z1 - z0) / n
    return sum(math.pi * radius(z0 + (i + 0.5) * dz) ** 2 * dz for i in range(n)) / 1000


def lower_end(c, x, y, top=44.0, level=None, bubble=None, colour=WATER, opened=False, tap=True):
    """The end of a burette with its tip at (x, y). bubble=(low, high) is air in the tip."""
    def part(z0, z1):
        zs = [z0, *[z for _, z in OUTLINE if z0 < z < z1], z1]
        return [(x - radius(z), y + z) for z in zs] + [(x + radius(z), y + z) for z in reversed(zs)]
    level = top if level is None else level
    c.path(part(0, level), closed=True, fill=tint(colour, 0.6), color=None)
    if bubble:
        c.path(part(*bubble), closed=True, fill="white", color="ink", width=0.8)
    zs = [0, *[z for _, z in OUTLINE if 0 < z < top], top]
    for s in (-1, 1):
        c.path([(x + s * radius(z), y + z) for z in zs], width=1.1)
    if not tap:
        return
    a, b = y + TAP[0], y + TAP[1]
    m, w = (a + b) / 2, 5.6
    c.path([(x - w, a), (x + w, a), (x + w, b), (x - w, b)], closed=True, fill="white", width=1.0)
    if opened:
        c.polygon([(x - BORE, a), (x + BORE, a), (x + BORE, b), (x - BORE, b)], fill=tint(colour, 0.6), color=None)
    else:
        c.polygon([(x - w, m - 1.2), (x + w, m - 1.2), (x + w, m + 1.2), (x - w, m + 1.2)], fill=tint(colour, 0.6), width=0.5)
    c.segment((x + w, m), (x + w + 3, m), width=2.4, color=STEEL)
    if opened:
        c.segment((x + w + 3.2, m - 4.8), (x + w + 3.2, m + 4.8), width=3.4, color=STEEL)
    else:
        c.circle((x + w + 3.6, m), 1.9, fill=tint(STEEL, 0.4), color=STEEL, width=1.0)
