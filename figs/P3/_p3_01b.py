"""Shared by the figures of P3, Chapter 1: the gas thermometer in a bath."""

import math

from _p3 import GREY, STRUT, tint
from _p3_01 import COLD, ICE, WARM


def bulb(c, x, y, r, reading, bath, words, full=1.0, part=0.5, hot=False, w=3.4, h=2.9):
    """A closed bulb of gas in a bath with a gauge above it. (x, y) is the middle of the floor of the bath, reading the words on
    the gauge, part the place of the needle from 0 to 1. bath is "ice" (water, ice and steam in a closed cell), "boil" or "plain"."""
    colour = WARM if hot else COLD
    top = y + 0.8 * h
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, top), (x - w / 2, top)], fill=tint(colour, 0.85), color=None)
    c.segment((x - w / 2, top), (x + w / 2, top), color=colour, width=0.6)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.3)
    if bath == "ice":
        c.segment((x - w / 2, y + h), (x - 0.12, y + h), color="ink", width=1.3)
        c.segment((x + 0.12, y + h), (x + w / 2, y + h), color="ink", width=1.3)
        for dx, dy in ((-1.35, 0.55), (-1.3, 0.05), (1.0, 0.5), (0.95, 0.0)):
            z = top - 0.42 - (0.35 if dy < 0.1 else 0) + 0.12 * dy
            c.polygon([(x + dx, z), (x + dx + 0.36, z + 0.03), (x + dx + 0.33, z + 0.36), (x + dx - 0.02, z + 0.33)], fill="white", color=ICE, width=0.8)
    if bath == "boil":
        for dx, z in ((-1.3, 0.35), (-1.1, 0.9), (-1.35, 1.5), (1.2, 0.5), (1.35, 1.1), (1.15, 1.75)):
            c.circle((x + dx, y + z), 0.09, color=colour, width=0.6, fill="white", n=20)
    by = y + 0.36 * h
    c.path([(x, by), (x, y + h + 0.75)], color="ink", width=3.2)
    c.path([(x, by), (x, y + h + 0.75)], color="white", width=1.6)
    c.circle((x, by), r, color="ink", width=1.2, fill="white")
    gy = y + h + 1.45
    c.circle((x, gy), 0.72, color="ink", width=1.2, fill="white")
    for k in range(11):
        a = math.radians(210 - 24 * k)
        c.segment((x + 0.6 * math.cos(a), gy + 0.6 * math.sin(a)), (x + 0.68 * math.cos(a), gy + 0.68 * math.sin(a)), color="ink", width=0.5)
    a = math.radians(210 - 240 * part / full)
    c.segment((x, gy), (x + 0.52 * math.cos(a), gy + 0.52 * math.sin(a)), color=colour, width=1.6)
    c.circle((x, gy), 0.05, color="ink", fill="ink", n=12)
    c.text((x + 0.95, gy), STRUT + reading, pos="right", gap=0)
    c.text((x, y - 0.42), STRUT + words)
    return x, by


def gas(c, x, y, r, n=9, seed=2, colour=GREY):
    """A few molecules of two atoms in the bulb; they stand for many."""
    import random
    rng, done, apart = random.Random(seed), [], 0.3
    while len(done) < n:
        apart *= 0.999                     # a full bulb lets them come closer
        a, q = rng.uniform(0, 2 * math.pi), (r - 0.14) * math.sqrt(rng.random())
        p = (x + q * math.cos(a), y + q * math.sin(a))
        if all(math.dist(p, d) > apart for d in done):
            done.append(p)
            t = rng.uniform(0, math.pi)
            for s in (-1, 1):
                c.circle((p[0] + s * 0.05 * math.cos(t), p[1] + s * 0.05 * math.sin(t)), 0.065, color=None, fill=colour, n=14)


__all__ = ["bulb", "gas"]
