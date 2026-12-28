"""Wheels of a catalyst for the figures of I3: stations round a ring with their count, arrows between them, and what comes and leaves.

    at = wheel(c, (7.4, 3.6), 3.9, 2.9, HYDROGEN_WHEEL)
    partner(c, (7.4, 3.6), 3.9, 2.9, 45, "H2")                 # comes in between the first and the second station
    flat(c, (3.0, 3.0), "Rh", {"up": "H", "ne": "S"})           # a complex as a flat drawing

A station is (formula, count, oxidation number). The first one stands above, the others follow with the clock.
"""

import math

from _i3 import CARBON, CHLORINE, DISC, EDGE, EMPTY, GIFT, HYDROGEN, METAL, PHOSPHINE, SHORE, ce, curl, say
from chb.figlib import tint

L_, S_ = "L", "S"
HYDROGEN_WHEEL = (("RhClL2", 14, "I"), ("RhH2ClL2", 16, "III"), ("RhH2Cl(S)L2", 18, "III"), ("RhH(R)ClL2", 16, "III"))
DOOR = ("RhClL3", 16, "I")
HUE = {"H": HYDROGEN, "Cl": CHLORINE, "L": PHOSPHINE, "S": GIFT, "R": GIFT, "": EMPTY}
BRINGS = {"H": 1, "Cl": 1, "L": 2, "S": 2, "R": 1, "": 0}


def spot(o, rx, ry, angle):
    a = math.radians(angle)
    return o[0] + rx * math.cos(a), o[1] + ry * math.sin(a)


def station(c, p, what, w=2.7, h=1.06, metal="Rh", fill="white", hue=METAL, width=1.3, small="small", dash="solid"):
    """A box with the formula, and under it the count and the oxidation number. what may be None: an empty box with a question mark."""
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, color=hue, width=width, fill=fill, dash=dash)
    if what is None:
        say(c, x, y, r"\textbf{?}", size="Large", color="#B45309")
        return
    formula, count, number = what
    if count is None:
        say(c, x, y, ce(formula))
        return
    say(c, x, y + 0.23, ce(formula))
    say(c, x, y - 0.24, f"{count}" + (f", {metal}({number})" if number else ""), size=small, color="mutedtext")


def ring(c, o, rx, ry, angles, boxes, hue=METAL, width=2.0, gap=0.1):
    """Arrows with the clock from station to station. boxes are the half sizes that stay free round each place."""
    n = len(angles)
    for k in range(n):
        a, b = angles[k], angles[(k + 1) % n]
        while b >= a:
            b -= 360
        pts = [spot(o, rx, ry, a + (b - a) * j / 120) for j in range(121)]
        free = []
        for p in pts:
            if all(abs(p[0] - q[0]) > w + gap or abs(p[1] - q[1]) > h + gap for q, (w, h) in ((spot(o, rx, ry, a), boxes[k]), (spot(o, rx, ry, b), boxes[(k + 1) % n]))):
                free.append(p)
        c.path(free[:-3], color=hue, width=width)
        c.arrow(free[-5], free[-1], color=hue, width=width)


def wheel(c, o, rx, ry, stations, first=90, w=2.7, h=1.06, metal="Rh", mark=None, hue=METAL, small="small", dash=()):
    """The stations with the arrows between them. mark is the station with a tinted field. Gives the places."""
    n = len(stations)
    angles = [first - 360 * k / n for k in range(n)]
    ring(c, o, rx, ry, angles, [(w / 2, h / 2)] * n, hue=hue)
    at = [spot(o, rx, ry, a) for a in angles]
    for k, (p, s) in enumerate(zip(at, stations, strict=True)):
        station(c, p, s, w, h, metal, fill=tint(GIFT, 0.86) if mark == k else "white", hue=hue, small=small, dash="dashed" if k in dash else "solid")
    return at


def partner(c, o, rx, ry, angle, words, leaves=False, out=0.95, turn=13, hue=None, gap=0.3, math_=True):
    """Something that comes in at this angle of the ring, or leaves there. words is a formula."""
    hue = hue or (HYDROGEN if words == "H2" else GIFT)
    q = spot(o, rx + 0.05, ry + 0.05, angle)
    p = spot(o, rx + out, ry + out, angle + (-turn if leaves else turn))
    d = math.dist(p, q)
    u = ((p[0] - q[0]) / d, (p[1] - q[1]) / d)
    tip = (p[0] + gap * u[0], p[1] + gap * u[1])
    if leaves:
        curl(c, q, p, 0.12 * d, hue, width=1.6)
    else:
        curl(c, p, q, 0.12 * d, hue, width=1.6)
    say(c, *tip, ce(words) if math_ else words, color=hue)
    return tip


# --- a complex as a flat drawing

WAYS = {"up": (0, 1), "down": (0, -1), "ne": (0.92, 0.42), "nw": (-0.92, 0.42), "se": (0.92, -0.42), "sw": (-0.92, -0.42),
        "east": (1, 0), "west": (-1, 0), "north": (0, 1), "south": (0, -1)}


def seat(c, p, kind, r=0.27, size="small"):
    """A neighbour of the metal as a ball with its sign, or an empty place as a square."""
    if kind == "":
        c.path([(p[0] - 0.9 * r, p[1] - 0.9 * r), (p[0] + 0.9 * r, p[1] - 0.9 * r), (p[0] + 0.9 * r, p[1] + 0.9 * r), (p[0] - 0.9 * r, p[1] + 0.9 * r)],
               color=EMPTY, width=1.6, closed=True, fill=tint(EMPTY, 0.9), dash="dashed")
        return
    c.circle(p, r, fill=tint(HUE[kind], 0.75), color=HUE[kind], width=1.3)
    say(c, p[0], p[1], kind, size=size)


def flat(c, o, metal, around, far=0.95, r=0.27, size="small", joined=()):
    """A metal with its neighbours. around is {way: kind}. An empty place has no line. joined are pairs of ways with a line between them."""
    put = {w: (o[0] + far * WAYS[w][0], o[1] + far * WAYS[w][1]) for w in around}
    for w, kind in around.items():
        if kind:
            c.segment(o, put[w], color=EDGE, width=2.0)
    for a, b in joined:
        c.segment(put[a], put[b], color=GIFT, width=2.0)
    for w, kind in sorted(around.items(), key=lambda t: -WAYS[t[0]][1]):
        seat(c, put[w], kind, r, size)
    c.circle(o, 1.15 * r, fill=DISC, color=EDGE, width=1.4)
    say(c, o[0], o[1], metal, size=size)
    return put


def count(group, around, charge=0):
    return group + sum(BRINGS[k] for k in around) - charge


def check():
    parts = {"RhClL2": ("Cl", "L", "L"), "RhH2ClL2": ("H", "H", "Cl", "L", "L"), "RhH2Cl(S)L2": ("H", "H", "Cl", "S", "L", "L"),
             "RhH(R)ClL2": ("H", "R", "Cl", "L", "L"), "RhClL3": ("Cl", "L", "L", "L")}
    ox = {1: "I", 3: "III"}
    for formula, n, number in (*HYDROGEN_WHEEL, DOOR):
        assert count(9, parts[formula]) == n, formula
        assert ox[sum(k in ("H", "Cl", "R") for k in parts[formula])] == number, formula
    assert abs(sum(v * v for v in WAYS["ne"]) - 1) < 0.03 and SHORE
    print("the wheels of I3: checked")


if __name__ == "__main__":
    check()
