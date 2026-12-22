"""P1, Chapter 13, fig:gas-opening. A bicycle on its tyres, and the air in a tyre at its true scale."""

import math
import random

from _p1_13 import AIR, OXYGEN, PUSH, tint

from chb.figlib import BACK, FULL, figure

K_B, N_A, M_AIR = 1.380649e-23, 6.02214076e23, 28.96e-3
P, T = 500e3, 293.15                                    # Pa and K, the air in the tyre: 4 bar more than outside
ROOM = K_B * T / P * 1e27                               # nm3 for each molecule
assert round(ROOM ** (1 / 3), 1) == 2.0
TYRE = 2 * math.pi * 0.327 * math.pi * 0.016 ** 2       # m3, a tyre 32 mm wide on a rim of 622 mm
assert round(TYRE * 1e3, 1) == 1.7
GRAMS = 2 * P * TYRE / (K_B * N_A * T) * M_AIR * 1e3
assert 19 < GRAMS < 20                                  # g, the air in both tyres
LOOK = 6.0                                              # nm, the radius of the round look
COUNT = round(math.pi * LOOK ** 2 * 2.0 / ROOM)         # the molecules in a slice 2 nm thick
assert COUNT == 28


def places(n, radius, apart, seed):
    rnd, out = random.Random(seed), []
    while len(out) < n:
        r, a = radius * math.sqrt(rnd.random()), 2 * math.pi * rnd.random()
        p = (r * math.cos(a), r * math.sin(a))
        if all(math.dist(p, q) > apart for q in out):
            out.append(p)
    return out


def wheel(c, x, y):
    c.circle((x, y), 3.4, width=1.0, fill=tint(AIR, 0.70), layer=BACK)
    c.circle((x, y), 3.08, width=1.0, fill="white", layer=BACK)
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + 0.2 * math.cos(a), y + 0.2 * math.sin(a)), (x + 3.08 * math.cos(a), y + 3.08 * math.sin(a)),
                  color="muted", width=0.3)
    c.circle((x, y), 0.2, width=0.8, fill="white")


@figure("p1-13-opening", size=(FULL, 2.55), kind="drawing",
        alt="A bicycle on two tyres, with an arrow down on the saddle for your weight. A round look into the front tyre "
            "shows 28 small molecules, 22 of nitrogen and 6 of oxygen, with much empty space between them. A bar shows "
            "2 nanometres, about six times the size of a molecule.")
def opening(c):
    c.segment((-4.2, -3.4), (14.2, -3.4), color="muted", width=0.8)
    rear, front, pedal = (0, 0), (10.1, 0), (4.2, -0.5)
    wheel(c, *rear)
    wheel(c, *front)
    seat, top, low = (2.7, 4.6), (8.55, 5.0), (8.95, 3.7)
    for p, q in ((rear, pedal), (rear, seat), (pedal, seat), (seat, top), (pedal, low), (top, low), (low, front)):
        c.segment(p, q, width=2.0)
    c.segment(seat, (2.42, 5.6), width=1.6)
    c.path([(1.4, 5.75), (3.7, 5.6)], width=3.4)
    c.path([(8.55, 5.0), (8.35, 5.7), (9.2, 5.75), (9.6, 5.35), (9.2, 4.95)], width=1.8)
    c.circle(pedal, 0.75, width=1.0, fill="white")
    c.segment((3.7, 0.9), (4.7, -1.9), width=1.4)
    c.arrow((2.5, 8.4), (2.5, 5.95), color=PUSH, width=1.8)
    c.text((2.9, 7.6), "your weight", pos="right", color=PUSH)
    # the look into the tyre
    x, y, r = 19.6, 1.2, 4.3
    nm = r / LOOK
    a0 = math.radians(28)
    spot = (front[0] + 3.24 * math.cos(a0), front[1] + 3.24 * math.sin(a0))
    c.circle(spot, 0.22, width=0.9, color="ink")
    d = math.dist(spot, (x, y))
    turn = math.atan2(y - spot[1], x - spot[0])
    for s in (1, -1):
        a = turn + s * math.acos(-(r - 0.22) / d)
        c.segment((spot[0] + 0.22 * math.cos(a), spot[1] + 0.22 * math.sin(a)),
                  (x + r * math.cos(a), y + r * math.sin(a)), color="muted", width=0.6)
    c.circle((x, y), r, width=1.0, fill=tint(AIR, 0.95), layer=BACK)
    rnd = random.Random(5)
    for k, (u, v) in enumerate(places(COUNT, LOOK - 0.45, 0.95, 11)):
        colour = OXYGEN if k < 6 else AIR
        a = math.pi * rnd.random()
        for s in (1, -1):
            c.circle((x + nm * (u + s * 0.055 * math.cos(a)), y + nm * (v + s * 0.055 * math.sin(a))), nm * 0.16,
                     color=colour, fill="white" if k < 6 else colour, width=0.7 if k < 6 else 0.2)
    c.segment((x - nm, y - r - 0.7), (x + nm, y - r - 0.7), width=1.2)
    for s in (1, -1):
        c.segment((x + s * nm, y - r - 0.9), (x + s * nm, y - r - 0.5), width=0.9)
    c.text((x + nm + 0.2, y - r - 0.7), "2 nm", pos="right")
    c.text((x, y + r + 0.65), "a look into the tyre")
