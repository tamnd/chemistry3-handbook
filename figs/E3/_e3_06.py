"""Shared by the figures of E3, Chapter 6: the apple, the rooms of a cell, the enzyme with its mouth, its partners, the chains of gelatine, and the
model of the race between the speed of an enzyme and the loss of its shape."""

import random

from _e3_05 import (
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    MARK,
    MEASURED,
    NITRO,
    PROTEIN,
    RIGHT,
    SUGAR,
    WATER,
    WRONG,
    H,
    Plot,
    W,
    bent,
    brown,
    card,
    cross,
    draw,
    drop,
    figure,
    hexagon,
    hook,
    lines,
    math,
    np,
    page,
    ring,
    shade,
    sk,
    spot,
    tint,
    way,
    words,
)

PALE = "mutedtext"
FLESH = ("#FDF8E1", "#F6E9BE", "#E9CF92", "#D2A863", "#B07F42", "#875629", "#5C3517")      # a cut apple, from pale to brown, in steps of the grey scale
SKIN, LEAF, YELLOW, CORK, OXY = "#B91C1C", "#4D7C0F", "#D9A400", "#6B3F1D", "#0284C7"
GELATINE = "#BE123C"
GAS = 8.314
EA, ED, HALF60 = 50.0, 155.0, 85.6                        # kJ/mol, kJ/mol, minutes at 60 degrees: the last two are measured for a banana (unal2007)


# ------------------------------------------------------------------------------------------------------ the model
def speed(celsius, energy=EA, one=90.0):
    """The rate of a whole enzyme, 1 at the temperature `one`."""
    return np.exp(-energy * 1000 / GAS * (1 / (np.asarray(celsius, float) + 273.15) - 1 / (one + 273.15)))


def loss(celsius, energy=ED, half=HALF60, at=60.0):
    """The rate constant of the loss, in one over the unit of the half-life, which is given at one temperature."""
    return math.log(2) / half * np.exp(-energy * 1000 / GAS * (1 / (np.asarray(celsius, float) + 273.15) - 1 / (at + 273.15)))


def left(celsius, minutes):
    return np.exp(-loss(celsius) * minutes)


def best(minutes):
    """The top of the hill in degrees Celsius."""
    return 1 / (1 / 333.15 - GAS * math.log(EA / ED / minutes / (math.log(2) / HALF60)) / (ED * 1000)) - 273.15


def hill(celsius, minutes):
    """The activity at the end of a test, with its own top at 1."""
    top = best(minutes)
    return speed(celsius) * left(celsius, minutes) / (speed(top) * left(top, minutes))


# ----------------------------------------------------------------------------------------------------- the pictures
def _outline(x, y, r):
    pts = []
    for k in range(73):
        t = 2 * math.pi * k / 72 + math.pi / 2
        s = r * (1 - 0.20 * math.exp(-((k if k < 36 else 72 - k) / 6.0) ** 2) - 0.07 * math.exp(-((k - 36) / 5.0) ** 2))
        pts.append((x + 1.06 * s * math.cos(t), y + s * math.sin(t)))
    return pts


def apple(c, x, y, r=1.0, stem=True):
    """A whole apple with its middle at (x, y)."""
    c.polygon(_outline(x, y, r), fill=tint(SKIN, 0.35), color=SKIN, width=1.2)
    if stem:
        c.path([(x, y + 0.78 * r), (x + 0.04 * r, y + 1.0 * r), (x + 0.14 * r, y + 1.18 * r)], color=CORK, width=2.0)
        c.path([(x + 0.06 * r, y + 1.0 * r), (x + 0.3 * r, y + 1.22 * r), (x + 0.62 * r, y + 1.18 * r), (x + 0.36 * r, y + 1.0 * r), (x + 0.06 * r, y + 1.0 * r)], color=LEAF, fill=tint(LEAF, 0.5), width=0.8)


def half(c, x, y, r=1.0, step=0.0, stem=True, core=True):
    """The cut half of an apple. step is its brown on the grey scale."""
    c.polygon(_outline(x, y, r), fill=shade(step, FLESH), color=SKIN, width=2.0)
    if core:
        dark = shade(min(step + 1.2, 6), FLESH)
        c.polygon([(x + 0.36 * r * math.cos(t) * (1 - 0.25 * math.sin(t) ** 2), y + 0.36 * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fill=None, color=dark, width=1.0)
        for s in (-1, 1):
            c.polygon([(x + s * 0.13 * r + 0.055 * r * math.cos(t), y + 0.13 * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 20)], fill=CORK, color=CORK, width=0.6)
    if stem:
        c.path([(x, y + 0.78 * r), (x + 0.04 * r, y + 1.0 * r), (x + 0.14 * r, y + 1.16 * r)], color=CORK, width=2.0)


def slice_(c, x, y, w=1.7, step=0.0, h=0.62):
    """A thin slice of an apple that lies flat, seen a bit from above."""
    a = [(x + w / 2 * math.cos(t), y + h * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 40)]
    c.polygon([*a, (x + w / 2 - 0.12 * w, y + 0.1 * h), (x - w / 2 + 0.12 * w, y + 0.1 * h)], fill=shade(step, FLESH), color=None)
    c.path(a, color=SKIN, width=2.2)
    c.path([a[-1], (x + w / 2 - 0.12 * w, y + 0.1 * h), (x - w / 2 + 0.12 * w, y + 0.1 * h), a[0]], color=GREY, width=0.7)


def enzyme(c, x, y, r=0.22, turn=0.0, works=True, color=PROTEIN):
    """The enzyme: a disc with a mouth, open to the side `turn` in degrees. Without its shape it is a loose thread."""
    if works:
        a = np.radians(np.linspace(turn + 32, turn + 328, 40))
        c.polygon([(x, y), *[(x + r * math.cos(t), y + r * math.sin(t)) for t in a]], fill=tint(color, 0.45), color=color, width=1.1)
    else:
        q = random.Random(round(100 * (x + 7 * y)))
        f = [q.uniform(-0.4, 0.4) for _ in range(3)]
        c.path([(x - 1.5 * r + 3 * r * t / 40, y + r * 0.62 * math.sin(t / 40 * 9 + f[0]) + r * 0.3 * math.sin(t / 40 * 17 + f[1])) for t in range(41)], color=color, width=1.5)


def phenol(c, x, y, r=0.13):
    """A phenol: a ring in ochre with two small arms."""
    for a in (30, 90):
        t = math.radians(a)
        c.segment((x + r * math.cos(t), y + r * math.sin(t)), (x + 1.75 * r * math.cos(t), y + 1.75 * r * math.sin(t)), color=SUGAR, width=1.0)
    c.polygon([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], fill=tint(SUGAR, 0.6), color=SUGAR, width=1.0)


def quinone(c, x, y, r=0.13, dark=False):
    """The quinone in yellow, or a ring of the brown."""
    fill, edge = (CORK, "#3B2110") if dark else ("#FDE047", "#A16207")
    c.polygon([(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)], fill=fill, color=edge, width=1.0)


def oxygen(c, x, y, r=0.09, turn=20.0):
    a = math.radians(turn)
    for s in (-1, 1):
        c.circle((x + 0.8 * s * r * math.cos(a), y + 0.8 * s * r * math.sin(a)), r, fill=tint(OXY, 0.55), color=OXY, width=0.9)


def lemon(c, x, y, r=0.3):
    """A drop of lemon juice."""
    drop(c, x, y, r, YELLOW, "#FEF3C7")


def bowl_of(c, x, y, w=2.6, h=1.3, tilt=0.0, firm=True, fill="#FCE7F3", fruit=True, level=0.62):
    """A glass bowl, turned by tilt degrees. A firm jelly keeps its surface along the bowl, a liquid keeps it level."""
    a = math.radians(tilt)

    def turn(p):
        return (x + p[0] * math.cos(a) - p[1] * math.sin(a), y + p[0] * math.sin(a) + p[1] * math.cos(a))

    def side(t):
        return w * (0.26 + 0.24 * math.sqrt(t))

    wall = [(-side(t), h * t) for t in np.linspace(1, 0, 30)] + [(side(t), h * t) for t in np.linspace(0, 1, 30)]
    if firm:
        inner = [(-side(t), h * t) for t in np.linspace(level, 0, 20)] + [(side(t), h * t) for t in np.linspace(0, level, 20)]
        c.polygon([turn(p) for p in inner], fill=fill, color=None, layer=FILL)
        c.segment(turn(inner[0]), turn(inner[-1]), color=GELATINE, width=1.0)
    else:
        world = [turn(p) for p in wall]
        lo, hi = min(p[1] for p in world), max(p[1] for p in world)

        def below(z):
            out = []
            for p, q in zip(world, [*world[1:], world[0]], strict=True):
                if p[1] <= z:
                    out.append(p)
                if (p[1] - z) * (q[1] - z) < 0:
                    s = (z - p[1]) / (q[1] - p[1])
                    out.append((p[0] + s * (q[0] - p[0]), z))
            return out

        def area(pts):
            return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, [*pts[1:], pts[0]], strict=True))) / 2

        want = area([(-side(t), h * t) for t in np.linspace(level, 0, 20)] + [(side(t), h * t) for t in np.linspace(0, level, 20)])
        for _ in range(50):
            z = (lo + hi) / 2
            lo, hi = (z, hi) if area(below(z)) < want else (lo, z)
        wet = below(z)
        c.polygon(wet, fill=fill, color=None, layer=FILL)
        edge = [p for p in wet if abs(p[1] - z) < 1e-6]
        c.segment(min(edge), max(edge), color=GELATINE, width=1.0)
    c.path([turn(p) for p in wall], color=INK, width=1.4)
    if fruit:
        for u, v, g in ((-0.5, 0.16, 20), (0.12, 0.12, -10), (0.55, 0.22, 35)):
            p = turn((u * w / 2.6, v * h / 1.3 + 0.08))
            s = 0.17 * w / 2.6
            c.polygon([(p[0] + s * math.cos(math.radians(g + 90 * k + 45)), p[1] + s * math.sin(math.radians(g + 90 * k + 45))) for k in range(4)], fill="#FDE68A", color="#B45309", width=0.9)
    return turn


def strand(c, x, y, length, turn=0.0, wave=0.09, waves=None, color=GELATINE, width=1.4, phase=0.0):
    """A chain of gelatine with its middle at (x, y)."""
    a, n = math.radians(turn), waves or max(1, round(length / 0.55))
    pts = []
    for k in range(61):
        s = length * (k / 60 - 0.5)
        v = wave * math.sin(2 * math.pi * n * k / 60 + phase)
        pts.append((x + s * math.cos(a) - v * math.sin(a), y + s * math.sin(a) + v * math.cos(a)))
    c.path(pts, color=color, width=width)


def knot(c, x, y, length=0.8, turn=0.0, color=GELATINE):
    """A place where parts of three chains wind around each other."""
    a = math.radians(turn)
    c.polygon([(x + length * 0.55 * math.cos(t) * math.cos(a) - 0.19 * math.sin(t) * math.sin(a), y + length * 0.55 * math.cos(t) * math.sin(a) + 0.19 * math.sin(t) * math.cos(a))
               for t in np.linspace(0, 2 * math.pi, 40)], fill=tint(WATER, 0.7), color=None, layer=BACK)
    for k in range(3):
        strand(c, x, y, length, turn, 0.1, 2, color, 1.2, 2 * math.pi * k / 3)


def cell(c, x, y, w=2.4, h=2.0, torn=False, seed=1):
    """Two rooms of a plant cell: the large one with the phenols and small ones with the enzyme. (x, y) is the middle."""
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    q = random.Random(seed)
    if not torn:
        c.rounded_rect(x0, y0, x1, y1, 0.16, fill="#F7FBEF", color=LEAF, width=1.6, layer=FILL)
        c.rounded_rect(x0 + 0.14, y0 + 0.5, x1 - 0.14, y1 - 0.14, 0.2, fill=tint(WATER, 0.88), color=WATER, width=0.9, layer=FILL)
        for i in range(3):
            for j in range(2):
                phenol(c, x0 + w * (0.24 + 0.26 * i) + q.uniform(-0.06, 0.06), y0 + 0.5 + (h - 0.64) * (0.27 + 0.45 * j) + q.uniform(-0.05, 0.05), 0.12)
        for s in (0.28, 0.72):
            u = x0 + s * w
            c.polygon([(u + 0.3 * math.cos(t), y0 + 0.27 + 0.16 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 30)], fill="white", color=GREY, width=0.8)
            enzyme(c, u, y0 + 0.27, 0.12, 0)


__all__ = [
    "BACK",
    "COMPUTED",
    "CORK",
    "EA",
    "ED",
    "FILL",
    "FINE",
    "FLESH",
    "FULL",
    "GELATINE",
    "GREY",
    "INK",
    "LEAF",
    "MARK",
    "MEASURED",
    "NITRO",
    "OXY",
    "PALE",
    "PROTEIN",
    "RIGHT",
    "SKIN",
    "SUGAR",
    "WATER",
    "WRONG",
    "YELLOW",
    "H",
    "Plot",
    "W",
    "apple",
    "bent",
    "best",
    "bowl_of",
    "brown",
    "card",
    "cell",
    "cross",
    "draw",
    "drop",
    "enzyme",
    "figure",
    "half",
    "hexagon",
    "hill",
    "hook",
    "knot",
    "left",
    "lemon",
    "lines",
    "loss",
    "math",
    "np",
    "oxygen",
    "page",
    "phenol",
    "quinone",
    "random",
    "ring",
    "shade",
    "sk",
    "slice_",
    "speed",
    "spot",
    "strand",
    "tint",
    "way",
    "words",
]
