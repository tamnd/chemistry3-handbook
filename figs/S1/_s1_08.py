"""Things for the figures of S1, Chapter 8: a towel in four moves, arrows, a sponge, a ball of paper, clay, a paper cup and its pieces."""

import json
import math

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, Art, box, dense, oval, spline, thing, tube
from _s1_03 import _sleeve, sock

TOWEL, TOWEL_LINE, TOWEL_BAND = "#F4A9A0", "#A5463C", "#FFFFFF"
GREEN, GREEN_LINE = "#A9D6A0", "#3C7A3A"
CLAY, CLAY_LINE, CLAY_LIGHT = "#C98A63", "#6E3F26", "#E3B292"
SPONGE, SPONGE_LINE = MATERIALS["sponge"][:2]
MOVE = "#C2562E"


def arrow(a, pts, width=3.2, head=0.24, color=MOVE):
    """A thick arrow along the points; its tip is the last one."""
    p = spline(pts, closed=False) if len(pts) > 2 else dense(pts, 0.1, closed=False)
    d = p[-1] - p[-3]
    d = d / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    tip = p[-1]
    keep = [q for q in p if np.linalg.norm(q - tip) > 0.8 * head]
    a.stroke(np.array([*keep, tip - 0.8 * head * d]), color, width, soft=False)
    a.shape(np.array([tip, tip - 1.35 * head * d + 0.8 * head * n, tip - 1.35 * head * d - 0.8 * head * n]), color, None)


def grip(a, who="mai", side=1):
    """A closed hand round the end of a thing, as in _s1_03.py, with a short arm that ends inside its picture."""
    b = a.sub(flip=side < 0)
    skin = PEOPLE[who]["skin"]
    _sleeve(b, who, [(0.27, -0.62), (0.34, -0.9), (0.36, -1.15)], 0.6, 0.66)
    b.shape(tube([(0.06, -0.15), (0.25, -0.58)], 0.44, 0.44), skin)
    b.shape(oval((0, 0), 0.4, 0.36), skin)
    for x in (-0.2, 0.0, 0.2):
        b.stroke([(x - 0.06, 0.24), (x - 0.02, 0.02)], INK, 0.9, soft=False)


def cloth_tube(a, pts, w, colour=(TOWEL, TOWEL_LINE), bands=True):
    """A rolled towel along a line, with a white band near each end."""
    a.shape(tube(pts, w), *colour, 1.3)
    p = spline(pts, closed=False, n=12) if len(pts) > 2 else dense(pts, 0.05, closed=False)
    if bands:
        for k in (int(0.2 * len(p)), int(0.8 * len(p))):
            d = (p[k + 1] - p[k - 1]) / np.linalg.norm(p[k + 1] - p[k - 1])
            q = [p[k] + 0.46 * w * t * np.array([-d[1], d[0]]) for t in (-1, 1)]
            a.stroke(q, colour[1], 4.6, soft=False)
            a.stroke(q, TOWEL_BAND, 3.0, soft=False)


def towel_move(a, move, colour=(TOWEL, TOWEL_LINE), hands=True, arrows=False, who="mai"):
    """A towel in two hands round (0, 0), about 3 units wide: rest, squash, bend, twist or stretch."""
    ends = {"rest": 1.15, "squash": 0.66, "bend": 0.62, "twist": 1.2, "stretch": 1.42}[move]
    y = 0.0
    if move == "rest":
        cloth_tube(a, [(-ends, 0), (ends, 0)], 0.62, colour)
    elif move == "stretch":
        cloth_tube(a, [(-ends, 0), (ends, 0)], 0.46, colour)
    elif move == "squash":
        t = np.linspace(0, 1, 60)
        top = [(-0.72 + 1.44 * q, 0.5 + 0.09 * math.sin(q * 8 * math.pi)) for q in t]
        low = [(x, -v) for x, v in top[::-1]]
        a.shape(np.array([*top, *low]), *colour, 1.3)
        for k in range(1, 7):
            x = -0.72 + 1.44 * k / 7
            a.stroke([(x, 0.42), (x + 0.08 * (-1) ** k, 0.0), (x, -0.42)], colour[1], 1.2)
    elif move == "bend":
        cloth_tube(a, [(-ends, 0.55), (-0.66, -0.15), (-0.36, -0.66), (0.36, -0.66), (0.66, -0.15), (ends, 0.55)], 0.52, colour)
        y = 0.6
    else:
        x = np.linspace(-ends, ends, 120)
        f = 0.17 + 0.1 * np.abs(np.sin((x + ends) * 1.5 * math.pi / ends))
        a.shape(np.array([*zip(x, f, strict=True), *zip(x[::-1], -f[::-1], strict=True)]), *colour, 1.3)
        for k in range(6):
            q = -ends + ends * (2 * k + 1) / 6
            a.stroke([(q - 0.17, -0.22), (q - 0.04, -0.06), (q + 0.04, 0.06), (q + 0.17, 0.22)], colour[1], 1.5)
    if hands:
        for s in (-1, 1):
            grip(a.sub((s * (ends + 0.02), y - 0.03), 0.8), who, side=s)
    if arrows:
        if move == "squash":
            for s in (-1, 1):
                arrow(a, [(s * 1.5, 0.75), (s * 0.72, 0.75)])
        elif move == "stretch":
            for s in (-1, 1):
                arrow(a, [(s * 0.62, 0.62), (s * 1.42, 0.62)])
        elif move == "bend":
            for s in (-1, 1):
                arrow(a, [(s * 1.42, -0.55), (s * 1.5, 0.15), (s * 1.12, 0.98)])
        else:
            for s in (-1, 1):                                  # left: over the top and down in front; right: up in front and over to the back
                p = np.array([(s * 0.28, 0.6), (s * 0.5, 0.36), (s * 0.56, 0.0), (s * 0.5, -0.36), (s * 0.28, -0.66)])[::-s]
                arrow(a, p, width=3.6, head=0.28)


HOLES = ((-0.92, 0.95, 0.14), (-0.45, 0.42, 0.17), (0.02, 0.92, 0.12), (0.42, 0.42, 0.14), (0.86, 0.92, 0.15), (-0.98, 0.35, 0.1), (0.98, 0.32, 0.09), (-0.45, 0.98, 0.09),
         (0.02, 0.3, 0.08), (0.45, 0.95, 0.09))


def sponge(a, x=1.0, y=1.0):
    """A sponge on the line y = 0, 2.5 units wide and 1.3 high. x and y squash it."""
    a.shape(box(-1.25, 0.0, 1.25, 1.3, 0.28) * (x, y), SPONGE, SPONGE_LINE, 1.3)
    for p, q, r in HOLES:
        a.shape(oval((p * x, q * y), r * x, 0.85 * r * y), SPONGE_LINE, None, opacity=0.6)


def bent_sponge(a, up=0.55):
    """The sponge as an arch with its ends up."""
    b = a.sub(warp=lambda x, y: (x * 0.86 - 0.35 * up * x * (y - 0.65), y * 0.9 + up * x * x))
    b.shape(box(-1.25, 0.0, 1.25, 1.1, 0.25), SPONGE, SPONGE_LINE, 1.3)
    for p, q, r in HOLES:
        b.shape(oval((p, 0.85 * q), r, 0.8 * r), SPONGE_LINE, None, opacity=0.6)


def paper_ball(a, r=0.8, loose=0.0, stamp=False, seed=3):
    """A ball of squashed paper with its middle at (0, r). `loose` opens it a little."""
    rng = np.random.default_rng(seed)
    n = 13
    t = np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(-0.1, 0.1, n)
    rr = r * (1 + 0.22 * loose) * (1 + rng.uniform(-0.12 - 0.04 * loose, 0.08 + 0.04 * loose, n))
    p = np.stack([rr * np.cos(t), r + rr * np.sin(t)], axis=1)
    p[:, 1] = np.maximum(p[:, 1], 0.02)
    a.shape(p, "#FFFFFF", MATERIALS["paper"][1], 1.4)
    c = [(-0.3 * r, 1.25 * r), (0.28 * r, 1.35 * r), (0.38 * r, 0.75 * r), (-0.12 * r, 0.55 * r)]
    a.shape(np.array([c[0], c[1], c[2]]), "#E9EDF3", None)
    a.shape(np.array([p[8], p[9], c[3]]), "#DDE3EC", None)
    a.shape(np.array([p[1], p[2], c[1]]), "#EEF1F6", None)
    line = MATERIALS["paper"][1]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2)):
        a.stroke([c[i], c[j]], line, 0.9, soft=False)
    for i, j in ((3, 1), (5, 0), (7, 0), (8, 3), (10, 3), (12, 2), (1, 2)):
        a.stroke([p[i], c[j]], line, 0.9, soft=False)
    if stamp:
        b = a.sub((0.42 * r, 1.36 * r), 0.36 * r, turn=-16)
        b.shape(box(-0.62, -0.75, 0.62, 0.75, 0.05), "#FFFFFF", INK, 1.0)
        b.shape(box(-0.48, -0.6, 0.48, 0.6, 0.02), "#8FC3E8", INK, 0.8)
        b.shape(oval((0.12, 0.18), 0.2, 0.2), "#F2C230", None)
        b.shape(np.array([(-0.48, -0.6), (0.48, -0.6), (0.48, -0.15), (0.05, -0.32), (-0.48, -0.05)]), "#6FB36A", None)


def sheet(a, w=1.6, h=2.1, creases=False, lines=True):
    """A sheet of paper on the line y = 0."""
    p = box(-w / 2, 0, w / 2, h, 0.02)
    if creases:
        rng = np.random.default_rng(5)
        p = p + rng.uniform(-0.035, 0.035, p.shape) * min(w, h) / 2
    if lines:
        a.made(p, "paper")
    else:
        a.shape(p, "#FFFFFF", MATERIALS["paper"][1], 1.3)
    if creases:
        k = [(-0.28, 0.72), (0.2, 0.8), (0.3, 0.42), (-0.12, 0.3), (-0.32, 0.45)]
        q = [(x * w, y * h) for x, y in k]
        rim = [(-0.5 * w, 0.92 * h), (0.05 * w, h), (0.5 * w, 0.88 * h), (0.5 * w, 0.3 * h), (0.12 * w, 0), (-0.42 * w, 0), (-0.5 * w, 0.4 * h)]
        for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (4, 2)):
            a.stroke([q[i], q[j]], "#B9C3D2", 1.1, soft=False)
        for i, j in ((0, 0), (1, 1), (2, 1), (3, 2), (4, 3), (5, 3), (6, 4)):
            a.stroke([rim[i], q[j]], "#B9C3D2", 1.1, soft=False)


def paper_cup(a, side=0):
    """A white paper cup with a blue band on the line y = 0, 1.7 units wide and 2 high; side -1 or 1 gives one half of it."""
    tear = [(0.05, 2.0), (-0.12, 1.65), (0.1, 1.35), (-0.08, 1.0), (0.12, 0.7), (-0.1, 0.35), (0.04, 0.0)]

    def half(top, low):                                      # the part of the cup between two heights
        x = lambda y: 0.55 + 0.3 * y / 2
        if not side:
            return np.array([(-x(low), low), (x(low), low), (x(top), top), (-x(top), top)])
        t = [q for q in tear if low < q[1] < top]
        f = lambda y: np.interp(y, [q[1] for q in tear[::-1]], [q[0] for q in tear[::-1]])
        return np.array([(side * x(low), low), (side * x(top), top), (f(top), top), *t, (f(low), low)])
    line = MATERIALS["paper"][1]
    a.shape(half(2.0, 0.0), "#FFFFFF", None)
    a.shape(half(1.35, 0.75), "#7FB2E5", None)
    a.shape(half(2.0, 0.0), "none", line, 1.4)
    if not side:
        a.shape(oval((0, 2.0), 0.85, 0.17), "#E9EDF3", line, 1.3)


PIECES = ((-1.3, 0.95, 10, 0), (-0.42, 1.2, -25, 1), (0.45, 1.0, 40, 0), (1.3, 1.2, 5, 1), (-1.2, 0.0, -15, 1), (-0.38, 0.2, 30, 0), (0.5, 0.05, -8, 1), (1.32, 0.18, 20, 0))


def pieces(a, places=PIECES, s=1.0):
    """Pieces of the cup, white ones and ones with the blue band, round (0, 0.6)."""
    line = MATERIALS["paper"][1]
    for x, y, turn, blue in places:
        b = a.sub((x, y), 0.42 * s, turn=turn)
        p = np.array([(-0.8, -0.6), (-0.2, -0.75), (0.75, -0.6), (0.6, -0.05), (0.85, 0.6), (0.1, 0.72), (-0.7, 0.55), (-0.62, 0.0)])
        b.shape(p, "#FFFFFF", None)
        if blue:
            b.shape(np.array([(-0.67, -0.3), (0.68, -0.3), (0.62, -0.05), (0.75, 0.3), (-0.66, 0.3), (-0.62, 0.0)]), "#7FB2E5", None)
        b.shape(p, "none", line, 1.2)


def snake(a):
    """A clay snake on the line y = 0, 3.2 units wide."""
    a.shape(tube([(-1.6, 0.3), (-1.05, 0.52), (-0.5, 0.26), (0.05, 0.52), (0.6, 0.3), (1.05, 0.5), (1.32, 0.72)], 0.26, 0.42), CLAY, CLAY_LINE, 1.3)
    a.shape(oval((1.38, 0.78), 0.3, 0.25), CLAY, CLAY_LINE, 1.3)
    a.dot((1.46, 0.86), 0.05, INK)
    a.stroke([(-1.2, 0.54), (-0.95, 0.56)], CLAY_LIGHT, 2.0, soft=False)
    a.stroke([(-0.1, 0.55), (0.17, 0.56)], CLAY_LIGHT, 2.0, soft=False)


def clay_ball(a, r=0.78, x=1.0, y=1.0):
    """A ball of clay on the line y = 0; x and y squash it."""
    a.shape(oval((0, r), r, r) * (x, y), CLAY, CLAY_LINE, 1.3)
    a.stroke(np.array([(-0.55 * r, 1.25 * r), (-0.35 * r, 1.55 * r), (-0.02 * r, 1.68 * r)]) * (x, y), CLAY_LIGHT, 2.6)


def squashed_clay(a):
    """The ball of clay after two hands: narrow in the middle, with the marks of the fingers."""
    a.shape(spline([(-0.45, 0.05), (0.45, 0.05), (0.72, 0.28), (0.44, 0.68), (0.62, 1.2), (0.4, 1.6), (-0.4, 1.6), (-0.62, 1.2), (-0.44, 0.68), (-0.72, 0.28)]), CLAY, CLAY_LINE, 1.3)
    for s in (-1, 1):
        for y in (0.52, 0.72, 0.92):
            a.stroke([(s * 0.46, y), (s * 0.3, y - 0.03)], CLAY_LINE, 1.2, soft=False)
    a.stroke([(-0.38, 1.25), (-0.24, 1.42), (0.0, 1.48)], CLAY_LIGHT, 2.6)


def snail(a):
    a.shape(tube([(-1.0, 0.16), (0.2, 0.16), (0.85, 0.3), (1.0, 0.85)], 0.3, 0.36), CLAY, CLAY_LINE, 1.3)
    for x in (0.92, 1.16):
        a.stroke([(x, 1.0), (x + 0.04, 1.32)], CLAY_LINE, 2.2, soft=False)
    a.dot((1.08, 0.88), 0.05, INK)
    a.shape(oval((-0.2, 0.85), 0.68, 0.64), CLAY, CLAY_LINE, 1.3)
    t = np.linspace(0.6, 4.6 * math.pi, 70)
    a.stroke(np.stack([-0.2 + 0.038 * t * np.cos(t), 0.85 + 0.036 * t * np.sin(t)], axis=1), CLAY_LINE, 1.4, soft=False)


def clay_cat(a):
    a.shape(tube([(0.55, 0.2), (1.05, 0.3), (1.05, 0.85)], 0.2, 0.18), CLAY, CLAY_LINE, 1.3)
    a.shape(spline([(-0.62, 0.02), (0.62, 0.02), (0.66, 0.5), (0.4, 1.1), (-0.4, 1.1), (-0.66, 0.5)]), CLAY, CLAY_LINE, 1.3)
    a.shape(np.array([(-0.5, 1.5), (-0.46, 2.0), (-0.15, 1.75), (0.15, 1.75), (0.46, 2.0), (0.5, 1.5), (0.3, 1.1), (-0.3, 1.1)]), CLAY, CLAY_LINE, 1.3)
    for x in (-0.2, 0.2):
        a.dot((x, 1.5), 0.055, INK)
        a.stroke([(x, 0.06), (x, 0.38)], CLAY_LINE, 1.1, soft=False)
    a.stroke([(-0.16, 1.34), (-0.08, 1.27), (0, 1.36), (0.08, 1.27), (0.16, 1.34)], INK, 1.1)


def ball(a, x=1.0, y=1.0):
    """A soft ball of rubber on the line y = 0; x and y squash it."""
    r = 0.78
    a.shape(oval((0, r), r, r) * (x, y), "#7FB2E5", INK, 1.3)
    q = np.array([(-0.7, 0.55), (-0.3, 0.42), (0.3, 0.42), (0.7, 0.55), (0.76, 0.86), (0.3, 0.76), (-0.3, 0.76), (-0.76, 0.86)])
    a.shape(spline(q) * (x, y), "#F2C230", INK, 1.0)


def face(a, happy=True):
    a.shape(oval((0, 0), 1, 1), "#FFE38A" if happy else "#DCE4EC", INK, 1.3)
    for x in (-0.35, 0.35):
        a.dot((x, 0.25), 0.11, INK)
    a.stroke([(-0.5, -0.2), (0, -0.55), (0.5, -0.2)] if happy else [(-0.45, -0.35), (0, -0.35), (0.45, -0.35)], INK, 1.8)


def squash(a, kind, state, hands=True):
    """The sponge (0), the ball (1), the paper (2) or the clay (3) on the line y = 0: before (0), squashed (1), let go (2)."""
    if kind == 0:
        sponge(a.sub(s=0.8), *((0.62, 0.95) if state == 1 else (1, 1)))
    elif kind == 1:
        ball(a, *((0.72, 1.12) if state == 1 else (1, 1)))
    elif kind == 2:
        if state == 0:
            sheet(a, 1.35, 1.75)
        else:
            paper_ball(a, 0.56 if state == 1 else 0.62, 0 if state == 1 else 1)
    elif state == 0:
        clay_ball(a, 0.74)
    else:
        squashed_clay(a)
    if hands and state == 1:
        w = (0.72, 0.58, 0.55, 0.42)[kind]
        for s in (-1, 1):
            grip(a.sub((s * (w + 0.1), 0.72), 0.72), side=s)


def outlines():
    """The twelve pictures of squash() as short paths for interactive/squash-and-let-go/figure.js."""
    import _s1
    from _s1_02 import _Pen
    keep, _s1.pattern = _s1.pattern, lambda *a, **k: None
    try:
        r = []
        for kind in range(4):
            for state in range(3):
                p = _Pen()
                squash(Art(p, (3.4, 4.1), 1.9), kind, state)
                r.append(p.out)
    finally:
        _s1.pattern = keep
    return json.dumps(r, separators=(",", ":"))


__all__ = ["GREEN", "GREEN_LINE", "MOVE", "SPONGE", "SPONGE_LINE", "TOWEL", "TOWEL_LINE", "arrow", "ball", "bent_sponge", "clay_ball", "clay_cat", "cloth_tube", "face", "grip", "outlines",
           "paper_ball", "paper_cup", "pieces", "sheet", "snail", "snake", "sock", "sponge", "squash", "thing", "towel_move"]
