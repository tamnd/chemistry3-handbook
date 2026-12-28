"""Shared by the figures of P10 Chapter 14: the tools of _p10_06, the colours of the three elements, a cow, a cloud, grass, soil, a tree and a mushroom, and the numbers of the chapter.

    cow(c, x, y, h)              a cow that grazes, seen from the side, with the feet on the height y and the height h of its back
    cloud(c, x, y, s)            a cloud with its middle at (x, y)
    grass(c, x0, x1, y)          blades of grass on the height y
    bars(c, x0, s, y, rows)      flat bars with a word on the left and a number on the right
"""

# names
from _p10_06 import (  # noqa: F401
    BACK, FILL, FULL, GREY, LINE, MAIN, MARK, PULL, RIGHT, STRUT, WRONG, arrow, block, cross, csv, curve, dot, figure, grid, hook, line, mark, math, os, page, panel, person, plot, powers, random, rect,
    ring, says, soft, table, tint, under, wave, words,
)
# end

IODINE, CAESIUM, STRONTIUM = "#7C3AED", "#B45309", "#1D4ED8"        # the three elements, always with their name
TESTS, NEW = "#475569", "#BE185D"                                  # the two springs, 1963 and 1986
GREEN, SOIL, SKY = "#4D7C0F", "#8B6B4A", "#94A3B8"
POTASSIUM, CALCIUM = "#0F766E", "#64748B"
CS137, CS134, SR90, I131 = 30.08, 2.0652, 28.91, 8.0252              # half-lives, years for the first three and days for iodine
RELEASED = {"1986": {"I": 1760, "Cs": 85, "Cs134": 47}, "2011": {"I": 120, "Cs": 10, "Cs134": 10}}     # PBq, UNSCEAR 2020/2021, Annex B


def left(t, half):
    return 2 ** (-t / half)


def shape(c, pts, colour, fill=0.6, width=1.1, layer=FILL, times=2):
    """A soft closed shape."""
    c.path(soft(pts, closed=True, times=times), closed=True, color=colour, width=width, fill=tint(colour, fill), layer=layer)


def cow(c, x, y, h=1.0, colour="#57534E"):
    """A cow that grazes to the left. x is the middle of its body."""
    def p(u, v):
        return x + h * u, y + h * v
    for u in (-0.62, -0.42, 0.5, 0.68):
        a, b = p(u, 0), p(u + 0.1, 0.55)
        rect(c, a[0], a[1], b[0], b[1], colour=colour, width=0.9, fill=tint(colour, 0.55), layer=FILL)
    c.path([p(0.86, 0.95), p(1.0, 0.7), p(0.98, 0.35)], color=colour, width=1.2, layer=FILL)
    shape(c, [p(-0.75, 0.45), p(-0.8, 0.95), p(0.0, 1.02), p(0.85, 1.05), p(0.92, 0.5), p(0.4, 0.4)], colour, 0.6)
    shape(c, [p(-0.6, 0.98), p(-0.65, 0.55), p(-1.05, 0.25), p(-1.35, 0.02), p(-1.5, 0.12), p(-1.3, 0.45), p(-1.0, 0.85)], colour, 0.55)
    c.segment(p(-1.12, 0.68), p(-1.32, 0.78), color=colour, width=1.6, layer=FILL)
    shape(c, [p(0.0, 0.7), p(0.15, 0.95), p(0.5, 0.9), p(0.4, 0.62)], colour, 0.15, width=0.6)
    shape(c, [p(0.3, 0.45), p(0.35, 0.28), p(0.5, 0.45)], colour, 0.8, width=0.7)


def cloud(c, x, y, s=1.0, colour=SKY, share=0.7):
    pts = [(-1.3, -0.35), (-1.45, 0.05), (-0.9, 0.3), (-0.55, 0.7), (0.1, 0.55), (0.55, 0.65), (0.95, 0.3), (1.45, 0.1), (1.35, -0.35), (0, -0.4)]
    shape(c, [(x + s * a, y + s * b) for a, b in pts], colour, share, times=3)


def grass(c, x0, x1, y, step=0.16, h=0.22, colour=GREEN):
    n = int((x1 - x0) / step)
    r = random.Random(14)
    for k in range(n + 1):
        x, d = x0 + k * step, r.uniform(-0.05, 0.05)
        c.segment((x, y), (x + d, y + h * r.uniform(0.7, 1.2)), color=colour, width=1.1, layer=FILL)


def rain(c, x0, x1, y0, y1, colour, n=14, seed=1):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0 + 0.2, y1)
        c.segment((x, y), (x - 0.06, y - 0.2), color=colour, width=1.2, layer=FILL)


def tree(c, x, y, h=1.6, colour="#3F6212"):
    rect(c, x - 0.05 * h, y, x + 0.05 * h, y + 0.25 * h, colour=SOIL, width=0.8, fill=tint(SOIL, 0.4), layer=FILL)
    for k in range(3):
        b, w = y + h * (0.18 + 0.24 * k), h * (0.3 - 0.07 * k)
        c.path([(x - w, b), (x + w, b), (x, b + 0.36 * h)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.55), layer=FILL)


def mushroom(c, x, y, h=0.6, colour="#92400E"):
    rect(c, x - 0.12 * h, y, x + 0.12 * h, y + 0.6 * h, colour=colour, width=0.8, fill=tint(colour, 0.85), layer=FILL)
    shape(c, [(x - 0.5 * h, y + 0.55 * h), (x - 0.4 * h, y + 0.9 * h), (x, y + 1.1 * h), (x + 0.4 * h, y + 0.9 * h), (x + 0.5 * h, y + 0.55 * h)], colour, 0.45)


def ion(c, x, y, r, name, colour, layer=MARK):
    """An ion as a disc with its name; r in cm."""
    c.circle((x, y), r, fill=tint(colour, 0.6), color=colour, width=1.2, layer=layer)
    words(c, x, y, name)


def bars(c, x0, s, y, rows, step=0.7, h=0.21, fmt="{:g}"):
    """rows of (word, value, colour, words behind the bar or None). s: cm for a unit."""
    for k, (t, v, colour, after) in enumerate(rows):
        yy = y - k * step
        rect(c, x0, yy - h, x0 + s * v, yy + h, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        words(c, x0 - 0.2, yy, t, pos="left")
        words(c, x0 + s * v + 0.12, yy, after or fmt.format(v), pos="right")


assert 0.39 < left(40.7, CS137) < 0.395 and round(left(80, I131), 3) == 0.001
