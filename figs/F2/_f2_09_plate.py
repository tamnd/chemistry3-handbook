"""Plates of silica for the second half of F2, Chapter 9: a plate by day or under the lamp, its chamber, and the lanes.

The plates are drawn and not measured. A plate has its own lengths in millimetres, and `k` is the number of centimetres on the
page for one of them. Under the lamp the layer is green and a spot is a shadow.
"""

from _f2_09 import EDGE, PENCIL, WATER, oval, page, spot, tail, tint

GLOW = "#A9DDB0"           # the layer under the lamp
SHADE = "#12301E"          # a spot under the lamp
LAYER = "#FBFBF8"          # the layer by day
LIQUID = "#5C7FA3"
LAMP = "#6A3D8F"
START, WAY = 12, 52        # of a plate, in mm: the start line above the end, and the front above the start line

__all__ = ["EDGE", "GLOW", "LAMP", "LAYER", "LIQUID", "PENCIL", "SHADE", "START", "WATER", "WAY", "oval", "page", "plate", "shadow", "spot", "tail", "tint", "vessel"]


def shadow(c, at, r, share=1.0, lamp=True, squash=0.85, layers=5):
    """A spot of a colourless substance: a shadow under the lamp, a pencil ring by day. share = 1 is dark, and 0 is nothing."""
    if share <= 0:
        return
    if not lamp:
        oval(c, at, r, squash * r, color=PENCIL, width=0.8, dash="dashed")
        return
    for i in range(layers):
        u = 1 - i / layers
        t = share * (0.2 + 0.62 * (i + 1) / layers)
        oval(c, at, r * u, squash * r * u, color=None, fill=mix(GLOW, SHADE, t))


def mix(a, b, t):
    """A colour between a (t = 0) and b (t = 1)."""
    p, q = ([int(x[i:i + 2], 16) for i in (1, 3, 5)] for x in (a, b))
    return "#" + "".join(f"{round(u + (v - u) * t):02X}" for u, v in zip(p, q, strict=True))


def plate(c, at, k, w=30, h=74, start=START, front=WAY, spots=(), lamp=True, lanes=(), names=(), size="footnotesize", mark=True, line=True):
    """A plate with its lower left corner at `at`. A spot is (x, y) or (x, y, share) or (x, y, share, radius). Gives the place of (x, y) in mm."""
    x0, y0 = at

    def p(x, y):
        return (x0 + k * x, y0 + k * (start + y))

    c.path([(x0, y0), (x0 + k * w, y0), (x0 + k * w, y0 + k * h), (x0, y0 + k * h)], closed=True, fill=GLOW if lamp else LAYER, color=EDGE, width=0.9)
    if line:
        c.segment(p(0.06 * w, 0), p(0.94 * w, 0), color=PENCIL, width=0.9)
    if front is not None and mark:
        c.segment(p(0.06 * w, front), p(0.94 * w, front), color=PENCIL, width=0.9)
    for x, name in zip(lanes, names, strict=True):
        c.segment(p(x, -1.2), p(x, 1.2), color=PENCIL, width=0.9)
        c.text(p(x, -0.55 * start), name, gap=0, size=size)
    for s in spots:
        shadow(c, p(s[0], s[1]), k * (s[3] if len(s) > 3 else 2.9), s[2] if len(s) > 2 else 1.0, lamp)
    return p


def vessel(c, x, y, w, h, level, lid=True, paper=True, liquid=LIQUID):
    """A chamber in section: a wide glass with a lid, a paper on its left wall, and a little liquid. x is its middle."""
    if paper:
        c.path([(x - w / 2 + 0.07, y + 0.06), (x - w / 2 + 0.2, y + 0.06), (x - w / 2 + 0.2, y + 0.86 * h), (x - w / 2 + 0.07, y + 0.86 * h)], closed=True, fill=tint(liquid, 0.7), color=EDGE, width=0.5)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, fill=tint(liquid, 0.62), color=None)
    c.segment((x - w / 2, y + level), (x + w / 2, y + level), color=liquid, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.3)
    if lid:
        c.path([(x - w / 2 - 0.15, y + h), (x + w / 2 + 0.15, y + h), (x + w / 2 + 0.15, y + h + 0.16), (x - w / 2 - 0.15, y + h + 0.16)], closed=True, fill="#DDE5EA", width=0.9)
