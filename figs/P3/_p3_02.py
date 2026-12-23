"""Shared by the figures of P3, Chapter 2: pistons, gases, weights, and the two ways of one mole on the map of p and V.

The canvas is in centimetres (_p3.page). Pressures are in bar, volumes in litres and temperatures in kelvin.
"""

import math
import random

from _p3 import GREY, STRUT, tint

R = 8.314462618
STEEL, WATER, LEAD, SAND, BRASS, RUBBER = "#64748B", "#2F7FB5", "#475569", "#C8963E", "#A16207", "#374151"
HOT, COOL = "#BE123C", "#1D4ED8"
WATER_C = 4.18                              # J/(g K)


def litres(kelvin, bar, mole=1.0):
    """The volume of an ideal gas."""
    return mole * R * kelvin / (bar * 100)


def slow_work(kelvin, first, last):
    """What one mole gives on the slowest path in a bath, in J, from the pressure first to last."""
    return R * kelvin * math.log(first / last)


def stairs(kelvin, pressures):
    """What one mole gives when the pressure outside takes the values of the list after the first one, in J."""
    return sum(q * 100 * (litres(kelvin, q) - litres(kelvin, p)) for p, q in zip(pressures, pressures[1:], strict=False))


def cylinder(c, x, y, w, h, level, fill=COOL, stops=False, rod=0.8, k=0.75, wall=1.6):
    """A cylinder with an open top and its lower left corner at (x, y). The piston stands at `level` above the floor. stops
    draws two pins above the piston. Gives the height of the top of the piston."""
    c.polygon([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], fill=tint(fill, k), color=None)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color="ink", width=wall)
    t = 0.2
    c.polygon([(x + 0.04, y + level), (x + w - 0.04, y + level), (x + w - 0.04, y + level + t), (x + 0.04, y + level + t)], fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
    if rod:
        c.segment((x + w / 2, y + level + t), (x + w / 2, y + level + t + rod), color=STEEL, width=3.0)
    if stops:
        for s in (0, 1):
            a = x + s * w
            c.segment((a - 0.22, y + level + t + 0.09), (a + 0.22, y + level + t + 0.09), color="ink", width=3.0)
    return y + level + t


def molecules(c, box, n, colour=GREY, seed=3, r=0.06, pair=True, tail=0.0):
    """Molecules in the box (x0, y0, x1, y1), far enough from each other. They stand for many. tail draws a mark for the motion."""
    x0, y0, x1, y1 = box
    rng, done, apart = random.Random(seed), [], math.sqrt((x1 - x0) * (y1 - y0) / n)
    while len(done) < n:
        apart *= 0.998
        p = (rng.uniform(x0 + 0.13, x1 - 0.13), rng.uniform(y0 + 0.13, y1 - 0.13))
        if all(math.dist(p, d) > apart for d in done):
            done.append(p)
    for p in done:
        t = rng.uniform(0, 2 * math.pi)
        if tail:
            c.segment(p, (p[0] - tail * math.cos(t + 1), p[1] - tail * math.sin(t + 1)), color=colour, width=0.7)
        for s in ((-1, 1) if pair else (0,)):
            c.circle((p[0] + s * 0.8 * r * math.cos(t), p[1] + s * 0.8 * r * math.sin(t)), r, color=None, fill=colour, n=14)
    return done


def weight(c, x, y, w, h, words="", colour=LEAD):
    """A block of metal with the middle of its floor at (x, y)."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill=tint(colour, 0.35), color=colour, width=0.9)
    if words:
        c.text((x, y + h / 2), STRUT + words, color="white" if colour == LEAD else "ink")


def flame(c, x, y, s=1.0):
    """A small flame with its foot at (x, y)."""
    for k, col in ((1.0, "#EA580C"), (0.55, "#FACC15")):
        c.path([(x, y), (x - 0.2 * k * s, y + 0.18 * k * s), (x - 0.1 * k * s, y + 0.45 * k * s), (x, y + 0.75 * k * s), (x + 0.12 * k * s, y + 0.42 * k * s), (x + 0.2 * k * s, y + 0.16 * k * s), (x, y)],
               color=None, fill=col, closed=True, smooth=True)


def thermometer(c, x, y, h, part, colour=HOT, r=0.13):
    """A thermometer of glass with the middle of its bulb at (x, y)."""
    c.rounded_rect(x - 0.09, y, x + 0.09, y + h, 0.08, color="ink", width=0.8, fill="white")
    c.segment((x, y), (x, y + 0.1 + (h - 0.3) * part), color=colour, width=2.0)
    c.circle((x, y), r, color="ink", width=0.8, fill=colour, n=24)


def bars(c, x, y, w, values, colours, scale, words, line="ink"):
    """Bars from the line y = `y`, up for a plus and down for a minus."""
    for k, (v, col, t) in enumerate(zip(values, colours, words, strict=True)):
        a = x + k * w * 1.5
        c.polygon([(a, y), (a + w, y), (a + w, y + v * scale), (a, y + v * scale)], fill=tint(col, 0.45), color=col, width=1.0)
        c.text((a + w / 2, y + v * scale), STRUT + t, pos="above" if v > 0 else "below", color=col, gap=2)
    c.segment((x - 0.3, y), (x + (len(values) * 1.5 - 0.5) * w + 0.3, y), color=line, width=1.0)


__all__ = ["BRASS", "COOL", "GREY", "HOT", "LEAD", "R", "RUBBER", "SAND", "STEEL", "STRUT", "WATER", "WATER_C", "bars", "cylinder", "flame", "litres", "molecules",
           "slow_work", "stairs", "thermometer", "tint", "weight"]
