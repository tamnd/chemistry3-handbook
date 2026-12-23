"""Shared by the pictures of Chapter 5 of S1: the cat, the sheets that lie on its picture, the grey shape behind cloudy glass, and
the wall with a window between Teddy and the cat.

`VEIL` tells how much of the picture each sheet hides. A sheet that lies on the picture makes it pale and not soft. The cat
behind the cloudy window is a soft grey shape, because it sits a step behind the glass."""

import json

import numpy as np
from _s1 import INK, MAIN, MATERIALS, WATER, WATER_EDGE, Art, box, drop, oval, spline, teddy, tube
from _s1_02 import _Pen

GINGER, LIGHT = "#E9A04B", "#FBE7C8"
# the sheet: its fill, how much it hides, its outline
VEIL = {"plastic": ("#DDF2FB", 0.12, "#4C93B5"), "baking": ("#F3E7CC", 0.55, "#A08A5C"), "kitchen": ("#FFFFFF", 0.76, "#5B6472"),
        "writing": ("#FFFFFF", 0.9, "#5B6472"), "cotton": ("#CFC3EF", 0.84, "#4B3A86"), "card": ("#FFFFFF", 1.0, "#5B6472")}


def cat(a, tail=1):
    """A ginger cat that sits and looks at us, 2.9 units high, on y = 0."""
    a.shape(tube([(0.5, 0.3), (1.2, 0.35), (1.42, 0.95), (1.15, 1.5)], 0.32, 0.26), GINGER, INK, 1.3)
    a.shape(spline([(-0.72, 0.08), (0, 0.0), (0.72, 0.08), (0.74, 0.7), (0.48, 1.5), (-0.48, 1.5), (-0.74, 0.7)]), GINGER, INK, 1.4)
    a.shape(oval((0, 0.75), 0.33, 0.55), LIGHT, None)
    for x in (-0.3, 0.3):
        a.shape(oval((x, 0.14), 0.27, 0.17), LIGHT, INK, 1.1)
    for x in (-1, 1):
        a.shape(np.array([(0.68 * x, 2.05), (0.66 * x, 2.88), (0.1 * x, 2.5)]), GINGER, INK, 1.4)
        a.shape(np.array([(0.55 * x, 2.3), (0.55 * x, 2.66), (0.3 * x, 2.48)]), "#F2A3B7", None)
    a.shape(oval((0, 1.98), 0.76, 0.62), GINGER, INK, 1.4)
    a.shape(oval((0, 1.77), 0.36, 0.27), LIGHT, None)
    for x in (-0.2, 0.0, 0.2):
        a.stroke([(x, 2.56 - 0.3 * abs(x)), (0.8 * x, 2.32)], "#A8621C", 2.0, soft=False)
    for x in (-0.32, 0.32):
        a.shape(oval((x, 2.08), 0.13, 0.15), "#5FA35B", INK, 1.0)
        a.shape(oval((x, 2.08), 0.045, 0.12), INK, None)
    a.shape(np.array([(-0.09, 1.9), (0.09, 1.9), (0, 1.79)]), "#C9506B", INK, 0.7)
    a.stroke([(-0.16, 1.68), (-0.05, 1.68), (0, 1.79), (0.05, 1.68), (0.16, 1.68)], INK, 1.1)
    for x in (-1, 1):
        for y, z in ((1.86, 1.98), (1.78, 1.78), (1.7, 1.58)):
            a.stroke([(0.3 * x, y), (1.12 * x, z)], INK, 1.0, soft=False)


class _Shapes:
    """It takes the filled shapes of a drawing and draws nothing."""

    def __init__(self):
        self.out = []

    def path(self, pts, closed=False, fill=None, **_):
        if closed and fill:
            self.out.append(np.asarray(pts, float))

    def circle(self, p, r, fill=None, **_):
        self.out.append(oval(p, r, r, n=20))


def ghost(c, draw, under="#E6EEF1", dark="#8D979F", soft=17.0):
    """A thing behind cloudy glass: its shape in grey, with a soft edge. `draw` draws the thing on the canvas that it gets."""
    pen = _Shapes()
    draw(pen)
    a, b = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) for h in (under, dark))
    for k in range(7):
        t = (k + 1) / 7
        col = "#" + "".join(f"{round(v):02X}" for v in a + (b - a) * t)
        for p in pen.out:
            c.path(p, closed=True, fill=col, color=col, width=max(soft * (1 - t), 0.3), layer=MAIN)


def picture(a, w=3.0, h=3.5, animal=True):
    """The picture of the cat: a card with a thick edge, w wide, on y = 0."""
    a.shape(box(-w / 2, 0, w / 2, h, 0.04), "#FFF1CF", "#8A7350", 1.4)
    if animal:
        cat(a.sub((-0.12, 0.28), min(w / 3.3, h / 3.6)))


def sheet(a, kind, w, h, veil=None):
    """A sheet that lies on the things that are there, w wide and h high, with its lower edge on y = 0."""
    fill, hides, line = VEIL[kind]
    p = box(-w / 2, 0, w / 2, h, 0.03)
    a.shape(p, fill, None, opacity=veil or hides)
    if kind == "plastic":
        for x in (0.27, 0.36):
            a.stroke([(x * w, 0.76 * h), (x * w + 0.09 * w, 0.94 * h)], "#FFFFFF", 3.0, soft=False)
    elif kind == "kitchen":
        for i, x in enumerate(np.arange(-w / 2 + 0.2, w / 2 - 0.1, 0.32)):
            for y in np.arange(0.2 + 0.16 * (i % 2), h - 0.1, 0.32):
                a.dot((x, y), 0.035, "#C3CBD5")
    elif kind == "writing":
        for y in np.arange(0.35, h - 0.1, 0.36):
            a.stroke([(-w / 2, y), (w / 2, y)], "#A9BBD6", 0.9, soft=False)
    elif kind == "cotton":
        for x in np.arange(-w / 2 + 0.15, w / 2, 0.2):
            a.stroke([(x, 0), (x, h)], "#B5A4E2", 0.5, soft=False)
        for y in np.arange(0.15, h, 0.2):
            a.stroke([(-w / 2, y), (w / 2, y)], "#B5A4E2", 0.5, soft=False)
    a.c.path(a.T(p), closed=True, color=line, width=2.4 if kind == "card" else 1.3, layer=MAIN)


def frame(a, x0, y0, x1, y1, kind):
    """A window in a frame of wood. Its pane is of clear glass, cloudy glass or boards of wood."""
    a.made(box(x0 - 0.25, y0 - 0.25, x1 + 0.25, y1 + 0.25, 0.05), "wood")
    if kind == "wood":
        n = 4
        for k in range(n):
            q = (y1 - y0) / n
            a.made(box(x0, y0 + k * q, x1, y0 + (k + 1) * q, 0.02), "wood", 0, seed=k + 3)
    else:
        a.shape(box(x0, y0, x1, y1, 0.02), {"clear": "#DDF2FB", "cloudy": "#E6EEF1"}[kind], MATERIALS["wood"][1], 1.2)


def shine(a, x0, y0, x1, y1):
    """Two bright strokes on a pane of clear glass."""
    w, h = x1 - x0, y1 - y0
    for q in (0.06, 0.16):
        a.stroke([(x0 + q * w, y0 + 0.7 * h), (x0 + (q + 0.16) * w, y0 + 0.95 * h)], "#FFFFFF", 3.0, soft=False)


def sock(a, m="cloth"):
    """A sock, 2 units wide and 2.4 high."""
    a.made(spline([(-0.5, 2.3), (0.3, 2.3), (0.3, 1.3), (0.6, 0.85), (1.15, 0.6), (1.1, 0.12), (0.4, 0.05), (-0.25, 0.3), (-0.5, 0.95)]), m)
    a.stroke([(-0.52, 1.98), (0.32, 1.98)], MATERIALS[m][1], 1.1, soft=False)


def bent_sheet(a):
    """A clear plastic sheet that bends: its two ends come up. 2.4 units wide."""
    low, up = spline([(-1.2, 1.0), (-0.75, 0.3), (0, 0.05), (0.75, 0.3), (1.2, 1.0)], closed=False), (0.25, 1.05)
    a.shape(np.array([*low, *(low[::-1] + up)]) - (0.12, 0), "#DDF2FB", "#4C93B5", 1.4)
    for x in (-0.35, -0.1):
        a.stroke([(x - 0.1, 0.35), (x + 0.1, 0.95)], "#FFFFFF", 3.0, soft=False)


def lampshade(a, lit=False):
    """A lamp on a table with a cloudy shade, 2.4 units high."""
    a.shape(box(-0.45, 0, 0.45, 0.16, 0.05), "#8A6A4C", INK, 1.1)
    a.stroke([(0, 0.16), (0, 1.1)], INK, 3.0, soft=False)
    if lit:
        for r, o in ((1.55, 0.18), (1.3, 0.22)):
            a.shape(oval((0, 1.65), r, 0.8 * r), "#FFE08A", None, opacity=o)
    a.shape(np.array([(-0.95, 0.95), (0.95, 0.95), (0.55, 2.35), (-0.55, 2.35)]), "#FFF0C2" if lit else "#F6EBD2", "#8A7350", 1.3)
    if lit:
        for r, col in ((0.5, "#FFE9A6"), (0.32, "#FFE08A")):
            a.shape(oval((0, 1.55), r, r), col, None)


def house(c, x0, x1, top, kind, rain=False, bear="smile", pet=True):
    """Teddy in his house on the left, the wall with a window of `kind`, and the garden on the right. Seen from the side."""
    a = Art(c)
    w = x1 - x0
    wall = x0 + 0.56 * w
    a.shape(box(x0, 0.05, x1, top, 0.04), "#CFE3EE" if rain else "#E4F2FA", None)
    a.shape(box(x0, 0.05, wall, top, 0.02), "#D8C8AA" if kind == "wood" else "#FFF6E3", None)
    a.shape(box(x0, 0.05, wall, 0.75, 0.02), "#D9BC90", None)
    a.shape(box(wall, 0.05, x1, 0.75, 0.02), "#A9CF8E", None)
    teddy(c, (x0 + 0.29 * w, 0.8), 0.52, right=(1.75, 2.6), mood=bear)
    if rain:
        rng = np.random.default_rng(5)
        for x in np.linspace(wall + 1.0, x1 - 0.25, 5):
            for y in np.arange(1.3, top - 1.3, 0.95):
                drop(a, (x + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.25, 0.25)), 0.1)
    elif pet:
        cat(Art(c, (wall + 0.24 * w, 0.62), 0.76))
    if not rain:
        a.dot((x1 - 0.95, top - 0.9), 0.45, "#F7D154", "#C9992B", 1.0)
    low, high = 1.35, 3.95                                  # the hole of the window
    for y0, y1 in ((0.75, low), (high, top)):
        a.shape(box(wall - 0.28, y0, wall + 0.28, y1, 0.02), "#C9785A", "#7E4632", 1.2)
    for y in (low, high):
        a.shape(box(wall - 0.38, y - 0.1, wall + 0.38, y + 0.1, 0.03), MATERIALS["wood"][0], MATERIALS["wood"][1], 1.1)
    pane = box(wall - 0.13, low + 0.1, wall + 0.13, high - 0.1, 0.02)
    if kind == "torn":
        for part in ([(-0.1, low + 0.1), (0.1, low + 0.1), (0.14, low + 0.6), (-0.35, low + 0.95), (-0.55, low + 0.7), (-0.12, low + 0.55)],
                     [(-0.1, high - 0.1), (0.1, high - 0.1), (0.14, high - 0.6), (-0.3, high - 1.05), (-0.6, high - 1.0), (-0.12, high - 0.55)]):
            a.shape(np.array([(wall + x, y) for x, y in part]), "#FFFFFF", MATERIALS["paper"][1], 1.2)
        for x, y in ((-0.45, 2.75), (-0.85, 2.35), (-0.6, 1.85), (-1.0, 1.55)):
            drop(a, (wall + x, y), 0.1)
        a.shape(oval((wall - 0.95, 0.72), 0.75, 0.14), WATER, WATER_EDGE, 1.0)
    else:
        m = {"wood": "wood", "paper": "paper", "glass": "glass"}[kind]
        if m == "glass":
            a.shape(pane, MATERIALS[m][0], MATERIALS[m][1], 1.3)
        else:
            a.made(pane, m, 90)
    a.c.path(box(x0, 0.05, x1, top, 0.04), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    return wall


def hoops_over(c, p, q, r=(2.9, 2.0), words=("clear", "bends")):
    """Two hoops that lie over each other, with their middles at p and q, and a word over each."""
    a = Art(c)
    cols = ("#3F78B5", "#C2562E")
    for m, col in zip((p, q), cols, strict=True):
        a.shape(oval(m, *r, n=90), col, None, opacity=0.1)
    for m, col, x, w in zip((p, q), cols, (-0.5, 0.5), words, strict=True):
        a.c.path(oval(m, *r, n=90), closed=True, color=col, width=3.0, layer=MAIN)
        a.word((m[0] + x * r[0], m[1] + r[1] + 0.35), w)



def outlines():
    """The picture of the cat as short paths for interactive/slide-a-sheet/figure.js: 40 units for a centimetre."""
    pen = _Pen()
    picture(Art(pen, (5.4, 1.6), 1.9))
    return json.dumps(pen.out, separators=(",", ":"))


__all__ = ["GINGER", "VEIL", "bent_sheet", "cat", "frame", "ghost", "hoops_over", "house", "lampshade", "outlines", "picture", "sheet", "shine", "sock"]
