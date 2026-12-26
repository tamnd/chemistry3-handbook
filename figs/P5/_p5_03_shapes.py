"""Small molecules in space for the figures of P5, Chapter 3: carbon dioxide, ammonia, methane and water with their three axes.

The shapes are measured lengths and angles: C-O 116.0 pm; N-H 101.2 pm and 106.7 degrees; C-H 108.7 pm; O-H 95.8 pm and 104.5
degrees. Each molecule stands with its middle of mass at the origin.
"""

import math

from _p5 import GREY, JUMP, SHAKE, TURN, atom, tint

from chb.figlib import MARK
from chb.figlib import elements as el

WEIGHT = {"H": 1.00782503, "C": 12.0, "N": 14.0030740, "O": 15.9949146}


def _middle(atoms):
    m = sum(WEIGHT[a] for a, _ in atoms)
    mid = [sum(WEIGHT[a] * p[i] for a, p in atoms) / m for i in range(3)]
    return [(a, tuple(p[i] - mid[i] for i in range(3))) for a, p in atoms]


def _ammonia():
    d, angle = 101.2, math.radians(106.7)
    side = 2 * d * math.sin(angle / 2)                              # from H to H
    r = side / math.sqrt(3)
    return [("N", (0, 0, math.sqrt(d * d - r * r)))] + [("H", (r * math.cos(t), r * math.sin(t), 0)) for t in (0, math.tau / 3, 2 * math.tau / 3)]


def _water():
    d, half = 95.8, math.radians(104.5 / 2)
    return [("O", (0, 0, d * math.cos(half))), ("H", (d * math.sin(half), 0, 0)), ("H", (-d * math.sin(half), 0, 0))]


_K = 108.7 / math.sqrt(3)
SHAPES = {"CO2": _middle([("C", (0, 0, 0)), ("O", (0, 0, 116.0)), ("O", (0, 0, -116.0))]), "NH3": _middle(_ammonia()),
          "CH4": _middle([("C", (0, 0, 0)), ("H", (_K, _K, _K)), ("H", (_K, -_K, -_K)), ("H", (-_K, _K, -_K)), ("H", (-_K, -_K, _K))]), "H2O": _middle(_water())}


def moments(name):
    """The three moments about x, y and z, in u pm squared. For these four molecules they are the moments of the axes."""
    out = []
    for i in range(3):
        out.append(sum(WEIGHT[a] * sum(p[k] ** 2 for k in range(3) if k != i) for a, p in SHAPES[name]))
    return out


def look(p, turn, tilt):
    """(right, up, towards the eye) of a point after a turn about the upright axis z and a tilt towards the eye, in degrees."""
    t, e = math.radians(turn), math.radians(tilt)
    x, y = p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)
    return x, p[2] * math.cos(e) + y * math.sin(e), -y * math.cos(e) + p[2] * math.sin(e)


def show(c, name, x, y, turn=25, tilt=20, pm=1 / 95, reach=165, up=None, letters=True):
    """The molecule with its middle at (x, y). Axes with equal moments have the same line. reach is the half length of an axis in pm, and up that of the
    upright one. Without letters there are no axes and no letters."""
    if letters:
        near = moments(name)
        big = max(near)
        kinds, seen = [], []
        for v in near:
            for k, w in enumerate(seen):
                if abs(v - w) < 1e-3 * big:
                    kinds.append(k)
                    break
            else:
                kinds.append(len(seen))
                seen.append(v)
        for i, k in enumerate(kinds):
            end = [0, 0, 0]
            end[i] = up if up and i == 2 else reach
            r, u, _ = look(end, turn, tilt)
            colour, dash = ((TURN, "solid"), (SHAKE, "dashed"), (JUMP, "dotted"))[k]
            c.segment((x - r * pm, y - u * pm), (x + r * pm, y + u * pm), color=colour, width=1.5, dash=dash)
    spots = [(a, look(p, turn, tilt)) for a, p in SHAPES[name]]
    order = sorted(range(len(spots)), key=lambda k: spots[k][1][2])
    mid = spots[0][1]
    for k in order:
        a, (r, u, _) = spots[k]
        if k:
            c.segment((x + mid[0] * pm, y + mid[1] * pm), (x + r * pm, y + u * pm), color=GREY, width=2.6)
    for k in order:
        a, (r, u, _) = spots[k]
        if letters:
            atom(c, x + r * pm, y + u * pm, a)
        else:
            c.circle((x + r * pm, y + u * pm), 0.15 if a == "H" else 0.22, color="ink", width=0.7, fill=tint(el.colour(a), 0.55), layer=MARK)
    return [(a, (x + r * pm, y + u * pm)) for a, (r, u, _) in spots]


__all__ = ["SHAPES", "look", "moments", "show"]
