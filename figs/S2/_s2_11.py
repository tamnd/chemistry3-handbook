"""Shared by the figures of Chapter 11 of S2: the map with the way of the water, small pictures of its places, a dinosaur, the Earth and a
ball, things of a town, and people at work. One unit is one centimetre on the map, and as each docstring says for the rest."""

import math

import numpy as np

from _s2 import INK, PEOPLE, SKY, WATER, WATER_EDGE, Art, away, box, cloud, drop, oval, person, spline, the_sun, tube

HILL, HILL_EDGE = "#A9C98B", "#6E9450"
SNOW, SNOW_EDGE = "#FFFFFF", "#9AA9BC"
SEA, SEA_EDGE = "#5FA9D6", "#2F6F9F"
STEEL, STEEL_EDGE = "#C3CCD6", "#5E6977"
BRICK, ROOF = "#F2D8B0", "#C2562E"
ICE, ICE_EDGE = "#DDF1FA", "#6FA9C6"

# ---------------------------------------------------------------------------------------------- the map
SLOPE = [(0.05, 0.05), (0.05, 3.3), (0.9, 4.2), (1.7, 4.85), (2.4, 5.0), (3.1, 4.55), (4.0, 3.55), (5.2, 2.75), (6.8, 2.35), (8.3, 2.1), (9.0, 1.75), (9.2, 0.05)]
JAGS = [(3.2, 3.95), (2.85, 3.6), (2.4, 3.95), (1.9, 3.55), (1.45, 3.95), (1.0, 3.65)]
RIVER = [(3.05, 3.75), (3.6, 3.1), (4.6, 2.55), (4.35, 1.95), (5.0, 1.45), (6.6, 1.35), (8.0, 1.15), (9.2, 1.1)]
SHORE = [(8.55, 0.05), (8.8, 0.7), (8.75, 1.3), (9.05, 1.9), (9.3, 2.05)]
PLACES = {
    "sea": [(9.65 + 0.78 * (k % 5) + 0.3 * (k // 5 % 2), 1.6 - 0.42 * (k // 5)) for k in range(20)],
    "air": [(10.0 + 0.95 * (k % 3) + 0.4 * (k // 3 % 2), 4.75 - 0.75 * (k // 3)) for k in range(6)],
    "cloud": [(4.35, 6.25), (5.05, 6.6), (5.7, 6.2), (5.05, 5.95)],
    "hill": [(1.85, 4.25), (2.55, 4.4), (1.2, 4.0)],
    "river": [(4.72, 2.2), (5.55, 1.38), (7.0, 1.28)],
}


def ribbon(a, pts, w0, w1):
    """Water that runs along these points and gets wider, from the half width w0 to w1. Its banks have no loops in the bends."""
    p = np.asarray(spline(pts, closed=False, n=24), float)
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    w = np.linspace(w0, w1, len(p))[:, None]
    q = np.stack([-d[:, 1], d[:, 0]], axis=1)
    banks = []
    for k in (1, -1):
        e = p + k * w * q
        free = np.min(np.linalg.norm(e[:, None] - p[None], axis=2) / w.T, axis=1) > 0.985
        banks.append(e[free])
    a.shape([*banks[0], *banks[1][::-1]], WATER, None)
    for e in banks:
        a.stroke(e, WATER_EDGE, 1.1, soft=False)


def house(a, wall=BRICK, roof=ROOF):
    """A house, one unit wide and 1.2 high, on the line y = 0."""
    a.shape([(-0.42, 0), (0.42, 0), (0.42, 0.7), (-0.42, 0.7)], wall, INK, 1.0)
    a.shape([(-0.55, 0.68), (0.55, 0.68), (0, 1.2)], roof, INK, 1.0)
    a.shape([(-0.12, 0), (0.12, 0), (0.12, 0.38), (-0.12, 0.38)], "#8A5A34", INK, 0.8)


def land(c, height=7.9, town=True, sky=SKY):
    """The map: sky, Sun, cloud, hill with snow, river, town and sea, 13.4 cm wide and 7.9 cm high."""
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.4, height, 0.3), sky, None)
    the_sun(Art(c, (12.2, height - 1.15), 0.85))
    a.shape([(0.35, 0.05), (0.12, 0.13), (0.05, 0.35), *spline(SLOPE[1:-1], closed=False), *spline(SHORE, closed=False)[::-1]], HILL, HILL_EDGE, 1.1)
    ribbon(a, RIVER, 0.1, 0.52)
    a.shape([*spline(SHORE, closed=False), (13.4, 2.05), (13.4, 0.35), (13.32, 0.12), (13.1, 0.05)], SEA, None)
    a.stroke([(9.3, 2.05), (13.4, 2.05)], SEA_EDGE, 1.4)
    top = [q for q in spline(SLOPE[1:-1], closed=False) if 0.62 <= q[0] <= 3.72]
    a.shape([*top, *JAGS], SNOW, SNOW_EDGE, 1.1)
    if town:
        for x, y, s in ((6.5, 2.22, 0.75), (7.25, 2.08, 0.9), (8.0, 1.98, 0.7)):
            house(Art(c, (x, y), s))
    cloud(Art(c, (5.0, 5.6), 1.75))
    return a


def way(c, pts, color="#C2562E", width=4.0, dashed=False, head=0.24):
    """An arrow with a head along these points."""
    a = Art(c)
    p = np.asarray(spline(pts, closed=False, n=14) if len(pts) > 2 else [np.asarray(pts[0]) + t * (np.asarray(pts[1], float) - np.asarray(pts[0])) for t in np.linspace(0, 1, 40)], float)
    e, d = p[-1], p[-1] - p[-4]
    d = d / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    p = p[np.hypot(*(p - e).T) > head]
    if dashed:
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
        g = np.arange(0, s[-1], 0.03)
        q = np.stack([np.interp(g, s, p[:, 0]), np.interp(g, s, p[:, 1])], axis=1)
        for k in range(0, len(q) - 4, 13):
            a.stroke(q[k:k + 8], color, width, soft=False)
    else:
        a.stroke(p, color, width, soft=False)
    a.shape([e + 0.12 * d, e - 1.5 * head * d + 0.85 * head * n, e - 1.5 * head * d - 0.85 * head * n], color, color, 0.8)


def mark(c, p, words, color=INK, fill="#FFFFFF"):
    """A word on a small white sign with its middle at p."""
    a = Art(c, p)
    w = 0.2 + 0.125 * len(words)
    a.shape(box(-w, -0.29, w, 0.29, 0.14), fill, "#C9B99C", 1.0)
    a.word((0, -0.02), words, size="large", color=color)


def drops_at(c, counts, r=0.2, places=PLACES):
    """So many drops in each place. On the hill they are snow, and in the air they have only a dashed line, because nobody can see them."""
    a = Art(c)
    for name, n in counts.items():
        for x, y in places[name][:n]:
            if name == "hill":
                flake(Art(c, (x, y), 0.26))
            elif name == "air":
                q = [(x, y + 1.9 * r), (x + 0.75 * r, y + 0.3 * r), (x + 0.6 * r, y - 0.65 * r), (x, y - r), (x - 0.6 * r, y - 0.65 * r), (x - 0.75 * r, y + 0.3 * r), (x, y + 1.9 * r)]
                p = np.asarray(spline(q[:-1]))
                for k in range(0, len(p), 6):
                    a.stroke(p[k:k + 4], WATER_EDGE, 1.7, soft=False)
            else:
                drop(a, (x, y), r, fill="#CFEBF8" if name == "sea" else WATER, line="#1F557D")


def flake(a, color="#4F87B0"):
    """A star of snow with six arms, one unit from the middle to a tip."""
    for k in range(6):
        b = a.sub(turn=60 * k + 30)
        b.stroke([(0, 0), (0, 1)], color, 1.7)
        b.stroke([(-0.28, 0.9), (0, 0.58), (0.28, 0.9)], color, 1.4, soft=False)


# ---------------------------------------------------------------------------------------------- small pictures, 2.8 wide and 2.4 high
def waves(a, y0=1.1, w=1.35):
    """The sea up to the height y0."""
    x = np.linspace(-w, w, 60)
    a.shape([*np.stack([x, y0 + 0.07 * np.sin(6.5 * x)], axis=1), (w, 0.05), (-w, 0.05)], SEA, SEA_EDGE, 1.2)
    for u, v in ((-0.7, 0.75), (0.4, 0.6), (-0.2, 0.3)):
        a.stroke([(u - 0.25, v), (u - 0.1, v + 0.07), (u + 0.1, v - 0.05), (u + 0.25, v + 0.02)], "#CFEBF8", 1.6)


def scene(a, name):
    """One place on the way of the water: sea, up, cloud, rain, river, snow."""
    if name == "sea":
        waves(a, 1.2)
        a.shape([(-0.75, 1.3), (0.75, 1.3), (0.5, 0.95), (-0.5, 0.95)], "#E4483C", INK, 1.2)
        a.stroke([(0, 1.3), (0, 2.3)], INK, 1.8)
        a.shape([(0.06, 2.25), (0.06, 1.42), (0.72, 1.42)], "#FFFFFF", INK, 1.1)
    elif name == "up":
        waves(a, 0.8)
        the_sun(a.sub((0.95, 2.0), 0.42))
        for x in (-0.95, -0.3, 0.35):
            away(a, (x, 1.0), 1.05)
    elif name == "cloud":
        cloud(a.sub((0, 0.75), 1.25))
    elif name == "rain":
        cloud(a.sub((0, 1.25), 1.05), "#DCE3EA")
        for x, y in ((-0.7, 0.8), (-0.25, 0.35), (0.2, 0.85), (0.65, 0.4)):
            drop(a, (x, y), 0.12)
    elif name == "river":
        a.shape(box(-1.35, 0.05, 1.35, 1.75, 0.1), HILL, HILL_EDGE, 1.1)
        ribbon(a, [(-0.8, 1.75), (-0.3, 1.4), (0.35, 1.1), (0.1, 0.65), (0.0, 0.05)], 0.08, 0.36)
        a.shape([(-1.35, 0.05), (1.35, 0.05), (1.35, -0.4), (-1.35, -0.4)], "#FFFFFF", None)
        a.stroke([(-1.25, 1.75), (1.25, 1.75)], HILL_EDGE, 1.1)
        a.stroke([(-1.35, 0.05), (1.35, 0.05)], HILL_EDGE, 1.1)
    elif name == "snow":
        a.shape(spline([(-1.35, 0.05), (-0.95, 0.9), (-0.2, 1.95), (0.25, 2.0), (0.9, 1.0), (1.35, 0.05), (0, 0.0)]), HILL, HILL_EDGE, 1.1)
        a.shape(spline([(-0.72, 1.24), (-0.2, 1.95), (0.25, 2.0), (0.76, 1.24), (0.4, 1.4), (0.1, 1.1), (-0.25, 1.4), (-0.45, 1.15)]), SNOW, SNOW_EDGE, 1.1)


def can(a, wet=True):
    """A closed drink can, 1.2 wide and 2.1 high, with drops on it when it is wet."""
    a.shape(box(-0.6, 0.0, 0.6, 2.0, 0.2), "#E4483C", INK, 1.2)
    a.shape(box(-0.6, 0.55, 0.6, 1.35, 0.02), "#F4C95A", INK, 0.9)
    a.shape(oval((0, 1.97), 0.52, 0.12), STEEL, INK, 1.0)
    if wet:
        for x, y in ((-0.4, 1.6), (0.05, 1.55), (0.42, 1.68), (-0.2, 1.15), (0.3, 1.05), (-0.42, 0.75), (0.1, 0.7), (0.43, 0.42), (-0.15, 0.3)):
            drop(a, (x, y), 0.085)


def ice(a, w=0.75, h=1.1):
    """A block of ice on the line y = 0."""
    a.shape(spline([(-w, 0.05), (-w, h * 0.9), (-0.85 * w, h), (0.85 * w, h), (w, h * 0.9), (w, 0.05), (0, 0)]), ICE, ICE_EDGE, 1.4)
    a.stroke([(-0.65 * w, 0.8 * h), (-0.2 * w, 0.86 * h)], "#FFFFFF", 2.6)
    a.stroke([(0.2 * w, 0.3 * h), (0.45 * w, 0.55 * h), (0.3 * w, 0.7 * h)], ICE_EDGE, 1.0)


def cup(a, level=0.7, fill=WATER, edge=WATER_EDGE):
    """A clear cup, 1.3 wide and 1.6 high, full up to a part `level` of its height."""
    def x(y):
        return 0.5 + 0.15 * y / 1.6
    y = 0.08 + 1.4 * level
    a.shape([(-x(0) + 0.04, 0.06), (x(0) - 0.04, 0.06), (x(y) - 0.04, y), (-x(y) + 0.04, y)], fill, edge, 1.0)
    a.stroke([(-x(1.6), 1.6), (-x(0), 0), (x(0), 0), (x(1.6), 1.6)], "#6E7C8C", 1.8, soft=False)


# ---------------------------------------------------------------------------------------------- the dinosaur, the Earth, the balls
def dino(a, fill="#7FAE6C", line="#3F6B38"):
    """A dinosaur with a long neck that bends down to drink. Its feet stand on y = 0, its mouth is at (4.55, -0.15)."""
    far = [tube([(-1.0, 1.7), (-0.8, 0.0)], 0.8, 0.62), tube([(1.35, 1.7), (1.5, 0.0)], 0.75, 0.6)]
    near = [tube([(-1.6, 1.8), (-1.75, 0.0)], 0.95, 0.72), tube([(0.65, 1.8), (0.6, 0.0)], 0.9, 0.7),
            spline([(-2.2, 1.5), (-1.9, 2.8), (-0.7, 3.5), (0.7, 3.4), (1.75, 2.7), (1.6, 1.7), (0.4, 1.15), (-1.2, 1.1)]),
            tube([(1.2, 2.6), (2.3, 3.1), (3.3, 2.5), (3.75, 1.4), (4.0, 0.55)], 1.2, 0.55), tube([(-1.8, 2.3), (-3.1, 1.9), (-4.2, 1.0), (-5.2, 0.75)], 1.2, 0.12),
            spline([(3.72, 0.75), (4.15, 0.85), (4.5, 0.45), (4.72, 0.02), (4.5, -0.16), (4.15, 0.05), (3.8, 0.35)])]
    for parts, colour in ((far, "#6A9759"), (near, fill)):
        for p in parts:
            a.shape(p, colour, line, 2.6)
        for p in parts:
            a.shape(p, colour, None)
    for x, y, r in ((-1.2, 2.8, 0.22), (-0.4, 3.05, 0.17), (0.35, 2.75, 0.24), (-0.6, 2.35, 0.14), (1.1, 2.75, 0.14), (-2.4, 2.2, 0.14)):
        a.shape(oval((x, y), r, 0.75 * r), "#5E8F4E", None)
    a.dot((4.2, 0.55), 0.09, INK)
    a.stroke([(4.36, 0.03), (4.52, 0.08), (4.64, 0.06)], line, 1.2)
    for x in (-1.75, 0.6):
        for k in (-0.2, 0.0, 0.2):
            a.dot((x + k, 0.1), 0.07, "#EFE6CE")


AFRICA = [(35, -6), (37, 10), (33, 12), (31, 20), (32, 30), (30, 33), (22, 37), (12, 43), (11, 51), (2, 46), (-6, 39), (-15, 41), (-25, 35), (-34, 26), (-34, 18), (-22, 14), (-9, 13), (-1, 9), (4, 9), (6, 1), (5, -8), (12, -17), (21, -17), (29, -11)]
EUROPE = [(36, -6), (43, -9), (48, -4), (53, 6), (57, 9), (59, 5), (66, 12), (71, 26), (68, 40), (72, 60), (72, 78), (55, 80), (42, 78), (25, 70), (22, 60), (13, 46), (28, 35), (36, 36), (37, 28), (41, 28), (37, 23), (45, 14), (40, 18), (38, 16), (44, 9), (41, 1)]
ISLE = [(-13, 49), (-16, 44), (-25, 45), (-24, 48)]


def globe(a):
    """The Earth from space, one unit from the middle to the edge: Africa, Europe and a part of Asia."""
    a.shape(oval((0, 0), 1.0, 1.0, n=90), SEA, SEA_EDGE, 1.5)
    la, lo = math.radians(12), math.radians(22)

    def put(pts):
        out = []
        for u, v in np.radians(np.asarray(pts, float)):
            x = math.cos(u) * math.sin(v - lo)
            y = math.cos(la) * math.sin(u) - math.sin(la) * math.cos(u) * math.cos(v - lo)
            out.append((x, y))
        return out

    for pts, colour in ((EUROPE, "#9CBF7A"), (AFRICA, "#C9B56B"), (ISLE, "#9CBF7A")):
        a.shape(spline(put(pts), n=3), colour, "#6E7F45", 0.9)
    ring = [(-72, v) for v in range(-68, 113, 8)]
    p = np.asarray(put(ring))
    t = np.radians(np.linspace(-62, -118, 24))
    a.shape([*p, *np.stack([0.99 * np.cos(t), 0.99 * np.sin(t)], axis=1)], "#FFFFFF", "#A9B7C6", 0.8)
    a.stroke([(0.92 * math.cos(s), 0.92 * math.sin(s)) for s in np.radians(np.linspace(110, 160, 14))], "#CFEBF8", 2.2)


def football(a):
    """A football, one unit from the middle to the edge."""
    a.shape(oval((0, 0), 1.0, 1.0, n=90), "#FFFFFF", INK, 1.6)
    t = np.radians(90 + 72 * np.arange(5))
    p = 0.34 * np.stack([np.cos(t), np.sin(t)], axis=1)
    a.shape(p, INK, INK, 1.0)
    for k in range(5):
        u, m = t[k], t[k] + math.radians(36)
        q = 0.66 * np.array([math.cos(u), math.sin(u)])
        a.stroke([p[k], q], INK, 1.5)
        e = [0.8 * np.array([math.cos(m + s), math.sin(m + s)]) for s in (-0.17, 0.17)]
        a.stroke([q, e[0]], INK, 1.5)
        b = [0.8 * np.array([math.cos(u - math.radians(36) + s), math.sin(u - math.radians(36) + s)]) for s in (-0.17, 0.17)]
        a.stroke([q, b[1]], INK, 1.5)
        r = [0.985 * np.array([math.cos(m + s), math.sin(m + s)]) for s in np.linspace(0.27, -0.27, 7)]
        a.shape([e[0], e[1], *r], INK, INK, 1.0)


def cherry(a):
    """A cherry with its stalk, one unit from the middle to the edge."""
    a.stroke([(0, 0.8), (0.15, 2.0), (0.7, 3.2)], "#6E8B3D", 2.0)
    a.shape(oval((0, 0), 1.0, 0.97), "#C22B35", "#7A1520", 1.1)
    a.stroke([(-0.6, 0.25), (-0.35, 0.6)], "#F3B8B4", 1.6)


# ---------------------------------------------------------------------------------------------- the town
def tap(a):
    """A tap over a sink with a glass under it: 3 wide and 3.3 high."""
    a.shape(tube([(-1.2, 2.55), (-0.2, 2.6), (0.1, 2.5), (0.12, 2.1)], 0.32), STEEL, STEEL_EDGE, 1.2)
    a.shape(box(-0.95, 2.68, -0.45, 3.0, 0.08), STEEL, STEEL_EDGE, 1.2)
    a.stroke([(-1.15, 3.08), (-0.25, 3.08)], STEEL_EDGE, 3.4)
    a.stroke([(0.12, 2.0), (0.12, 1.15)], WATER_EDGE, 3.0)


def sink(a):
    """A sink with its drain, 2.8 wide, on the line y = 0; the drain is a pipe that goes down from (0, 0)."""
    a.shape(tube([(0.0, 0.2), (0.0, -0.7)], 0.32), STEEL, STEEL_EDGE, 1.1)
    a.shape(spline([(-1.4, 1.0), (-1.25, 0.3), (-0.6, 0.02), (0.6, 0.02), (1.25, 0.3), (1.4, 1.0)], closed=False), "#FFFFFF", STEEL_EDGE, 1.3)
    a.shape(box(-1.55, 0.92, 1.55, 1.12, 0.08), "#FFFFFF", STEEL_EDGE, 1.3)


def works(a, dirty):
    """A round tank of the water works, 3 wide and 1.8 high, that somebody cleans water in. `dirty` is the colour on its left side."""
    a.shape(box(-1.5, 0.0, 1.5, 1.35, 0.06), "#E3E5E8", STEEL_EDGE, 1.3)
    a.shape(oval((0, 1.35), 1.5, 0.36), "#F4F5F7", STEEL_EDGE, 1.3)
    a.shape(oval((0, 1.33), 1.32, 0.28), WATER, WATER_EDGE, 1.0)
    p = np.asarray(oval((0, 1.33), 1.32, 0.28))
    a.shape([q for q in p if q[0] <= 0.02], dirty, None)
    a.stroke([(0, 1.05), (0, 1.6)], STEEL_EDGE, 2.2)


def pipe(c, pts, color=STEEL, width=0.3):
    """A pipe along these points."""
    Art(c).shape(tube(pts, width, soft=False), color, STEEL_EDGE, 1.1)


PEOPLE["worker"] = dict(skin="#8A5A3C", hair="#23202A", top="#F08A24", legs="#4A5568", shoe="#3A2F28", s=1.25)
PEOPLE["tester"] = dict(skin="#F0C9A4", hair="#7A4B22", top="#3E9B5B", legs="#4A5568", shoe="#3A2F28", s=1.25)
PEOPLE["mother"] = dict(skin="#9B6A45", hair="#23202A", top="#8E5AA8", legs="#5A3F78", shoe="#6B4A2C", s=1.3)
PEOPLE["father"] = dict(skin="#8A5A3C", hair="#23202A", top="#3E8E8A", legs="#6B5A44", shoe="#4A3B30", s=1.35)
PEOPLE["girl"] = dict(skin="#9B6A45", hair="#23202A", top="#F0B83C", legs="#3D66A8", shoe="#6B4A2C", s=1.0)
FOLK = {"worker": "helmet", "tester": "helmet", "mother": "scarf", "father": "short", "girl": "buns"}


def folk(c, who, at, s=0.5, **more):
    """A person of the town or of the well. The face is that of person() without glasses."""
    keep = dict(PEOPLE[who])
    a = person(c, who, at, s, **more)
    hair, kind = keep["hair"], FOLK[who]
    top = [(-1.08, 5.05), (-1.12, 5.6), (-0.7, 6.15), (0, 6.32), (0.7, 6.15), (1.12, 5.6), (1.08, 5.05)]
    if kind == "helmet":
        a.shape([*spline([(-1.1, 5.72), (-0.9, 6.3), (0, 6.62), (0.9, 6.3), (1.1, 5.72)], closed=False)], "#FFD447", INK, 1.2)
        a.shape(box(-1.32, 5.6, 1.32, 5.82, 0.08), "#FFD447", INK, 1.2)
    elif kind == "scarf":
        a.shape(spline([*top, (0.85, 5.6), (0.3, 5.75), (-0.3, 5.75), (-0.85, 5.6)]), "#F0B83C", "#8A6A1E", 1.2)
        for x in (-0.6, 0.0, 0.6):
            a.dot((x, 5.98), 0.08, "#C2562E")
    else:
        if kind == "buns":
            for x in (-0.95, 0.95):
                a.dot((x, 6.1), 0.36, hair, hair, 1.0)
        a.shape(spline([*top, (0.88, 5.55), (0.3, 5.7), (-0.3, 5.7), (-0.88, 5.55)]), hair, hair, 1.0)
    return a


def pump(a):
    """A hand pump on the lid of a well. The lid is 4 wide on the line y = 0, the mouth of the pump is at (1.05, 1.95)."""
    a.shape(spline([(-2.0, 0.0), (-1.9, 0.32), (-1.3, 0.42), (1.3, 0.42), (1.9, 0.32), (2.0, 0.0), (0, -0.08)]), "#C9C3BA", "#7C766C", 1.4)
    a.shape(box(-0.28, 0.4, 0.28, 2.6, 0.06), "#3F78B5", "#23466E", 1.3)
    a.shape(tube([(0.15, 2.15), (0.8, 2.2), (1.02, 2.0)], 0.32), "#3F78B5", "#23466E", 1.3)
    a.shape(box(-0.36, 2.55, 0.36, 2.85, 0.06), "#2F5E92", "#23466E", 1.3)
    a.shape(tube([(0.0, 2.8), (-1.0, 3.05), (-2.1, 2.75)], 0.17), "#3A3F47", INK, 1.0)


def bucket(a, colour="#E9B44C", lid=False):
    """A bucket, 1.2 wide and 1.1 high, on the line y = 0; its handle goes up to (0, 1.75)."""
    a.stroke([(-0.56, 1.0), (-0.35, 1.6), (0, 1.75), (0.35, 1.6), (0.56, 1.0)], "#5E6977", 2.0)
    a.shape([(-0.44, 0.0), (0.44, 0.0), (0.6, 1.05), (-0.6, 1.05)], colour, INK, 1.2)
    a.shape(oval((0, 1.05), 0.6, 0.14), "#F6E3B4" if lid else WATER, INK, 1.0)


def bin_(a, colour="#5F6B78"):
    """A bin with an open lid, 2 wide and 2.5 high."""
    a.shape(tube([(-0.95, 2.05), (0.75, 2.85)], 0.2), "#7C8896", INK, 1.2)
    a.shape([(-0.78, 0.0), (0.78, 0.0), (0.98, 2.0), (-0.98, 2.0)], colour, INK, 1.3)
    for x in (-0.45, 0.0, 0.45):
        a.stroke([(x, 0.25), (1.14 * x, 1.72)], "#8D99A6", 1.6)
    a.shape(box(-1.08, 1.86, 1.08, 2.1, 0.06), "#7C8896", INK, 1.2)


def crate(a, w=2.4):
    """An open crate of the place that collects things, 2 w wide and 1 high."""
    a.shape(box(-w, 0.0, w, 1.0, 0.06), "#3E9B5B", "#1F5A33", 1.4)
    a.shape(box(-0.92 * w, 0.6, 0.92 * w, 0.82, 0.04), "#2F7C47", None)


def paint(a):
    """A pot of paint with a red run on its side, 1.5 wide and 1.5 high."""
    a.stroke([(-0.7, 1.1), (-0.5, 1.75), (0, 1.95), (0.5, 1.75), (0.7, 1.1)], STEEL_EDGE, 1.6)
    a.shape(box(-0.7, 0.0, 0.7, 1.25, 0.08), STEEL, STEEL_EDGE, 1.3)
    a.shape(oval((0, 1.25), 0.7, 0.18), "#D8392F", "#7A1520", 1.1)
    a.shape(spline([(-0.35, 1.12), (0.3, 1.1), (0.24, 0.55), (0.1, 0.42), (0.0, 0.7), (-0.12, 0.8), (-0.22, 0.45)]), "#D8392F", None)


def battery(a):
    """A battery, 0.7 wide and 1.5 high."""
    a.shape(box(-0.15, 1.3, 0.15, 1.5, 0.04), STEEL, INK, 1.0)
    a.shape(box(-0.36, 0.0, 0.36, 1.34, 0.08), "#3A3F47", INK, 1.2)
    a.shape(box(-0.36, 0.9, 0.36, 1.34, 0.08), "#E9A23B", INK, 1.2)
    a.stroke([(-0.12, 0.5), (0.12, 0.5)], "#FFFFFF", 1.8)
    a.stroke([(0, 0.38), (0, 0.62)], "#FFFFFF", 1.8)


def pills(a):
    """A strip of old medicine: ten pills behind foil, 1.6 wide and 0.9 high."""
    a.shape(box(-0.8, 0.0, 0.8, 0.9, 0.1), "#DDE3EA", STEEL_EDGE, 1.2)
    for k in range(10):
        a.dot((-0.58 + 0.29 * (k % 5), 0.27 + 0.36 * (k // 5)), 0.105, "#FFFFFF" if k not in (3, 8) else "#B8C1CB", STEEL_EDGE, 1.0)


def oil_box(a):
    """A closed box with cold old oil in it, 1.5 wide and 1.1 high."""
    a.shape(box(-0.68, 0.0, 0.68, 0.9, 0.1), "#E8C25A", "#8A6A1E", 1.3)
    a.shape(box(-0.62, 0.62, 0.62, 0.86, 0.05), "#F6EBC8", None)
    a.shape(box(-0.78, 0.84, 0.78, 1.08, 0.06), "#D8392F", "#7A1520", 1.2)


def wipe(a):
    """A crumpled wet wipe, 1.4 wide and 0.9 high."""
    a.shape(spline([(-0.7, 0.05), (-0.62, 0.45), (-0.3, 0.4), (-0.22, 0.85), (0.12, 0.6), (0.42, 0.88), (0.5, 0.45), (0.72, 0.3), (0.66, 0.02), (0, -0.04)]), "#F2F6FA", "#7E93A6", 1.3)
    a.stroke([(-0.4, 0.2), (-0.1, 0.45), (0.05, 0.2)], "#7E93A6", 1.0)
    a.stroke([(0.2, 0.55), (0.32, 0.25), (0.5, 0.2)], "#7E93A6", 1.0)


# ---------------------------------------------------------------------------------------------- the game
ICON = {"sea": "sea", "air": None, "cloud": "cloud", "hill": "snow", "river": "river"}


def sheet(c, p, w, h, name, icon=True):
    """A sheet of paper with the name of a place on its foot and a small picture beside the name. p is its middle."""
    a = Art(c, p)
    a.shape([(-w / 2 + 0.07, -h / 2 - 0.07), (w / 2 + 0.07, -h / 2 - 0.07), (w / 2 + 0.07, h / 2 - 0.07), (-w / 2 + 0.07, h / 2 - 0.07)], "#CDB48C", None)
    tint = {"sea": "#CFE6F3", "air": "#F2F9FD", "cloud": "#E9EDF1", "hill": "#E5F0DA", "river": "#DDF0F8"}[name]
    a.shape([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], tint, "#8C96A3", 1.2)
    a.word((0, -h / 2 + 0.33), name)
    return a


def play_card(a, words, w=1.0, h=1.5):
    """A card with one word, 2 w wide and h high, its middle at (0, 0)."""
    a.shape(box(-w, -h / 2, w, h / 2, 0.15), "#FFFFFF", INK, 1.3)
    if words:
        a.word((0, -0.02), words)
    else:
        a.shape(box(-w + 0.15, -h / 2 + 0.15, w - 0.15, h / 2 - 0.15, 0.08), "#8FB2DE", "#3D66A8", 1.1)


__all__ = [n for n in dir() if not n.startswith("__")]
