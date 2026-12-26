"""Rows of bonds and clouds for P5, Chapter 9."""

import math

from _p5_09 import BOX, GREY, JUMP, np, say, tint

PLUS, MINUS = tint(JUMP, 0.55), "#E3E6EA"


def row(c, x, y, bonds, short=0.46, long=0.56, dots=True, colour="ink"):
    """A straight row of bonds: 2 is short and thick, 1 is long and thin, 1.5 is in between. Gives the places of the atoms."""
    at = [x]
    for b in bonds:
        d = {2: short, 1: long, 1.5: (short + long) / 2}[b]
        a, e = at[-1], at[-1] + d
        if b == 1.5:
            c.segment((a, y + 0.05), (e, y + 0.05), color=colour, width=1.6)
            c.segment((a, y - 0.06), (e, y - 0.06), color=colour, width=1.0, dash="dashed")
        else:
            c.segment((a, y), (e, y), color=colour, width=4.4 if b == 2 else 1.1)
        at.append(e)
    if dots:
        for a in at:
            c.circle((a, y), 0.055, color="ink", width=0.4, fill="ink")
    return at


def lobe(c, x, y, turn, long=0.9, wide=0.34, plus=True, sign=True, layer=2, dash="solid"):
    """One half of a p cloud, with its tip at (x, y). turn is its direction in degrees."""
    q, pts = math.radians(turn), []
    for k in range(41):
        t = math.pi * k / 40
        a = long * (1 - math.cos(2 * t)) / 2
        b = wide * math.sin(2 * t) * (0.55 + 0.45 * a / long)
        pts.append((x + a * math.cos(q) - b * math.sin(q), y + a * math.sin(q) + b * math.cos(q)))
    c.path(pts, closed=True, color=JUMP if plus else GREY, width=0.9, fill=PLUS if plus else MINUS, layer=layer, dash=dash)
    if sign:
        say(c, x + 0.68 * long * math.cos(q), y + 0.68 * long * math.sin(q), "$+$" if plus else "$-$", pos="center", size="footnotesize")


def wave_floor(high, bond=0.123, n=360):
    """The energies in eV of a box that ends one bond outside of a row of 22 atoms, with a floor that is lower by `high` at
    the short bonds than at the long ones. The list begins with the lowest level."""
    x = np.linspace(0, 23 * bond, n + 2)[1:-1]
    k = BOX / math.pi**2 / (x[1] - x[0]) ** 2
    v = -high / 2 * np.cos(math.pi * (x - 1.5 * bond) / bond)
    return np.linalg.eigvalsh(np.diag(2 * k + v) - np.diag(np.full(n - 1, k), 1) - np.diag(np.full(n - 1, k), -1))


__all__ = ["MINUS", "PLUS", "lobe", "row", "wave_floor"]
