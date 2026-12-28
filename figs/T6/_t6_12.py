"""Shared by the figures of T6, Chapter 12: bubbles, the liquid, the film around a bubble, and the model of a film with a bulk behind it.

Water is pale blue, the inside of a bubble white, and the place where a reaction goes on green, with its name beside it.
"""

import math

from _t6 import A, GREY, TANK, tint

from chb.figlib import BACK, FILL, MAIN, MARK

REACT, SKIN = "#2B7A3D", "#1E5A96"
D, KM, CS = 2.0e-9, 1.0e-4, 8.3                          # m2/s, m/s, mg/L


def factor(ha):
    """Enhancement factor of a first order reaction with an empty bulk."""
    return ha / math.tanh(ha) if ha > 1e-6 else 1.0


def rate(k, a, liquid):
    """Rate over c_s in one cubic metre of vessel, 1/s: film and bulk together. a in 1/m, liquid is its share of the vessel."""
    ha = math.sqrt(k * D) / KM
    behind = liquid / a - D / KM                         # cubic metres of bulk behind each square metre
    s = math.sinh(min(ha, 300))
    bulk = KM * ha / s / (k * behind + KM * ha / math.tanh(ha))
    return a * (KM * ha / math.tanh(ha) - KM * ha * bulk / s)


def k_of(ha):
    return (ha * KM) ** 2 / D


COLUMN, FILMS = (200.0, 0.90), (500.0, 0.05)             # surface and share of liquid of the two model vessels


def film_curve(u, ha):
    """c over c_s in the film at the part u of its thickness, with an empty bulk."""
    return math.sinh(ha * (1 - u)) / math.sinh(ha) if ha > 1e-6 else 1 - u


def limited(ha, most):
    """Enhancement factor with a limited partner (the approximation of Van Krevelen and Hoftijzer)."""
    lo, hi = 1.0, most
    for _ in range(80):
        f = (lo + hi) / 2
        r = ha * math.sqrt(max((most - f) / (most - 1), 1e-12))
        lo, hi = (f, hi) if factor(r) > f else (lo, f)
    return (lo + hi) / 2


def liquid(c, x0, y0, x1, y1, share=0.88, layer=BACK):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(TANK, share), layer=layer)


def bubble(c, x, y, r, width=1.1, colour=SKIN, shine=True, layer=MAIN):
    """A round bubble with a small light on it."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=width, layer=layer)
    if shine and r > 0.12:
        c.path([(x + 0.62 * r * math.cos(t), y + 0.62 * r * math.sin(t)) for t in (2.0, 2.2, 2.4, 2.6, 2.8)], color=GREY, width=0.8, layer=layer)


def flat(c, x, y, rx, ry, width=1.1, colour=SKIN, layer=MAIN):
    """A flattened bubble."""
    c.path([(x + rx * math.cos(2 * math.pi * i / 48), y + ry * math.sin(2 * math.pi * i / 48)) for i in range(48)], closed=True, color=colour, width=width, fill="#ffffff", layer=layer)


def crowd(sizes, x0, y0, x1, y1, seed=1, gap=1.12):
    """Places for discs of the given radii in the box, the largest first, always the same for the same seed."""
    s, out = seed, []
    for r in sorted(sizes, reverse=True):
        for tries in range(60000):
            s = (s * 48271) % 2147483647
            u = s / 2147483647
            s = (s * 48271) % 2147483647
            x, y = x0 + r + (x1 - x0 - 2 * r) * u, y0 + r + (y1 - y0 - 2 * r) * s / 2147483647
            if all(math.hypot(x - p, y - q) > gap * (r + t) for p, q, t in out):
                out.append((x, y, r))
                break
        else:
            raise ValueError("no room")
    return out


def star(c, x, y, r=0.13, colour=REACT):
    """A molecule that has reacted."""
    pts = [(x + (r if i % 2 == 0 else 0.42 * r) * math.cos(math.pi / 2 + math.pi * i / 5), y + (r if i % 2 == 0 else 0.42 * r) * math.sin(math.pi / 2 + math.pi * i / 5)) for i in range(10)]
    c.path(pts, closed=True, color=colour, width=0.6, fill=colour, layer=MARK)


__all__ = ["A", "FILL"]
