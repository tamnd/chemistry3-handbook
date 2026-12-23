"""P3, Chapter 4, fig:one-tidy-crystal-warm-room. A few molecules of water in a freezer before and after freezing."""

import math
import random

from _p3_04 import BIG, COLD, GREY, HEAT, STOCK, WATER, flow, freezing, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.95
ICE, BOX = freezing(-10)
assert ICE < 0 < BOX and ICE + BOX > 0
SIDE = 0.62                                                          # cm between two neighbours


def net():
    """The corners of a net of six-rings, with the middle at (0, 0)."""
    out = []
    for m, n in ((0, 0), (1, 0), (-1, 0)):
        cx, cy = m * math.sqrt(3) * SIDE, n
        for k in range(6):
            a = math.radians(30 + 60 * k)
            p = (cx + SIDE * math.cos(a), cy + SIDE * math.sin(a))
            if all(math.dist(p, q) > 0.05 for q in out):
                out.append(p)
    return out


PLACES = sorted(net(), key=lambda p: (p[1] < 0, -p[0] if p[1] > 0 else p[0]))            # round the edge, so each one has the next as a neighbour
assert len(PLACES) == 14 and all(abs(math.dist(PLACES[k - 1], PLACES[k]) - SIDE) < 1e-9 for k in range(14))


def molecule(c, x, y, a):
    """A molecule of water: a large circle and two small ones at 104.5 degrees."""
    for s in (-1, 1):
        b = a + s * math.radians(52.25)
        c.circle((x + 0.19 * math.cos(b), y + 0.19 * math.sin(b)), 0.085, color=STOCK, fill="white", width=0.6)
    c.circle((x, y), 0.15, color=WATER, fill=tint(WATER, 0.35), width=0.7)


@figure("p3-04-tidy-crystal-warm-room", size=(FULL, H), kind="particles",
        alt="Two pictures of a freezer with a little water in the middle. Before: 14 molecules of water lie in all directions, and the molecules of the freezer around them move little. After: the 14 sit in "
            "three rings of six, and the molecules around them move more. Water loses 20.58 joules per kelvin, the freezer gains 21.39.")
def crystal(c):
    page(c, FULL, H)
    for n, x in enumerate((3.15, 10.3)):
        c.rounded_rect(x - 3.1, 1.7, x + 3.1, 7.3, 0.2, color=COLD, fill=tint(COLD, 0.93), width=1.1)
        c.rounded_rect(x - 2.0, 3.2, x + 2.0, 5.8, 0.15, color=WATER, fill=tint(WATER, 0.88), width=0.9)
        rnd = random.Random(4)
        if n:
            for p in PLACES:
                for q in PLACES:
                    if p < q and math.dist(p, q) < 1.01 * SIDE:
                        c.segment((x + p[0], 4.5 + p[1]), (x + q[0], 4.5 + q[1]), color=GREY, width=0.8, dash="dotted")
            for k, (a, b) in enumerate(PLACES):
                q = PLACES[(k + 1) % 14]
                molecule(c, x + a, 4.5 + b, math.atan2(q[1] - b, q[0] - a) - math.radians(52.25))   # one H to the next, one H outward
        else:
            spots = []
            while len(spots) < len(PLACES):
                p = (rnd.uniform(-1.5, 1.5), rnd.uniform(-0.98, 0.98))
                if all(math.dist(p, q) > 0.5 for q in spots):
                    spots.append(p)
            for a, b in spots:
                molecule(c, x + a, 4.5 + b, rnd.uniform(0, 6.28))
        rnd = random.Random(7)
        ring = [(x - 2.65, 3.2), (x - 2.6, 4.6), (x - 2.62, 5.9), (x - 1.9, 7.0), (x - 0.6, 7.1), (x + 0.75, 6.95), (x + 2.0, 7.1), (x + 2.6, 5.7), (x + 2.55, 4.3), (x + 1.9, 2.95),
                (x + 0.5, 2.8), (x - 1.0, 2.95)]
        ring = [(u, v - 0.45) for u, v in ring]
        for p in ring:
            a, v = rnd.uniform(0, 6.28), 0.42 if n else 0.16
            c.circle(p, 0.13, color=GREY, fill=tint(GREY, 0.45), width=0.6)
            c.arrow((p[0] + 0.14 * math.cos(a), p[1] + 0.14 * math.sin(a)), (p[0] + (0.2 + v) * math.cos(a), p[1] + (0.2 + v) * math.sin(a)), color=HEAT if n else GREY, width=0.8)
        say(c, x, 1.28, ("before: water at −10 °C", "after: ice at −10 °C")[n])
    flow(c, (6.35, 4.5), (7.1, 4.5), 1, 1, STOCK, 0.08)
    say(c, 10.3, 0.77, f"ice: fewer ways, ${signed(ICE, 2)}$ J/K", WATER)
    say(c, 10.3, 0.27, f"freezer: more ways, ${signed(BOX, 2)}$ J/K", COLD)
    say(c, 3.15, 0.6, "the numbers are for one mole", "mutedtext")
    assert 10.3 + 3.1 < BIG
