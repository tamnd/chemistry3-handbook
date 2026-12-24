"""Shared by the figures of S15 Chapter 1: the invented grains and beans, and a grain of rice.

All masses here are made up by a rule that this file shows. The spread of the grains, 13 percent of the mean, is the spread of the volumes
of single grains in Nádvorníková and others (2018). No person has weighed these things.
"""

import math
import random
import statistics

GRAIN = 20.0                                     # mg, the mean of one grain: 100 grains have 2.0 g
SPREAD = 0.13 * GRAIN                             # mg
RICE = "#A16207"
BEAN = "#4D7C0F"


def sixty_grains():
    """Sixty masses in mg that lie as evenly as a bell curve allows, in a mixed order. So their mean is 20 mg by construction."""
    bell = statistics.NormalDist(GRAIN, SPREAD)
    masses = [bell.inv_cdf((k + 0.5) / 60) for k in range(60)]
    random.Random(15).shuffle(masses)
    return masses


def tries(n, how_many=40):
    """The mean mass in mg of n grains taken blindly, how_many times."""
    dice = random.Random(1500 + n)
    return [statistics.fmean(dice.gauss(GRAIN, SPREAD) for _ in range(n)) for _ in range(how_many)]


def bean_run():
    """One invented run of the home lab: ten single beans in g as a scale with steps of 0.01 g shows them, the mass of all, their number."""
    dice = random.Random(2026)
    beans = [dice.gauss(0.20, 0.03) for _ in range(94)]
    return [round(b, 2) for b in beans[:10]], round(sum(beans), 2), len(beans)


def grain(c, x, y, angle=0.0, length=0.32, colour=RICE):
    """A grain of rice with its middle at (x, y), turned by angle degrees."""
    from chb.figlib import tint
    a = math.radians(angle)
    points = []
    for k in range(18):
        t = 2 * math.pi * k / 18
        u, v = length / 2 * math.cos(t), length * 0.16 * math.sin(t)
        points.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    c.path(points, closed=True, width=0.35, color=colour, fill=tint(colour, 0.82))


def heap(c, x, y, n, w, seed=1, length=0.32, high=0.5):
    """A heap of n grains on a flat place, with the middle of its foot at (x, y)."""
    dice = random.Random(seed)
    spots = []
    for _ in range(n):
        u = max(-0.98, min(0.98, dice.gauss(0, 0.42)))
        spots.append((x + u * w / 2, y + 0.06 + dice.random() * high * (1 - abs(u)) ** 0.8, dice.uniform(-35, 35)))
    for u, v, a in sorted(spots, key=lambda s: -s[1]):
        grain(c, u, v, a, length)


__all__ = ["BEAN", "GRAIN", "RICE", "SPREAD", "bean_run", "grain", "heap", "sixty_grains", "tries"]
