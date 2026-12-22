"""F4, Chapter 6, fig:dep-opening. A left hand from behind and a right hand from the front have the same shadow."""

import math

import numpy as np
from _f4_06 import page, polar

from chb.figlib import FULL, figure, tint

COLOURS = "real"
FINGERS = [((-0.44, 0.42), 104, 0.72, 0.125), ((-0.16, 0.52), 95, 0.98, 0.135), ((0.13, 0.52), 88, 1.06, 0.14),
           ((0.41, 0.44), 80, 0.92, 0.135), ((0.38, -0.32), 38, 0.98, 0.15)]


def capsule(p, a, length, r):
    p = np.asarray(p, float)
    top = p + polar(a, length)
    return [top + polar(t, r) for t in np.linspace(a - 90, a + 90, 24)] + [p + polar(t, r) for t in np.linspace(a + 90, a + 270, 24)]


def shapes(o, s):
    palm = [(-0.57, -0.35), (-0.58, 0.45), (-0.4, 0.6), (0.4, 0.6), (0.56, 0.42), (0.5, -0.4), (0.34, -0.72), (0.34, -1.25),
            (-0.34, -1.25), (-0.36, -0.72)]
    out = [capsule(*f) for f in FINGERS] + [palm]
    return [np.asarray(o, float) + s * np.asarray(x, float) for x in out]


def draw_hand(c, o, s, fill, edge="ink"):
    parts = shapes(o, s)
    if edge:
        for x in parts:
            c.path(x, color=edge, width=2.0, closed=True, fill=edge)
    for x in parts:
        c.path(x, color=None, closed=True, fill=fill)


@figure("f4-06-opening-shadows", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Two hands with the thumb to the right. One is a left hand with its back to you and shows its nails. The other is "
            "a right hand with its palm to you and shows its lines. Under them are two black shadows that are equal.")
def opening_shadows(c):
    page(c, FULL, 3.2)
    skin = "#E9C9A8"
    for x, words in ((3.7, "left hand, seen from the back"), (9.7, "right hand, seen from the palm")):
        o, s = np.array([x, 5.55]), 1.0
        draw_hand(c, o, s, skin)
        if x < 5:
            for p, a, length, r in FINGERS:
                q = o + s * (np.asarray(p) + polar(a, length + 0.02))
                t = np.linspace(0, 2 * math.pi, 30)
                u, n = polar(a), polar(a + 90)
                c.path([q + 0.1 * math.cos(v) * u + 0.075 * math.sin(v) * n for v in t], closed=True, fill="#FBEFE4", color="ink",
                       width=0.5)
        else:
            for line in ([(0.42, 0.18), (0.1, 0.02), (-0.2, 0.05), (-0.52, 0.22)], [(0.44, 0.08), (0.1, -0.12), (-0.3, -0.22)],
                         [(0.36, 0.1), (0.1, -0.1), (0.0, -0.4), (0.04, -0.66)]):
                c.path([o + s * np.asarray(p) for p in line], color="#8A5A34", width=0.8, smooth=True)
            for p, a, length, _ in FINGERS[:4]:
                for t in (0.36, 0.7):
                    q = o + s * (np.asarray(p) + polar(a, t * length))
                    c.segment(q + polar(a + 90, 0.09), q - polar(a + 90, 0.09), color="#8A5A34", width=0.5)
        c.text((x, 7.72), words, pos="center")
        draw_hand(c, (x, 1.75), 0.84, "#3A3D42", edge=None)
    c.path([(0.5, 0.35), (13.0, 0.35), (13.0, 3.55), (0.5, 3.55)], color=None, closed=True, fill=tint("#E8D9A0", 0.55), layer=0)
    c.text((6.7, 0.98), "the wall", color="mutedtext")
