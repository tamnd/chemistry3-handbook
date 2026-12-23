"""For Chapter 2 of S1: the house that is cut open, with 28 things of nine materials. The list THINGS is the only place where
they stand. The moving figure find-the-material has the same outlines, written by /figs/S1/_s1_02.py outlines()."""

import json
from collections import Counter

import numpy as np
from _s1 import INK, MATERIALS, Art, box, dense, oval, pot, spline, teddy, thing, tube

W, H = 13.46, 9.14                                          # centimetres: 5.3 by 3.6 inches
LOW, UP = 0.45, 4.25                                        # the two floors
NINE = ("wood", "metal", "plastic", "glass", "pottery", "paper", "cloth", "rubber", "stone")


def bed(a, m):
    for x in (-1.75, 1.55):
        a.made(box(x, 0, x + 0.2, 1.75 if x < 0 else 1.1, 0.05), m, 90)
    a.made(box(-1.6, 0.4, 1.6, 0.8, 0.05), m, 0, seed=3)


def sofa(a, m):
    a.made(spline([(-1.45, 0.7), (-1.5, 1.6), (-1.2, 1.85), (0, 1.8), (1.2, 1.85), (1.5, 1.6), (1.45, 0.7)]), m)
    a.made(box(-1.5, 0.12, 1.5, 0.85, 0.15), m, seed=2)
    for x in (-1.85, 1.35):
        a.made(box(x, 0.1, x + 0.5, 1.25, 0.2), m, seed=3)


def can(a, m):                                              # a watering can
    a.made(tube([(0.5, 0.3), (1.1, 0.7), (1.45, 1.35)], 0.24), m)
    a.stroke([(-0.6, 1.2), (-1.15, 1.1), (-1.1, 0.45), (-0.6, 0.3)], MATERIALS[m][1], 2.6)
    a.made(np.array([(-0.65, 0.02), (0.65, 0.02), (0.55, 1.25), (-0.55, 1.25)]), m)


def lamp(a, m):                                             # it hangs from the ceiling at y = 0
    a.stroke([(0, 0), (0, -0.45)], INK, 1.6, soft=False)
    a.made(np.array([(-0.2, -0.45), (0.2, -0.45), (0.75, -1.05), (-0.75, -1.05)]), m)
    a.shape(oval((0, -1.05), 0.75, 0.13), "#FFF1A8", MATERIALS[m][1], 1.1)


def duck(a, m):
    a.made(spline([(-1.0, 0.95), (-0.75, 0.2), (0, 0.02), (0.75, 0.2), (0.85, 0.7), (0.4, 0.95), (0, 0.8), (-0.5, 0.75)]), m)
    a.made(oval((0.5, 1.2), 0.46, 0.45), m, seed=2)
    a.made(np.array([(0.9, 1.28), (1.3, 1.14), (0.9, 1.0)]), m, seed=3)
    a.dot((0.62, 1.32), 0.07, INK)


def boat(a, m):                                             # a folded boat
    a.made(np.array([(-0.5, 0.55), (0.5, 0.55), (0, 1.5)]), m)
    a.made(np.array([(-1.2, 0.75), (-0.7, 0.05), (0.7, 0.05), (1.2, 0.75), (0, 0.45)]), m, seed=2)


def boots(a, m):
    thing(a.sub((-0.55, 0.12), 0.9), "boot", m)
    thing(a.sub((0.45, 0), 0.9), "boot", m)


def shelf(a, m):
    a.made(box(-1.95, -0.2, 1.95, 0.0, 0.03), m)


def cup(a, m):                                              # a cup with the blue glaze of pottery
    thing(a, "cup", m)
    a.stroke([(-0.86, 1.02), (0, 0.9), (0.86, 1.02)], MATERIALS[m][2], 2.2)


OWN = {"cup": cup, "bed": bed, "sofa": sofa, "watering can": can, "lamp": lamp, "duck": duck, "boat": boat, "boots": boots, "shelf": shelf, "teapot": lambda a, m: pot(a, m)}

# name, material, place in centimetres, size, turn. The order is from back to front.
THINGS = (
    ("shelf", "wood", (2.8, 2.86), 1.0, 0),
    ("plate", "pottery", (1.35, 2.86), 0.52, 0), ("teapot", "pottery", (2.85, 2.86), 0.29, 0), ("jar", "glass", (4.2, 2.86), 0.48, 0),
    ("pan", "metal", (5.65, 2.85), 0.46, 90), ("spoon", "wood", (6.2, 3.62), 0.55, 180),
    ("table", "wood", (3.15, LOW), 0.9, 0), ("chair", "wood", (1.1, LOW), 0.72, 0),
    ("cup", "pottery", (2.75, 1.95), 0.38, 0), ("glass", "glass", (3.7, 1.95), 0.38, 0), ("bucket", "plastic", (5.5, LOW), 0.62, 0),
    ("door", "wood", (8.0, LOW), 1.2, 0), ("shirt", "cloth", (10.0, 1.85), 0.68, 0), ("boots", "rubber", (10.1, LOW), 0.5, 0),
    ("watering can", "metal", (12.0, LOW), 0.68, 0), ("stone", "stone", (9.2, LOW - 0.12), 0.24, 0), ("ball", "rubber", (0.98, UP), 0.5, 0),
    ("sheet", "paper", (1.4, 5.85), 0.62, 0), ("sofa", "cloth", (3.0, UP), 0.8, 0), ("table", "wood", (5.6, UP), 0.62, 0),
    ("book", "paper", (5.6, UP + 1.02), 0.45, 0), ("lamp", "metal", (4.2, 7.55), 0.85, 0),
    ("bed", "wood", (8.75, UP), 0.92, 0), ("pillow", "cloth", (8.0, UP + 0.72), 0.52, 0), ("towel", "cloth", (12.35, 5.45), 0.6, 0),
    ("duck", "plastic", (11.65, UP + 0.32), 0.42, 0), ("bowl", "plastic", (11.7, UP), 0.6, 0), ("boat", "paper", (9.6, UP + 0.72), 0.5, 0),
)


def count(material):
    return Counter(m for _, m, *_ in THINGS)[material]


def draw_thing(c, k):
    name, m, at, s, turn = THINGS[k]
    a = Art(c, at, s, turn=turn)
    if name in OWN:
        OWN[name](a, m)
    elif name == "bowl":
        a.made(spline([(-1.2, 0.95), (-1.0, 0.45), (-0.6, 0.05), (0.6, 0.05), (1.0, 0.45), (1.2, 0.95)]), m)
        a.shape(oval((0, 0.95), 1.2, 0.2), MATERIALS[m][0], MATERIALS[m][1], 1.2)
    elif name == "spoon":
        thing(a.sub(s=0.9), "spoon", m)
    else:
        thing(a, name, m)


def walls(c, bear=True):
    """The empty house: a roof with Teddy in it, two floors, four rooms."""
    a = Art(c)
    a.shape(np.array([(0.2, 7.55), (6.73, 9.05), (13.26, 7.55)]), "#D98C6A", "#8F4A2E", 1.3)
    for x0, x1, y0, fill in ((0.35, 6.7, LOW, "#FFF6E3"), (6.76, 13.11, LOW, "#EAF3E4"), (0.35, 6.7, UP, "#E9F1FA"), (6.76, 13.11, UP, "#FBEDEE")):
        a.shape(np.array([(x0, y0), (x1, y0), (x1, y0 + (3.51 if y0 == LOW else 3.3)), (x0, y0 + (3.51 if y0 == LOW else 3.3))]), fill, None)
    for y in (LOW, UP):
        a.shape(box(0.2, y - 0.3, 13.26, y, 0.03), "#C9B08A", "#8A7350", 1.0)
    for x in (0.2, 6.63, 13.11):
        for y in (LOW, UP):
            a.shape(box(x, y, x + 0.15, y + 3.5 if y == LOW else 7.55, 0.02), "#C9B08A", "#8A7350", 0.9)
    a.shape(box(0.1, 7.45, 13.36, 7.62, 0.03), "#C9B08A", "#8A7350", 1.0)
    # three hooks
    for x, y in ((10.0, 3.3), (5.22, 3.74), (6.2, 3.62)):
        a.dot((x, y), 0.09, INK)
    a.shape(oval((6.73, 8.15), 0.62, 0.5), "#5D4037", "#8F4A2E", 1.2)
    if bear:
        teddy(c, (6.73, 7.2), 0.25, left=None, right=None, legs=False)


def house(c, bright=None):
    """The house with all things. With `bright` a veil lies over all, and the things of this material stand before it."""
    walls(c)
    for k in range(len(THINGS)):
        draw_thing(c, k)
    if bright:
        Art(c).shape(np.array([(0, 0), (W, 0), (W, H), (0, H)]), "#FFFFFF", None, opacity=0.8)
        for k, (_, m, *_) in enumerate(THINGS):
            if m == bright:
                draw_thing(c, k)


def two_pan(a):
    """A pan of metal with a handle of wood."""
    a.made(tube([(0.9, 0.75), (2.0, 0.95)], 0.26), "wood", 10)
    a.made(spline([(-1.0, 0.95), (-0.95, 0.3), (-0.7, 0.04), (0.7, 0.04), (0.95, 0.3), (1.0, 0.95)]), "metal", seed=2)
    a.shape(oval((0, 0.95), 1.0, 0.2), MATERIALS["metal"][1], MATERIALS["metal"][1], 1.2, opacity=0.4)


def two_window(a):
    """A window of glass in a frame of wood."""
    for q, g in ((box(-1.0, 0.1, 1.0, 0.36, 0.03), 0), (box(-1.0, 2.14, 1.0, 2.4, 0.03), 0), (box(-1.0, 0.1, -0.74, 2.4, 0.03), 90), (box(0.74, 0.1, 1.0, 2.4, 0.03), 90)):
        a.made(q, "wood", g)
    for x0, x1 in ((-0.74, -0.09), (0.09, 0.74)):
        a.made(box(x0, 0.36, x1, 2.14, 0.01), "glass", seed=int(5 * x1 + 5))
    a.made(box(-0.09, 0.36, 0.09, 2.14, 0.01), "wood", 90)


def two_boot(a):
    """A boot of rubber, with cloth inside that looks out at the top."""
    a.made(spline([(-0.55, 0.2), (0.1, 0.18), (0.95, 0.18), (1.12, 0.45), (0.95, 0.78), (0.45, 0.95), (0.2, 1.25), (0.2, 2.0), (-0.25, 2.0), (-0.62, 2.0), (-0.58, 1.1)]), "rubber")
    a.shape(box(-0.62, 0.02, 1.1, 0.22, 0.08), MATERIALS["rubber"][1], MATERIALS["rubber"][1], 1.0)
    a.made(box(-0.72, 1.85, 0.3, 2.4, 0.12), "cloth")


def painted_spoon(a):
    """A wooden spoon in red paint, 4 units long, its scoop on the left. The paint has gone from the tip and from the end of the handle."""
    a.made(tube([(3.9, 0), (2.5, 0), (1.2, 0)], 0.34, 0.24), "wood", 0)
    a.made(oval((0.8, 0), 0.9, 0.62), "wood", 0, seed=2)
    red, line = "#E4483C", "#8F261D"
    a.shape(dense([(1.55, -0.13), (3.35, -0.16), (3.5, -0.06), (3.42, 0.05), (3.5, 0.16), (1.55, 0.13)], 0.2), red, line, 1.0)
    rim = [q for q in oval((0.8, 0), 0.9, 0.62, n=60) if q[0] > 0.3]
    rim.sort(key=lambda q: np.arctan2(q[1], q[0] - 0.8))
    a.shape(np.array([*rim, (0.45, 0.42), (0.28, 0.28), (0.42, 0.1), (0.22, -0.08), (0.4, -0.25), (0.3, -0.42)]), red, line, 1.0)
    a.shape(oval((0.95, 0), 0.5, 0.36), line, None, opacity=0.25)
    a.stroke([(0.75, 0.4), (1.0, 0.45), (1.3, 0.32)], "#FFFFFF", 2.0)


def painted_can(a):
    """A watering can of metal in red paint. The paint has gone at the foot and from the end of the spout."""
    red, line, m = "#E4483C", "#8F261D", "metal"
    a.made(tube([(0.5, 0.3), (1.1, 0.7), (1.45, 1.35)], 0.24), m)
    a.shape(tube([(0.5, 0.3), (1.1, 0.7), (1.28, 1.0)], 0.24), red, line, 1.0)
    a.stroke([(-0.6, 1.2), (-1.15, 1.1), (-1.1, 0.45), (-0.6, 0.3)], line, 2.6)
    a.made(np.array([(-0.65, 0.02), (0.65, 0.02), (0.55, 1.25), (-0.55, 1.25)]), m)
    a.shape(np.array([(-0.61, 0.5), (-0.4, 0.38), (-0.22, 0.52), (0.0, 0.42), (0.2, 0.58), (0.42, 0.4), (0.62, 0.45), (0.55, 1.25), (-0.55, 1.25)]), red, line, 1.0)
    a.stroke([(0.3, 0.12), (0.4, 0.34)], "#FFFFFF", 2.6, soft=False)


def rows(c, x, y, counts, names=NINE, dx=0.82, dy=0.92, side=0.7, empty=0):
    """The picture graph: a row for each material, with a piece of it, its name, and a box for each card. With `empty` the
    boxes are white, that many in each row. y is the middle of the first row."""
    a = Art(c)
    for n, m in enumerate(names):
        q = y - n * dy
        a.made(box(x, q - 0.33, x + 0.95, q + 0.33, 0.08), m, width=1.0)
        if m == "pottery":
            a.stroke([(x + 0.02, q), (x + 0.93, q)], MATERIALS[m][2], 2.2)
        c.text((x + 1.2, q), m, size="Large", color=INK, pos="right", gap=0)
        for k in range(empty or counts[n]):
            b = box(x + 3.2 + k * dx, q - side / 2, x + 3.2 + k * dx + side, q + side / 2, 0.06)
            a.shape(b, "#FFFFFF", "#5B6472", 1.2) if empty else a.made(b, m, width=1.0)


def _thin(q, near=0.7):
    """The corners of a line; the other points lie nearer to it than `near`."""
    if len(q) < 3:
        return list(q)
    u = q[-1] - q[0]
    v = q[1:-1] - q[0]
    d = np.abs(u[0] * v[:, 1] - u[1] * v[:, 0]) / np.hypot(*u) if np.hypot(*u) > 1e-6 else np.hypot(*v.T)
    k = int(np.argmax(d)) + 1
    return [*_thin(q[: k + 1])[:-1], *_thin(q[k:])] if d[k - 1] > near else [q[0], q[-1]]


class _Pen:
    """It takes the outlines in place of a canvas, for the moving figure: 40 units for a centimetre, y down."""

    def __init__(self):
        self.out = []

    def path(self, pts, closed=False, fill=None, color=None, width=1.0, opacity=None, **_):
        q = np.asarray(pts, float) * (40, -40) + (0, 40 * H)
        n = len(q) // 2 if closed else 0
        keep = [*_thin(q[: n + 1])[:-1], *_thin(np.array([*q[n:], q[0]]))[:-1]] if closed else _thin(q)
        d = "M" + " ".join(f"{x:.0f} {y:.0f}" for x, y in keep) + ("Z" if closed else "")
        self.out.append([d, fill or "none", color or "none", round(1.3 * width, 1), *([opacity] if opacity else [])])

    def circle(self, p, r, fill=None, color=None, width=1.0, **_):
        self.path(oval(p, r, r, n=12), closed=True, fill=fill, color=color, width=width)


def outlines():
    """The house and its things as short paths for interactive/find-the-material/figure.js."""
    import _s1
    keep, _s1.pattern = _s1.pattern, lambda *a, **k: None
    try:
        p = _Pen()
        walls(p)
        things = []
        for k, (_, m, *_) in enumerate(THINGS):
            q = _Pen()
            draw_thing(q, k)
            things.append([NINE.index(m), q.out])
    finally:
        _s1.pattern = keep
    return json.dumps([p.out, things], separators=(",", ":"))
