"""O1, Chapter 6, fig:mir-check-differs. Eight properties, each with a small sign. The figure does not say which differ."""

import math

from _o1_06 import GREY, OUT, WATER, beaker, dial, named, page, polar, tint, words

from chb.figlib import FULL, figure


def thermometer(c, x, y, level):
    c.rounded_rect(x - 0.1, y - 0.3, x + 0.1, y + 0.62, 0.09, fill="white", color="ink", width=0.9)
    c.circle((x, y - 0.42), 0.19, n=30, fill="#BE123C", color="ink", width=0.9)
    c.segment((x, y - 0.4), (x, y + level), color="#BE123C", width=2.6)


def ice(c, x, y):
    for dx, dy, t in ((-0.32, -0.38, 8), (0.3, -0.36, -10), (0.0, 0.12, 4)):
        pts = [tuple(polar(45 + 90 * k + t, 0.34) + (x + dx, y + dy)) for k in range(4)]
        c.path(pts, closed=True, fill=WATER, color="ink", width=0.8)


def steam(c, x, y):
    beaker(c, x, y - 0.6, 1.0, 0.7, 0.45)
    for dx in (-0.28, 0, 0.28):
        c.path([(x + dx + 0.07 * math.sin(k * 0.9), y + 0.2 + 0.09 * k) for k in range(8)], color="muted", width=1.2)


def melting(c, x, y):
    thermometer(c, x - 0.65, y, 0.05)
    ice(c, x + 0.3, y)


def boiling(c, x, y):
    thermometer(c, x - 0.75, y, 0.45)
    steam(c, x + 0.3, y)


def density(c, x, y):
    c.segment((x - 0.8, y + 0.35), (x + 0.8, y + 0.35), color="ink", width=1.4)
    c.path([(x, y + 0.45), (x, y - 0.55)], color="ink", width=1.4)
    c.segment((x - 0.35, y - 0.55), (x + 0.35, y - 0.55), color="ink", width=1.8)
    for s in (-1, 1):
        c.path([(x + 0.8 * s - 0.26, y - 0.1), (x + 0.8 * s, y + 0.35), (x + 0.8 * s + 0.26, y - 0.1)], color="ink", width=0.7)
        c.path([(x + 0.8 * s - 0.3, y - 0.1), (x + 0.8 * s + 0.3, y - 0.1)], color="ink", width=1.6)
        c.rounded_rect(x + 0.8 * s - 0.17, y - 0.08, x + 0.8 * s + 0.17, y + 0.14, 0.02, fill=tint(OUT, 0.5) if s > 0 else GREY, color="ink", width=0.7)


def dissolving(c, x, y):
    beaker(c, x, y - 0.6, 1.3, 1.2, 0.85)
    for dx, dy in ((-0.4, 0.1), (-0.1, -0.12), (0.25, 0.08), (0.42, -0.3), (-0.35, -0.38), (0.05, -0.42)):
        c.circle((x + dx, y + dy), 0.05, n=16, fill="ink", color=None)


def light(c, x, y):
    dial(c, x, y, None, 0.58)


def letters(c, x, y):
    words(c, x, y, r"\large " + named("R") + r" \normalsize or \large " + named("S"))


def enzyme(c, x, y):
    pts = [polar(a, 0.72) + (x - 0.1, y) for a in range(40, 321, 8)] + [polar(0, 0.05) + (x - 0.1, y)]
    c.path([tuple(p) for p in pts], closed=True, fill=tint("#15803D", 0.6), color="ink", width=0.9)
    c.path([(x + 0.25, y), (x + 0.75, y + 0.32), (x + 0.75, y - 0.32)], closed=True, fill=tint(OUT, 0.4), color="ink", width=0.8)


def smell(c, x, y):
    c.path([(x + 0.1, y + 0.65), (x + 0.42, y - 0.05), (x + 0.5, y - 0.3), (x + 0.3, y - 0.42), (x + 0.02, y - 0.38)], color="ink", width=1.6)
    c.circle((x + 0.2, y - 0.26), 0.05, n=16, fill="ink", color=None)
    for k in range(3):
        c.path([(x - 0.75 + 0.27 * k + 0.05 * math.sin(j), y - 0.65 + 0.07 * j) for j in range(7)], color="muted", width=1.2)


TILES = [("melting point", melting), ("boiling point", boiling), ("density", density), ("solubility in water", dissolving),
         ("way it turns light", light), ("letter", letters), ("speed with an enzyme", enzyme), ("smell", smell)]


@figure("o1-06-check-what-differs", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Eight tiles: melting point, boiling point, density, solubility in water, way it turns light, letter, speed with an enzyme, smell.")
def tiles(c):
    page(c, FULL, 2.5)
    for k, (name, draw) in enumerate(TILES):
        x, y = 1.7 + 3.36 * (k % 4), 4.9 - 3.15 * (k // 4)
        c.rounded_rect(x - 1.58, y - 1.55, x + 1.58, y + 1.3, 0.1, fill=tint("#64748B", 0.93), color="light", width=0.8, layer=0)
        draw(c, x, y + 0.15)
        words(c, x, y - 1.2, name)
    assert len(TILES) == 8
