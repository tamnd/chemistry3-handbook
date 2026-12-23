"""Shared by the pictures of Chapter 11 of S1: old newspaper, mash, rollers, and the boxes for old things.

A box has a sign with the picture of a thing of its material and a word under it, because the colours of the boxes differ from town to town.
All old things are clean and whole. A child touches no glass and no can."""

import json
import math
import random

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, WATER, WATER_EDGE, Art, _runs, box, dense, inside, oval, spline, thing, tube
from _s1_03 import CARD, CARD_LINE, carton
from _s1_07 import can

NEWS, PRINT, MASH, MASH_LINE = "#F3F0E6", "#5B6472", "#D9D5C8", "#7C7765"
GREEN, ARROW = "#3E9B5B", "#C2562E"


def arrow(a, pts, width=4.0, head=0.3, color=ARROW):
    """A thick arrow along the points; its tip is the last one."""
    p = spline(pts, closed=False) if len(pts) > 2 else dense(pts, 0.1, closed=False)
    tip = p[-1]
    d = tip - p[-4]
    d = d / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    keep = [q for q in p if np.linalg.norm(q - tip) > 1.1 * head]
    a.stroke(np.array([*keep, tip - 1.05 * head * d]), color, width, soft=False)
    a.shape(np.array([tip, tip - 1.3 * head * d + 0.75 * head * n, tip - 1.3 * head * d - 0.75 * head * n]), color, None)


def cuthead(a, outline):
    """Half of the picture of a cat, as in the newspaper: its right half is not there."""
    grey, dark = "#B9BBC0", PRINT
    a.shape(outline, "#E4E2DA", None)
    head = [(0.05, 0.12), (-0.42, 0.16), (-0.72, 0.45), (-0.74, 0.85), (-0.78, 1.42), (-0.42, 1.18), (0.05, 1.24)]
    a.shape(np.array([*spline(head, closed=False)]), grey, dark, 1.3)
    a.dot((-0.33, 0.78), 0.11, dark)
    for y, e in ((0.52, 0.56), (0.42, 0.36)):
        a.stroke([(-0.3, y), (-1.0, e)], dark, 1.1, soft=False)
    a.shape(np.array([(0.03, 0.62), (-0.13, 0.62), (0.03, 0.46)]), dark, None)
    a.stroke([(0.03, 0.46), (-0.05, 0.34), (-0.2, 0.36)], dark, 1.2)


def news(a, w=1.7, h=2.2, cat=True, small=False):
    """A page of a newspaper on the line y = 0: a thick headline, a picture of a cat and lines of print. A small one has few lines."""
    a.shape(box(-w / 2, 0, w / 2, h, 0.02), NEWS, PRINT, 1.3)
    u = w / 1.7
    a.stroke([(-0.62 * u, h - 0.27 * u), (0.62 * u, h - 0.27 * u)], PRINT, 2.4 if small else 3.6, soft=False)
    if small:
        for y in np.arange(h - 0.7 * u, 0.2 * u, -0.36 * u):
            a.stroke([(-0.6 * u, y), (0.6 * u, y)], PRINT, 0.9, soft=False)
        return
    y1 = h - 0.52 * u
    a.shape(box(-0.68 * u, y1 - 0.68 * u, -0.06 * u, y1, 0.01), "#E4E2DA", PRINT, 0.8)
    if cat:
        q = a.sub((-0.37 * u, y1 - 0.65 * u), 0.42 * u)
        for x in (-1, 1):
            q.shape(np.array([(0.6 * x, 0.75), (0.56 * x, 1.42), (0.12 * x, 1.1)]), "#A3A7AF", PRINT, 0.7)
        q.shape(oval((0, 0.62), 0.62, 0.54), "#B9BBC0", PRINT, 0.7)
        for x in (-0.25, 0.25):
            q.dot((x, 0.74), 0.09, INK)
        q.shape(np.array([(-0.1, 0.52), (0.1, 0.52), (0, 0.38)]), INK, None)
    y = h - 0.6 * u
    while y > 0.16 * u:
        left = 0.1 * u if y > y1 - 0.76 * u else -0.68 * u
        a.stroke([(left, y), (0.68 * u, y)], PRINT, 0.9, soft=False)
        y -= 0.17 * u


SCRAPS = ((-0.9, 0.12, 20), (-0.45, 0.3, -25), (0.05, 0.1, 5), (0.45, 0.32, 35), (0.9, 0.12, -15), (-0.1, 0.5, 60), (-0.65, 0.05, -50), (0.62, 0.04, 70))


def scraps(a, places=SCRAPS, s=0.26):
    """Small torn pieces of a newspaper."""
    for k, (x, y, t) in enumerate(places):
        b = a.sub((x, y), s, turn=t)
        b.shape(np.array([(-0.8, -0.6), (-0.1, -0.75), (0.75, -0.55), (0.6, 0.0), (0.85, 0.6), (0.1, 0.72), (-0.7, 0.55), (-0.62, 0.0)]), NEWS, PRINT, 1.0)
        for v in (-0.25, 0.15) if k % 2 else (0.0,):
            b.stroke([(-0.45, v), (0.45, v)], PRINT, 1.0, soft=False)


def mash(a, outline, seed=4, step=0.16):
    """Wet mash in an outline: grey, with many short threads and a few specks of print."""
    rng = random.Random(seed)
    p = np.asarray(outline, float)
    a.shape(p, MASH, None)
    x0, y0, x1, y1 = *p.min(0), *p.max(0)
    for x in np.arange(x0, x1, step):
        for y in np.arange(y0, y1, step):
            q = np.array([x + rng.uniform(0, step), y + rng.uniform(0, step)])
            t, r = rng.uniform(0, math.pi), 0.42 * step
            e = np.array([math.cos(t), math.sin(t)]) * r
            if inside(p, [q - 1.4 * e, q + 1.4 * e]).all():
                a.stroke([q - e, q + (0.3 * e[1], -0.3 * e[0]), q + e], rng.choice(("#FFFFFF", "#FFFFFF", MASH_LINE)), 1.0)
    a.shape(p, "none", MASH_LINE, 1.2)


def basin(a, w=1.6, h=1.6, stirrer=True):
    """The big tub of the paper mill, 2 w units wide on the line y = 0, with mash up to its rim and a machine that stirs."""
    a.shape(np.array([(-0.9 * w, 0), (0.9 * w, 0), (w, h), (-w, h)]), "#9FB4CC", "#46505C", 1.4)
    for x in (-0.55, 0.0, 0.55):
        a.stroke([(x * 0.9 * w, 0.08), (x * w, h - 0.05)], "#6F86A3", 1.0, soft=False)
    a.shape(oval((0, h), w, 0.2 * w, n=60), "#DCE5F0", "#46505C", 1.4)
    mash(a, oval((0, h - 0.02), 0.9 * w, 0.15 * w, n=60))
    if stirrer:
        a.stroke([(0, h), (0, h + 1.05)], "#46505C", 5.0, soft=False)
        a.shape(box(-0.42, h + 1.0, 0.42, h + 1.6, 0.08), "#F2C230", "#7A5B10", 1.2)
        arrow(a, [(-0.62, h + 0.3), (0, h + 0.14), (0.62, h + 0.34)], 2.6, 0.2)


def paper_roll(a, r=1.0, w=1.3, fill="#FFFFFF"):
    """A big roll of paper that lies, seen from its end."""
    line = MATERIALS["paper"][1]
    a.shape(np.array([(0, 0), (w, 0.12), *[(w + 0.75 * r * math.cos(t), 0.12 + r + r * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 24)], (0, 2 * r)]), "#E8EBF0", line, 1.3)
    a.shape(oval((0, r), 0.82 * r, r, n=60), fill, line, 1.3)
    for k in (0.8, 0.62, 0.45):
        a.c.path(a.T(oval((0, r), 0.82 * r * k, r * k)), closed=True, color="#A9BBD6", width=1.0)
    a.shape(oval((0, r), 0.2 * r, 0.25 * r), CARD, CARD_LINE, 1.2)


def bands(a, poly, step=0.36, width=0.2):
    """The green stripes of Sam's cotton shirt on any piece of its cloth."""
    p = np.asarray(poly, float)
    a.shape(p, "#FFFFFF", None)
    for y in np.arange(p[:, 1].min() + 0.6 * step, p[:, 1].max(), step):
        _runs(a, p, [(x, y) for x in np.arange(p[:, 0].min() - 0.05, p[:, 0].max() + 0.05, 0.015)], GREEN, width * a.size * 28.45)
    a.shape(p, "none", INK, 1.3)


SHIRT = [(-0.55, 0.1), (0.55, 0.1), (0.55, 1.35), (0.85, 1.1), (1.2, 1.5), (0.55, 2.15), (0.28, 2.2), (0, 2.02), (-0.28, 2.2), (-0.55, 2.15), (-1.2, 1.5), (-0.85, 1.1), (-0.55, 1.35)]


def papertube(a):
    """The brown tube of card from the middle of a roll of paper."""
    a.shape(np.array([*[(0.42 * math.cos(t), 0.12 + 0.12 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 16)], (0.42, 2.0), (-0.42, 2.0)]), CARD, CARD_LINE, 1.3)
    a.shape(oval((0, 2.0), 0.42, 0.12), "#8A6B42", CARD_LINE, 1.2)
    a.stroke([(-0.42, 0.75), (0.42, 1.3)], CARD_LINE, 1.0, soft=False)


def old(a, name):
    """An old thing, clean and whole, on the line y = 0 and about 2.4 units high."""
    if name == "news":
        news(a)
    elif name == "carton":
        carton(a.sub(s=0.85))
    elif name == "tube":
        papertube(a)
    elif name in ("steel", "aluminium"):
        can(a.sub(s=0.88), name, sign=False)
    elif name == "pot":
        thing(a.sub(s=1.15), "glass", "plastic")
    else:
        what, of = {"glass jar": ("jar", "glass"), "glass bottle": ("bottle", "glass"), "plastic bottle": ("bottle", "plastic"), "boot": ("boot", "rubber"),
                    "book": ("book", "paper"), "pan": ("pan", "metal"), "glass": ("glass", "glass")}[name]
        thing(a, what, of)


# the boxes: colour, line, the thing on the sign
BOXES = {"paper": ("#5B8FCB", "#264A78", "news"), "glass": ("#5FAF62", "#24582C", "glass jar"), "metal": ("#F2C230", "#7A5B10", "steel"),
         "plastic": ("#E98A4A", "#7A3512", "plastic bottle"), "rest": ("#7C8595", "#363C47", None)}


def front(a, kind, w=1.2, h=1.95):
    """The front of a box, 2 w units wide on the line y = 0, with its sign. Draw first the things that stand in it."""
    fill, line, sign = BOXES[kind]
    a.shape(np.array([(-0.9 * w, 0), (0.9 * w, 0), (w, h - 0.1), (-w, h - 0.1)]), fill, line, 1.4)
    a.shape(box(-1.06 * w, h - 0.24, 1.06 * w, h, 0.08), fill, line, 1.4)
    if sign:
        m = 0.45 * h
        a.shape(oval((0, m), 0.72, 0.68), "#FFFFFF", line, 1.2)
        old(a.sub((0, m - 0.5), 0.42), sign)
    else:
        for x in (-0.5, 0, 0.5):
            a.stroke([(x * w * 1.1, 0.25), (x * w * 1.2, h - 0.5)], line, 1.6, soft=False)


# the ten things: name, box, place in the still picture, size, turn
XS = {"paper": 1.42, "glass": 4.08, "metal": 6.73, "plastic": 9.38, "rest": 12.04}
TEN = (("news", "paper", (0.98, 2.35), 0.72, 3), ("glass jar", "glass", (3.62, 2.2), 0.72, 0), ("steel", "metal", (6.25, 2.15), 0.68, 0), ("plastic bottle", "plastic", (8.92, 2.1), 0.8, 6),
       ("carton", "paper", (1.98, 2.52), 0.46, 0), ("boot", "rest", (11.9, 2.35), 0.78, 0), ("aluminium", "metal", (7.2, 2.2), 0.66, -5), ("glass bottle", "glass", (4.55, 2.1), 0.8, -5),
       ("pot", "plastic", (9.88, 2.1), 0.78, -8), ("tube", "paper", (1.78, 2.2), 0.86, -4))


def ten(c, some=range(10)):
    """The five boxes with the things of `some` in them."""
    order = sorted(some, key=lambda k: k != 9)               # the tube stands behind the box of card
    for k in order:
        name, _, (x, y), s, t = TEN[k]
        old(Art(c, (x, y), s, turn=t), name)
    for kind, x in XS.items():
        front(Art(c, (x, 0.75)), kind)


def outlines():
    """The boxes and the ten things as short paths for interactive/sort-the-box/figure.js."""
    import _s1
    from _s1_02 import _Pen
    keep, _s1.pattern = _s1.pattern, lambda *a, **k: None
    try:
        p = _Pen()
        for kind, x in XS.items():
            front(Art(p, (x, 0.75)), kind)
        things = []
        for k in range(10):
            q, big = _Pen(), _Pen()
            name, kind, (x, y), s, t = TEN[k]
            old(Art(q, (x, y), s, turn=t), name)
            old(Art(big, (6.73, 5.3), 1.25), name)
            things.append([list(XS).index(kind), q.out, big.out])
    finally:
        _s1.pattern = keep
    return json.dumps([p.out, things], separators=(",", ":"))


def rail(a, r, xs, belt="#5B6472"):
    """Small wheels of a belt at the places xs."""
    for x in xs:
        a.dot((x, 0), r, "#C9D1D9", belt, 1.2)
        a.dot((x, 0), 0.3 * r, belt)


__all__ = ["ARROW", "BOXES", "CARD", "CARD_LINE", "GREEN", "MASH", "MASH_LINE", "NEWS", "PEOPLE", "PRINT", "SHIRT", "TEN", "WATER", "WATER_EDGE", "XS", "arrow", "bands", "basin", "can", "carton", "cuthead", "front", "mash",
           "news", "old", "outlines", "paper_roll", "papertube", "rail", "scraps", "ten"]
