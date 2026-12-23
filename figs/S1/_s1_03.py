"""Things for the figures of S1, Chapter 3: hands that press and pull, the sock, the bread, the candle, bark, a tile, and the feeling box."""

import json
import math

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, Art, box, dense, oval, spline, teddy, thing, tube

BREAD, CRUST = "#F3D79F", "#8A5A22"
WAX, WAX_LINE = "#FBEFCB", "#A98C4A"
CARD, CARD_LINE = "#D9B77E", "#8A7350"


def _sleeve(a, who, pts, w0, w1):
    a.shape(tube(pts, w0, w1), PEOPLE[who]["top"])
    if who == "sam":
        p = spline(pts, closed=False)
        for k in range(3, len(p) - 1, 5):
            d = (p[k] - p[k - 1]) / np.linalg.norm(p[k] - p[k - 1])
            a.stroke([p[k] + (d[1] * t, -d[0] * t) for t in (-0.36 * w0, 0.36 * w0)], "#3E9B5B", 3.4, soft=False)


def finger(a, who="mai", nail=False):
    """A hand from the upper right, with the tip of one finger at (0, 0). It is 2.6 units high. `nail` shows the nail at work."""
    skin = PEOPLE[who]["skin"]
    _sleeve(a, who, [(1.45, 1.6), (1.95, 2.15), (2.3, 2.65)], 0.85, 1.0)
    a.shape(tube([(0.95, 1.05), (1.5, 1.65)], 0.62, 0.62), skin)
    a.shape(tube([(0.62, 0.8), (0.3, 0.42), (0.06, 0.14)], 0.36, 0.28), skin)
    a.shape(spline([(0.35, 0.95), (0.62, 0.6), (1.05, 0.65), (1.3, 1.05), (1.1, 1.4), (0.65, 1.4)]), skin)
    for p in ([(0.78, 0.68), (0.92, 0.9)], [(1.02, 0.72), (1.12, 0.92)]):
        a.stroke(p, INK, 1.0, soft=False)
    a.shape(tube([(0.55, 1.18), (0.42, 0.88)], 0.26), skin, INK, 1.0)
    if nail:
        a.shape(oval((-0.05, 0.1), 0.1, 0.17, turn=-40), "#FFF1EA", INK, 0.9)


def grip(a, who="mai", side=1):
    """A closed hand round the end of a thing. The middle of the hand is at (0, 0), and the arm goes down and to the outside; side is -1 on the left."""
    b = a.sub(flip=side < 0)
    skin = PEOPLE[who]["skin"]
    _sleeve(b, who, [(0.3, -0.72), (0.4, -1.15), (0.42, -1.6)], 0.62, 0.72)
    b.shape(tube([(0.06, -0.15), (0.28, -0.7)], 0.44, 0.44), skin)
    b.shape(oval((0, 0), 0.4, 0.36), skin)
    for x in (-0.2, 0.0, 0.2):
        b.stroke([(x - 0.06, 0.24), (x - 0.02, 0.02)], INK, 0.9, soft=False)


def dented(top, dent, at=0.0, w=0.5):
    """The line y = top(x) with a dent of this depth."""
    return lambda x: top(x) - dent * math.exp(-(((x - at) / w) ** 2))


def cushion(a, dent=0.0, material="cloth"):
    """A thick cushion on the line y = 0, 3 units wide and 1.35 high, with a dent in the middle."""
    f = dented(lambda x: 1.32 - 0.1 * abs(x) ** 2, dent)
    xs = np.linspace(-1.4, 1.4, 29)
    a.made(np.array([(-1.5, 0.12), *spline([(-1.42, 0.6), (-1.5, 1.12)], closed=False), *[(x, f(x)) for x in xs], (1.5, 1.12), (1.42, 0.6), (1.5, 0.12), *[(x, 0.1 - 0.05 * math.cos(x)) for x in xs[::-1]]]), material)
    if dent:
        for s in (-1, 1):
            a.stroke([(s * 0.62, 1.16 - 0.25 * dent), (s * 0.4, 1.0 - 0.6 * dent), (s * 0.3, 0.86 - 0.72 * dent)], MATERIALS[material][1], 1.0)


def bread(a, dent=0.0):
    """A small loaf on the line y = 0, 2.6 units wide and 1.25 high."""
    f = dented(lambda x: 1.22 * math.sqrt(max(0.0, 1 - (x / 1.32) ** 4)), dent, w=0.3)
    xs = np.linspace(-1.3, 1.3, 45)
    a.shape(np.array([(-1.3, 0.12), *[(x, max(0.12, f(x))) for x in xs], (1.3, 0.12), (1.1, 0.0), (-1.1, 0.0)]), "#D99A4E", CRUST, 1.3)
    for x in (-0.95, -0.4, 0.38, 0.86):
        a.shape(spline([(x - 0.1, 0.5), (x + 0.02, 0.98), (x + 0.14, 0.98), (x + 0.06, 0.5)]), BREAD, CRUST, 0.9)


def candle(a, mark=False):
    """A thick candle that was never lit, 1.5 units wide and 2.4 high, on the line y = 0. The mark is that of a nail."""
    a.shape(np.array([*[(0.75 * math.cos(t), 0.12 + 0.12 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 20)], (0.75, 2.1), (-0.75, 2.1)]), WAX, WAX_LINE, 1.3)
    a.shape(oval((0, 2.1), 0.75, 0.14), "#FFF8E2", WAX_LINE, 1.2)
    a.stroke([(0, 2.1), (0.02, 2.3), (0.06, 2.45)], INK, 2.4)
    if mark:
        a.stroke([(-0.24, 1.2), (-0.02, 1.32), (0.24, 1.24)], WAX_LINE, 3.4)


def biscuit(a, half=0):
    """A round biscuit that lies flat to the eye, 2 units wide, round (0, 0); half is -1 or 1 for one piece of it."""
    p = oval((0, 0), 1.0, 0.95, n=60)
    if half:
        edge = [(half * q, y) for q, y in ((0.02, 0.95), (0.12, 0.6), (-0.04, 0.3), (0.1, 0.0), (-0.02, -0.35), (0.1, -0.65), (0.02, -0.95))]
        t = np.linspace(-math.pi / 2, math.pi / 2, 30)
        p = np.array([*[(half * math.cos(q), 0.95 * math.sin(q)) for q in t], *edge])
    a.shape(p, "#E3B061", CRUST, 1.3)
    for x, y in ((-0.55, 0.35), (-0.6, -0.25), (-0.25, 0.02), (-0.28, 0.6), (-0.25, -0.58), (0.3, 0.32), (0.62, 0.1), (0.35, -0.28), (0.6, -0.42), (0.45, 0.65)):
        if x * half >= 0:
            a.dot((x, y), 0.06, CRUST)


def sock(a, pull=1.0, material="cloth", toe=0.45):
    """A sock that lies on its side: the cuff at x = 0, the toe at x = 2.2 pull. A pulled sock is longer and thinner."""
    t = pull ** -0.35

    def at(x, y):
        return x * pull, y * t
    line = MATERIALS[material][1]
    body = [(0.0, 0.42), (0.6, 0.4), (1.15, 0.42), (1.55, 0.46), (2.0, 0.42), (2.2, 0.1), (2.12, -toe), (1.75, -toe - 0.28), (1.3, -0.5), (0.95, -0.42), (0.5, -0.4), (0.0, -0.42)]
    a.made(dense([at(*p) for p in spline(body)], 0.12), material)
    cuff = dense([at(x, y) for x, y in ((-0.05, 0.47), (0.35, 0.45), (0.35, -0.45), (-0.05, -0.47))], 0.1)
    a.shape(cuff, "#D6CBF2" if material == "cloth" else MATERIALS[material][0], line, 1.3)
    for x in (0.05, 0.15, 0.25):
        a.stroke([at(x, 0.44), at(x, -0.44)], line, 0.8, soft=False)


def loops(a, r, wide, high, yarn=5.5):
    """The loops of a knitted sock, as a hand lens shows them, in the circle of radius r. `wide` is the width of a loop, `high` its height."""
    a.shape(oval((0, 0), r, r, n=80), "#5A4A98", None)
    n, m = int(r / wide) + 2, int(r / (0.62 * high)) + 2
    t = np.linspace(-n * 2 * math.pi, n * 2 * math.pi, 90 * n)
    for k in range(m, -m - 1, -1):
        x = wide * t / (2 * math.pi) + 0.17 * wide * np.sin(2 * t)
        y = 0.62 * high * k - 0.5 * high * np.cos(t)
        ok = np.hypot(x, y) < r - 0.05
        for color, width in ((MATERIALS["cloth"][1], yarn + 2.4), ("#C3B4EC", yarn)):
            run = []
            for q, w in [*zip(zip(x, y, strict=True), ok, strict=True), ((0, 0), False)]:
                if w:
                    run.append(q)
                elif len(run) > 2:
                    a.stroke(run, color, width, soft=False)
                    run = []
                else:
                    run = []


def bark(a, x0, y0, x1, y1, seed=4):
    """A piece of the bark of a tree: deep lines that run up and down."""
    rng = np.random.default_rng(seed)
    a.shape(box(x0, y0, x1, y1, 0.12), "#9A7350", "#4E3420", 1.3)
    x = x0 + 0.2
    while x < x1 - 0.1:
        y = y0 + rng.uniform(0.05, 0.3)
        while y < y1 - 0.35:
            h = min(rng.uniform(0.5, 1.1), y1 - 0.12 - y)
            w = rng.uniform(0.05, 0.1)
            a.shape(spline([(x, y), (x + w, y + 0.35 * h), (x + 0.3 * w, y + 0.7 * h), (x + 0.6 * w, y + h), (x - w, y + 0.6 * h), (x - 0.6 * w, y + 0.3 * h)]), "#4E3420", None)
            y += h + rng.uniform(0.08, 0.25)
        x += rng.uniform(0.2, 0.28)


def tile(a, x0, y0, x1, y1):
    """A tile of pottery with its glaze, and a white shine."""
    a.shape(box(x0, y0, x1, y1, 0.08), MATERIALS["pottery"][0], MATERIALS["pottery"][1], 1.3)
    w, h, blue = x1 - x0, y1 - y0, MATERIALS["pottery"][2]
    a.shape(box(x0 + 0.09 * w, y0 + 0.09 * h, x1 - 0.09 * w, y1 - 0.09 * h, 0.05), "none", blue, 2.2)
    for t, q in ((0.3, 3.2), (0.42, 1.6)):
        a.stroke([(x0 + t * w, y0 + 0.28 * h), (x0 + (t + 0.24) * w, y0 + 0.72 * h)], "#FFFFFF", q + 2, soft=False)
        a.stroke([(x0 + t * w, y0 + 0.28 * h), (x0 + (t + 0.24) * w, y0 + 0.72 * h)], "#C9DDF2", q, soft=False)


def bent_card(a, w=1.4, up=0.9):
    """A paper card, bent to an arch between (-w, 0) and (w, 0)."""
    xs = np.linspace(-1, 1, 21)
    top = [(w * x, up * (1 - x * x)) for x in xs]
    a.made(np.array([*[(x - 0.18, y + 0.75) for x, y in top], *top[::-1]]), "paper")


def carton(a, back=True, front=True):
    """An open box of cardboard, 2.8 units wide and 1.55 high, on the line y = 0. Draw a hand between back and front."""
    if back:
        a.shape(np.array([(-1.4, 1.3), (-1.1, 1.85), (1.1, 1.85), (1.4, 1.3)]), "#8A6B42", CARD_LINE, 1.2)
        a.shape(np.array([(-1.1, 1.85), (-1.0, 2.2), (1.0, 2.2), (1.1, 1.85)]), "#E7CB98", CARD_LINE, 1.2)
    if front:
        a.shape(box(-1.4, 0, 1.4, 1.32, 0.03), CARD, CARD_LINE, 1.3)
        a.stroke([(-0.45, 0.42), (0.45, 0.42)], CARD_LINE, 1.0, soft=False)


def cover(a, material="cloth"):
    """The towel over the open box: its front edge hangs down."""
    line = MATERIALS[material][1]
    p = [(-1.12, 1.98), (0, 2.05), (1.12, 1.98), (1.58, 1.42), (1.62, 0.78), (1.05, 0.7), (0.4, 0.78), (-0.35, 0.7), (-1.0, 0.78), (-1.62, 0.7), (-1.58, 1.42)]
    a.made(spline(p), material)
    for x in (-1.0, -0.2, 0.62):
        a.stroke([(x, 1.42), (x + 0.05, 1.1), (x, 0.8)], line, 1.0)


def crumbs(a, spots, r=0.07):
    for p in spots:
        a.dot(p, r, "#E3B061", CRUST, 0.8)


def cushion_chair(a, fold=0.0):
    """A chair of cushions: three for the seat and one for the back. `fold` from 0 (new) to 1 (it folds up)."""
    for k in range(3):
        b = a.sub((0.12 * fold * (-1) ** k, k * (0.66 - 0.26 * fold)), 0.75 + 0.12 * fold)
        cushion(b.sub((0, 0), 1.0, warp=lambda x, y: (x, 0.62 * y * (1 - 0.42 * fold))))
    b = a.sub((-1.02 - 0.55 * fold, 1.75 - 1.05 * fold), 0.75, turn=90 + 52 * fold)
    cushion(b.sub((0.75, -0.35), 1.0, warp=lambda x, y: (x, 0.62 * y)))


def bed(c, p, s, material):
    """Teddy in a bed, from above. His head lies on a pillow of a material."""
    a = Art(c, p, s)
    a.shape(box(-1.75, 0, 1.75, 4.0, 0.15), "#DDAE74", "#7A4B22", 1.3)
    a.shape(box(-1.6, 0.12, 1.6, 3.88, 0.15), "#FFFFFF", "#8C9199", 1.0)
    thing(a.sub((0, 1.95), 1.3), "pillow", material)
    good = material == "cloth"
    teddy(c, a.T((0, 0.85))[0], 0.52 * s, left=(-1.7, 0.9), right=(1.7, 0.9), mood="smile" if good else "sad")
    if good:
        for x in (-1, 1):
            a.stroke([(x * 0.8, 3.15), (x * 0.95, 2.8), (x * 0.86, 2.45)], MATERIALS["cloth"][1], 1.2)
    a.made(box(-1.62, 0.1, 1.62, 1.75, 0.12), "wool")


def foot(a):
    """A bare foot from the side, with the leg that goes up. The heel is at (0, 0), the toes are on the right."""
    skin = PEOPLE["sam"]["skin"]
    a.shape(spline([(-0.3, 1.9), (-0.3, 1.0), (-0.36, 0.25), (-0.1, 0.0), (0.6, 0.02), (1.15, 0.05), (1.3, 0.28), (1.0, 0.48), (0.5, 0.72), (0.32, 1.1), (0.32, 1.9)]), skin)
    for x in (1.0, 1.14):
        a.stroke([(x, 0.4), (x + 0.02, 0.26)], INK, 0.9, soft=False)


def standing_sock(a, material):
    """A sock that stands on its foot, 1.9 units high, with the toes on the right."""
    p = spline([(-0.42, 1.75), (-0.4, 1.0), (-0.48, 0.25), (-0.15, -0.08), (0.6, -0.08), (1.25, -0.04), (1.45, 0.3), (1.08, 0.6), (0.62, 0.8), (0.44, 1.15), (0.44, 1.75)])
    a.made(dense(p, 0.12), material, 90)
    a.shape(box(-0.48, 1.45, 0.5, 1.85, 0.06), MATERIALS[material][0] if material != "cloth" else "#D6CBF2", MATERIALS[material][1], 1.3)
    for x in np.arange(-0.36, 0.45, 0.13):
        a.stroke([(x, 1.5), (x, 1.8)], MATERIALS[material][1], 0.8, soft=False)


def job(c, p, k, good, s=1.0):
    """The pictures of fig:fee-a-word-for-the-job, on the point p: a pillow (0), a chair (1) or a sock (2), with the right word or the wrong one."""
    a = Art(c, p, s)
    if k == 0:
        bed(c, p, 0.84 * s, "cloth" if good else "stone")
    elif k == 1:
        if good:
            thing(a.sub((0.1, 0), 1.25), "chair", "wood")
            teddy(c, a.T((0.12, 1.28))[0], 0.4 * s, left=(-1.5, 1.0), right=(1.5, 1.0))
        else:
            cushion_chair(a.sub((0.62, 0), 0.82), 1.0)
            teddy(c, a.T((0.58, 0.58))[0], 0.4 * s, left=(-1.7, 3.3), right=(1.7, 3.3), mood="o")
    elif good:
        b = a.sub((-0.4, 0.25), 1.12)
        foot(b)
        b.shape(tube([(0, 2.7), (0, 1.7)], 0.62), PEOPLE["sam"]["skin"])
        standing_sock(b, "cloth")
    else:
        b = a.sub((-0.4, 0.1), 0.92)
        foot(b.sub((0.02, 1.8), 0.92))
        standing_sock(b, "wood")


def outlines():
    """The six pictures of job() as short paths for interactive/a-word-for-the-job/figure.js: for each job the right word, then the wrong one."""
    import _s1
    from _s1_02 import _Pen
    keep, _s1.pattern = _s1.pattern, lambda *a, **k: None
    try:
        r = []
        for k in range(3):
            for good in (True, False):
                p = _Pen()
                job(p, (3.4, 3.22), k, good, 1.45)
                r.append(p.out)
    finally:
        _s1.pattern = keep
    return json.dumps(r, separators=(",", ":"))


def rough_stone(a):
    """A stone with many corners, on the line y = 0."""
    p = [(-1.05, 0.08), (-0.3, 0.0), (0.5, 0.05), (1.05, 0.1), (1.2, 0.45), (0.98, 0.62), (1.02, 0.95), (0.7, 0.98), (0.5, 1.28), (0.18, 1.18), (-0.1, 1.42), (-0.4, 1.12), (-0.75, 1.2), (-0.82, 0.86), (-1.15, 0.72), (-1.02, 0.42)]
    a.made(np.array(p), "stone")
    for q in ([(-0.6, 0.85), (-0.35, 0.6), (-0.42, 0.35)], [(0.2, 0.95), (0.42, 0.7), (0.75, 0.62)], [(0.05, 0.45), (0.35, 0.3)]):
        a.stroke(q, MATERIALS["stone"][1], 1.4, soft=False)


__all__ = ["BREAD", "CARD", "CARD_LINE", "CRUST", "WAX", "bark", "bed", "bent_card", "biscuit", "bread", "candle", "carton", "cover", "crumbs", "cushion", "cushion_chair",
           "finger", "foot", "grip", "job", "loops", "outlines", "rough_stone", "sock", "standing_sock", "tile"]
