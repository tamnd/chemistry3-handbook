"""Heads and tails together: at the surface of water, in a ball, round a drop of fat, in a double layer and on a fibre.

Each function takes the number of molecules, so that a count in the text and the count in the picture are one number.
The bends of the tails follow a fixed row of numbers, so a picture is the same each time.
"""

import math

from _e1 import fat_drop, polar, surfactant


def _bend(k, most):
    """The bend of the tail k: a fixed row between -most and most, with no run of equal ones."""
    return most * (2 * ((k * 0.618034 + 0.31) % 1) - 1)


def surface(c, x0, x1, y, n, charge=-1, length=1.1, r=0.15, bend=25.0, lean=0.0, sink=0.6):
    """n molecules on the surface of water at the height y, heads in the water and tails in the air, evenly from x0 to
    x1. lean lays the tails over, in degrees, for a surface with few molecules. Gives the places of the heads."""
    at = [(x0 + (x1 - x0) * (k + 0.5) / n, y - sink * r) for k in range(n)]
    for k, p in enumerate(at):
        surfactant(c, p, 90 + _bend(k, lean) + (lean if k % 2 else -lean) * 0.5, charge, length, r, bend=_bend(k, bend))
    return at


def ball(c, p, n, charge=-1, length=1.1, r=0.15, core=0.12, bend=20.0, start=90.0, miss=()):
    """A ball of tails (a micelle) cut open: n molecules in the plane of the cut, heads outside. Every second tail is drawn
    shorter, because the picture has no room for all ends in the middle; a real ball has no hole there. core is the free
    place in the middle. miss names molecules that are not there. Gives the radius with the heads."""
    q = core + length + 0.9 * r
    if 2 * math.pi * q < 2 * r * n:
        raise ValueError(f"{n} heads of this size do not fit round a ball of radius {q:.2f}")
    for k in range(n):
        if k not in miss:
            a = start + 360 * k / n
            surfactant(c, polar(p, a, q), a + 180, charge, length * (0.72 if k % 2 else 1), r, bend=_bend(k, bend), width=0.9)
    return q + r


def coat(c, p, radius, n, charge=-1, length=0.5, r=0.13, bend=30.0, start=90.0):
    """A drop of fat with its coat: heads in the water, tails in the fat. Gives the radius with the heads."""
    if 2 * math.pi * (radius + 0.6 * r) < 2 * r * n:
        raise ValueError(f"{n} heads of this size do not fit round the drop")
    fat_drop(c, p, radius)
    for k in range(n):
        a = start + 360 * k / n
        surfactant(c, polar(p, a, radius + 0.6 * r), a + 180, charge, length, r, bend=_bend(k, bend))
    return radius + 1.6 * r


def layer(c, x0, x1, y, n, charge=-1, length=1.0, r=0.15, gap=0.08, bend=15.0):
    """A double layer in water: two rows of n molecules, tail to tail, with the middle at the height y. Gives half of
    its thickness."""
    h = gap / 2 + length + 0.9 * r
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        surfactant(c, (x, y + h), 270, charge, length, r, bend=_bend(k, bend))
        surfactant(c, (x, y - h), 90, charge, length, r, bend=_bend(k + 7, bend))
    return h + r


def on_solid(c, x0, x1, y, n, charge=1, length=0.9, r=0.14, bend=30.0, heads_down=True):
    """n molecules on a solid with its surface at the height y: heads on it and tails away from it (a conditioner on
    hair), or tails on it with heads_down=False (soap on fat or on a dirty fibre)."""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        if heads_down:
            surfactant(c, (x, y + r), 90, charge, length, r, bend=_bend(k, bend))
        else:
            surfactant(c, (x, y + length + 0.9 * r), 270, charge, length, r, bend=_bend(k, bend))


__all__ = ["ball", "coat", "layer", "on_solid", "surface"]
