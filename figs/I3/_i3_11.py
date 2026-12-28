"""Shared by the figures of I3, Chapter 11: the stations of the wheel of rhodium with their parts, flat drawings with an acetyl group, a loop of bent arrows,
and the barriers of the chapter with their constants.

    around(c, (3.0, 3.0), "Rh", STATION[3])      # a station as a flat drawing
    f = road(c, (2.0, 5.0), (6.0, 7.0), 0.6)      # a bent arrow; f(0.4) is a place on it
    touch(c, f(0.4), (3.0, 8.0), "H2O")           # something that comes in there

Run the file to check it.
"""

import math

from _i3 import CARBON, DISC, EDGE, EMPTY, GIFT, HYDROGEN, METAL, OXYGEN, SHORE, ce, curl, say
from _i3_07 import IODINE, rate
from chb.figlib import tint

RT_ROOM, HOT = 8.314462618e-3 * 298.15, 458.15
METHYL, CARBONYL, WATER = "#B45309", "#0F6868", "#0E7490"
SQUARE, ADDED, MOVED, FULL_ = "[Rh(CO)2I2]^-", "[CH3Rh(CO)2I3]^-", "[(CH3CO)Rh(CO)I3]^-", "[(CH3CO)Rh(CO)2I3]^-"
RHODIUM = ((SQUARE, 16, "I"), (ADDED, 18, "III"), (MOVED, 16, "III"), (FULL_, 18, "III"))
# the neighbours of each station on the places of a flat drawing; "" is an empty place, "Ac" an acetyl group
STATION = ({"nw": "CO", "ne": "CO", "sw": "I", "se": "I"}, {"up": "CH3", "down": "I", "nw": "CO", "ne": "CO", "sw": "I", "se": "I"},
           {"up": "Ac", "down": "", "nw": "I", "ne": "CO", "sw": "I", "se": "I"}, {"up": "Ac", "down": "CO", "nw": "I", "ne": "CO", "sw": "I", "se": "I"})
BRINGS = {"CO": 2, "I": 1, "CH3": 1, "Ac": 1, "": 0, "L": 2, "H": 1}
CHARGED = ("I", "CH3", "Ac", "H")
HUES = {"CO": CARBONYL, "I": IODINE, "CH3": METHYL, "Ac": METHYL, "": EMPTY}
WAYS = {"up": (0, 1), "down": (0, -1), "ne": (0.92, 0.42), "nw": (-0.92, 0.42), "se": (0.92, -0.42), "sw": (-0.92, -0.42)}
# heat in kJ/mol and disorder in J/(K mol), from the thesis of 1997; the last row but two in the order of the text
BARRIERS = (("whole reaction, first group", 63.6, -116), ("whole reaction, second group", 56.8, -135), ("addition, in methanol", 60, -120),
            ("addition, in dichloromethane", 53, -150), ("addition, in iodomethane", 50, -165))
IRIDIUM = (53.9, -112)                                                  # the addition to iridium in dichloromethane


def height(dh, ds, t):
    return dh - t * ds / 1000


def ball(c, p, kind, r=0.3, size="small", hue=None):
    """A neighbour with its sign, or an empty place."""
    if kind == "":
        c.path([(p[0] - 0.9 * r, p[1] - 0.9 * r), (p[0] + 0.9 * r, p[1] - 0.9 * r), (p[0] + 0.9 * r, p[1] + 0.9 * r), (p[0] - 0.9 * r, p[1] + 0.9 * r)],
               color=EMPTY, width=1.6, closed=True, fill=tint(EMPTY, 0.9), dash="dashed")
        return
    hue = hue or HUES.get(kind, METAL)
    r = 1.18 * r if kind == "CH3" else r
    c.circle(p, r, fill=tint(hue, 0.78), color=hue, width=1.3)
    say(c, p[0], p[1], ce(kind) if len(kind) > 1 else kind, size=size)


def acetyl(c, o, p, r=0.3, size="small", long=0.78):
    """An acetyl group: the carbon atom at p, bound to the metal at o, with its oxygen atom and its methyl group."""
    d = math.dist(o, p)
    a = math.atan2((p[1] - o[1]) / d, (p[0] - o[0]) / d)
    for s, kind, hue in ((-1, "CH3", METHYL), (1, "O", OXYGEN)):
        q = (p[0] + long * math.cos(a + s * math.radians(62)), p[1] + long * math.sin(a + s * math.radians(62)))
        if kind == "O":
            n = (-math.sin(a + math.radians(62)) * 0.05, math.cos(a + math.radians(62)) * 0.05)
            for k in (-1, 1):
                c.segment((p[0] + k * n[0], p[1] + k * n[1]), (q[0] + k * n[0], q[1] + k * n[1]), color=EDGE, width=1.5)
        else:
            c.segment(p, q, color=METHYL, width=3.0)
        c.circle(q, 1.18 * r if kind == "CH3" else r, fill=tint(hue, 0.78), color=hue, width=1.3)
        say(c, *q, ce(kind) if len(kind) > 1 else kind, size=size)
    c.circle(p, r, fill=tint(CARBONYL, 0.78), color=CARBONYL, width=1.3)
    say(c, *p, "C", size=size)


def around(c, o, metal, near, far=1.1, r=0.3, size="small"):
    """A complex as a flat drawing, with the acetyl group drawn open."""
    put = {w: (o[0] + far * WAYS[w][0], o[1] + far * WAYS[w][1]) for w in near}
    for w, kind in near.items():
        if kind:
            c.segment(o, put[w], color=EDGE, width=2.0)
    for w, kind in sorted(near.items(), key=lambda t: -WAYS[t[0]][1]):
        if kind == "Ac":
            acetyl(c, o, put[w], r, size, 0.78 * far / 1.1)
        else:
            ball(c, put[w], kind, r, size)
    c.circle(o, 1.15 * r, fill=DISC, color=EDGE, width=1.4)
    say(c, *o, metal, size=size)
    return put


def road(c, p, q, bulge=0.5, hue=METAL, width=2.0, n=60, dash="solid"):
    """A bent arrow from p to q. Gives the function of its places, from 0 to 1."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    top = ((p[0] + q[0]) / 2 - 2 * bulge * u[1], (p[1] + q[1]) / 2 + 2 * bulge * u[0])

    def f(t):
        return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * m + t * t * b for a, m, b in zip(p, top, q, strict=True))
    pts = [f(k / n) for k in range(n + 1)]
    c.path(pts[:-3], color=hue, width=width, dash=dash)
    c.arrow(pts[-5], pts[-1], color=hue, width=width)
    return f


def touch(c, q, p, words, leaves=False, hue=GIFT, bend=0.15, gap=0.35, math_=True, side="center"):
    """Something that comes from p to the place q of an arrow, or leaves from q to p. Its name stands at p."""
    d = math.dist(p, q)
    e = (p[0] + gap * (q[0] - p[0]) / d, p[1] + gap * (q[1] - p[1]) / d)
    curl(c, *((q, e) if leaves else (e, q)), bend * d, hue, width=1.6)
    say(c, *p, ce(words) if math_ else words, color=hue, pos=side)


def total(near, charge=1, group=9):
    return group + sum(BRINGS[k] for k in near.values()) + charge


def check():
    for (name, n, ox), near in zip(RHODIUM, STATION, strict=True):
        assert total(near) == n, name
        assert {1: "I", 3: "III"}[sum(k in CHARGED for k in near.values()) - 1] == ox, name
    ks = [rate(dh, ds, HOT) for _, dh, ds in BARRIERS]
    assert [float(f"{k:.2g}") for k in ks] == [0.47, 0.28, 0.74, 0.13, 0.046], ks
    assert [round(height(dh, ds, HOT), 1) for _, dh, ds in BARRIERS] == [116.7, 118.7, 115.0, 121.7, 125.6]
    assert [round(height(dh, ds, 298.15), 1) for dh, ds in ((53, -150), IRIDIUM)] == [97.7, 87.3]
    assert SHORE and CARBON and HYDROGEN
    print("the numbers of Chapter 11: checked")


if __name__ == "__main__":
    check()
