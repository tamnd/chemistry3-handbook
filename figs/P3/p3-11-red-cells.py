"""P3, Chapter 11, fig:osm-red-cells. A red blood cell in four liquids, after the description of Starling 1920."""

import math

from _p3_11 import BRINE, WATER, arrowhead, page, places, rect, tint, words

from chb.figlib import FULL, figure

RED, DARK = "#E2736F", "#8E2A2A"


def outline(kind, n=120):
    """The edge of a cell that is seen from the side, about 2 wide."""
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        if kind == "disc":
            x = math.cos(t)
            y = 0.42 * math.sin(t) * (0.55 + 0.75 * abs(x) ** 1.6)
        elif kind == "ball":
            x, y = 0.92 * math.cos(t), 0.8 * math.sin(t)
        else:
            r = 0.66 + 0.09 * math.cos(11 * t)
            x, y = r * math.cos(t), 0.72 * r * math.sin(t)
        out.append((x, y))
    return out


@figure("p3-11-red-cells", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four frames with a red blood cell, seen from the side. In strong salt water it is small and wrinkled and arrows go out. In salt water with 9 grams in a litre it is a disc with a hollow on each side, with one small arrow in and one out. In thin salt water it is a ball and arrows go in. In pure water the skin is torn and red colour runs out.")
def cells(c):
    page(c, FULL, 2.5)
    for k, (name, sub, kind) in enumerate((("strong salt water", "wrinkles", "small"), ("9 g/L of salt", "keeps its size", "disc"), ("thinner salt water", "a ball", "ball"), ("pure water", "bursts", "torn"))):
        x0 = 0.15 + 3.32 * k
        x, y = x0 + 1.6, 3.0
        rect(c, x0, 1.0, x0 + 3.2, 5.0, tint(BRINE if k < 3 else WATER, (0.76, 0.85, 0.92, 0.88)[k]), "muted", 0.8)
        words(c, x, 5.75, name, BRINE if k < 3 else WATER, size="small" if k == 2 else "")
        words(c, x, 0.5, sub)
        if kind != "torn":
            c.path([(x + u, y + v) for u, v in outline(kind)], closed=True, fill=RED, color=DARK, width=1.4)
            for a in (0, 90, 180, 270):
                u, v = math.cos(math.radians(a + 45)), math.sin(math.radians(a + 45))
                near, far = (0.8, 1.45) if kind == "small" else (1.02, 1.6)
                if kind == "disc":
                    if a not in (0, 180):
                        continue
                    near, far = 0.55, 1.15
                p, q = (x + near * u, y + near * v), (x + far * u, y + far * v)
                if kind == "small" or (kind == "disc" and a == 0):
                    arrowhead(c, p, q, WATER, 1.3)
                else:
                    arrowhead(c, q, p, WATER, 1.3)
        else:
            c.circle((x + 0.15, y), 1.4, n=60, fill=tint(RED, 0.7), color=None)
            c.circle((x + 0.35, y + 0.05), 0.95, n=60, fill=tint(RED, 0.45), color=None)
            arc = [(x - 0.2 + 0.95 * math.cos(math.radians(t)), y + 0.82 * math.sin(math.radians(t))) for t in range(55, 306, 5)]
            c.path(arc, color=DARK, width=1.6)
            for u, v in places(16, (x - 0.1, y - 0.8, x + 1.4, y + 0.8), 0.27, seed=3):
                c.circle((u, v), 0.055, n=12, fill=RED, color=DARK, width=0.4)
