"""F2, Chapter 3, fig:eha-through-the-glove. Random walkers in a film: the same piece at three times. Simulated, with a fixed seed."""

import random

from _f2_03 import GLOVE, LIQUID, SKIN, spline

from chb.figlib import FULL, figure, tint

N, L = 90, 24                # walkers at the edge, and the film in steps
TIMES = (40, 190, 700)


def walk(seed=5):
    """The places of the walkers at the three times. The outside always gives new walkers, and the inside takes away the ones that come out."""
    rng = random.Random(seed)
    places, out, snaps = [], 0, []
    for t in range(1, TIMES[-1] + 1):
        new = []
        for x, y in places:
            y += rng.choice((-1, 1))
            x = (x + rng.choice((-0.35, 0, 0.35))) % 36
            if y >= L:
                out += 1
            elif y > 0:
                new.append((x, y))
        places = new
        if rng.random() < 0.9:
            places.append((rng.uniform(0, 36), 1))
        if t in TIMES:
            snaps.append((t, list(places), out))
    return snaps


def spread(n, w, h, gap, seed=11):
    """n places in a box that keep a distance from each other."""
    rng, out = random.Random(seed), []
    for _ in range(20000):
        p = (rng.uniform(0.1, w - 0.1), rng.uniform(0.1, h - 0.1))
        if len(out) < n and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
    return out


LIQUID_AT = spread(50, 4.2, 1.1, 0.2)
SNAPS = walk()
FIRST = [s[2] for s in SNAPS]
assert FIRST[0] == 0 and FIRST[1] <= 3 and FIRST[2] >= 8


@figure("f2-03-through-the-glove", size=(FULL, 2.6), kind="particles",
        alt="Three pictures of the same piece of a film, with a liquid above it and air above a hand below it. At first the molecules of the liquid are only in "
            "the upper part of the film. Later some of them are in the middle and a few have come far. At the end they are spread from the outside to the inside, "
            "and several have come out on the side of the hand.")
def through(c):
    c.view(0, 13.4, 0, 6.5)
    rng = random.Random(3)
    for i, (_, places, out) in enumerate(SNAPS):
        x0, w, y0, y1 = 0.05 + 4.55 * i, 4.2, 1.75, 4.65
        c.polygon([(x0, y1), (x0 + w, y1), (x0 + w, 5.75), (x0, 5.75)], fill=tint(LIQUID, 0.86), color=None)
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y1), (x0, y1)], fill=tint(GLOVE, 0.85), color=GLOVE, width=0.8)
        for k in range(9):                          # the chains
            y = y0 + 0.2 + 0.31 * k
            pts = [(x0 + 0.04 + (w - 0.08) * j / 9, min(y1 - 0.06, max(y0 + 0.06, y + rng.uniform(-0.3, 0.3)))) for j in range(10)]
            c.path(spline(pts, 5), color=tint(GLOVE, 0.45), width=0.6)
        for x, y in LIQUID_AT:
            c.circle((x0 + x, y1 + y), 0.065, fill=tint(LIQUID, 0.2), color=None)
        for x, y in places:
            c.circle((x0 + 0.1 + (w - 0.2) * x / 36, y1 - (y1 - y0) * y / L), 0.075, fill=LIQUID, color="white", width=0.4)
        for j in range(min(out, 14)):
            c.circle((x0 + 0.2 + (w - 0.4) * ((j * 0.618 + 0.3) % 1), 1.02 + 0.6 * ((j * 0.755 + 0.2) % 1)), 0.075, fill=LIQUID, color="white", width=0.4)
        c.polygon([(x0, 0.55), (x0 + w, 0.55), (x0 + w, 0.95), (x0, 0.95)], fill=tint(SKIN, 0.55), color=None)
        c.text((x0 + w / 2, 0.5), ("at first", "at the breakthrough", "later")[i], pos="below", gap=3)
    c.text((0.1, 6.1), "liquid", pos="right", gap=0, color=LIQUID)
    c.text((4.65, 6.1), "film of the glove, chains in blue", pos="right", gap=0, color=GLOVE)
    c.text((11.55, 6.1), "skin at the bottom", gap=0, color=SKIN)
