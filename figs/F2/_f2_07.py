"""Shared by the figures of F2, Chapter 7: a glass funnel with its paper in section, sand, clips, and the parts of a suction filter.

A drawing is in centimetres of the real thing. A funnel opens by 60 degrees, as a circle of paper does that is folded twice.
"""

import math
import random

from _f2_04 import PUSH, SOLID, STEEL, WATER, display, grains, heap, tint  # noqa: F401
from _f2_05 import DEEP, GOOD, PALE, falling, rod  # noqa: F401

SAND = SOLID
PAPER = "#7A7A7A"
HALF = 30.0                       # half of the opening of the cone, in degrees
SIN, COS, TAN = math.sin(math.radians(HALF)), math.cos(math.radians(HALF)), math.tan(math.radians(HALF))
assert abs(SIN - 0.5) < 1e-12     # a circle that loses half of its rim makes this cone


def cone(at, high, low=0.0, inset=0.0):
    """The section of the cone between two heights over its tip, moved up by `inset` along the axis."""
    x, y = at
    y += inset
    return [(x - low * TAN, y + low), (x + low * TAN, y + low), (x + high * TAN, y + high), (x - high * TAN, y + high)]


def funnel(c, at, side=6.5, stem=5.0, r=0.4, paper=5.5, layers=True, cut=1):
    """A funnel with the tip of its cone at `at`, with a stem that is cut off slantwise. The paper is as long as its radius."""
    x, y = at
    top, neck = side * COS, r / TAN
    for s in (-1, 1):
        end = y - stem - (0.45 if s == cut else 0)
        c.path([(x + s * side * SIN, y + top), (x + s * r, y + neck), (x + s * r, end)], width=1.2, color=STEEL)
    c.segment((x - r, y - stem - (0.45 if cut == -1 else 0)), (x + r, y - stem - (0.45 if cut == 1 else 0)), width=1.2, color=STEEL)
    if paper:
        for s in (-1, 1):
            for k in range(3 if layers and s == -1 else 1):
                d = 0.28 + 0.13 * k
                c.segment((x, y + 2 * d), (x + s * paper * SIN, y + 2 * d + paper * COS), color=PAPER, width=1.1)
    return y + top


def dots(c, inside, box, n, r=0.09, seed=7, colour=SAND, gap=None):
    """Grains at random in a region: inside(x, y) says whether a place is in it. No two of them overlap."""
    rnd, put, tries = random.Random(seed), [], 0
    gap = 2.05 * r if gap is None else gap
    while len(put) < n and tries < 60000:
        tries += 1
        p = (rnd.uniform(box[0], box[1]), rnd.uniform(box[2], box[3]))
        if inside(*p) and all(math.dist(p, q) > gap for q in put):
            put.append(p)
    for p in put:
        c.circle(p, r, fill=tint(colour, 0.35), color=colour, width=0.4)
    return put


def bed(c, at, high, inset=0.65, r=0.1, n=400, seed=7, colour=SAND):
    """A bed of grains in the paper, up to a height over the tip."""
    x, y = at
    c.path(cone(at, high, inset=inset), closed=True, color=None, fill=tint(colour, 0.72))
    dots(c, lambda a, b: abs(a - x) < (b - y - inset) * TAN - 1.2 * r, (x - high * TAN, x + high * TAN, y + inset, y + inset + high), n, r, seed, colour)


def clip(c, at, size=1.0, angle=0.0, colour="#4A5560"):
    """A paper clip, 3 cm long at size 1."""
    a = math.radians(angle)
    pts = [(0.35, 0.9), (0.35, 2.4), (0.0, 2.75), (-0.35, 2.4), (-0.35, 0.35), (0.05, -0.05), (0.5, 0.35), (0.5, 2.1), (0.2, 2.35), (-0.12, 2.1), (-0.12, 0.8)]
    c.path([(at[0] + size * (u * math.cos(a) - (v - 1.35) * math.sin(a)), at[1] + size * (u * math.sin(a) + (v - 1.35) * math.cos(a))) for u, v in pts],
           color=colour, width=1.1, smooth=True)


def beaker(c, at, w=6.0, h=6.5, level=0.0, fill=DEEP):
    """A beaker of any size, with its lip on both sides."""
    x, y = at
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, color=None, fill=fill)
        c.segment((x - w / 2, y + level), (x + w / 2, y + level), color=WATER, width=0.8)
    c.path([(x - w / 2 - 0.25, y + h + 0.15), (x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x + w / 2 + 0.25, y + h + 0.15)], width=1.1)


def mark(c, p, words, colour=PUSH, r=0.55):
    """A number in a ring."""
    c.circle(p, r, fill="white", color=colour, width=1.0)
    c.text(p, words, color=colour, gap=0, size="small")


def pointer(c, words, at, to, pos="right", color="ink"):
    """A word with a thin line to the thing it names."""
    c.segment(at, to, color="muted", width=0.6)
    c.text(at, words, pos=pos, gap=2, size="small", color=color)


def flask(c, at, w=8.0, h=10.5, neck=1.5, level=2.0, thick=0.35, fill=DEEP, arm=True):
    """A filter flask in section with its thick wall. Gives the end of the side arm and the height of the mouth."""
    x, y = at
    out = [(neck, h), (neck, h - 2.2), (w / 2, 0.9), (w / 2 - 0.6, 0), (0, 0)]
    inner = [(neck - thick, h), (neck - thick, h - 2.3), (w / 2 - thick - 0.05, 1.0), (w / 2 - thick - 0.55, thick), (0, thick)]
    k = (level - 1.0) / (h - 2.3 - 1.0)
    r = (w / 2 - thick - 0.05) + k * ((neck - thick) - (w / 2 - thick - 0.05))
    if level:
        c.path([(x - r, y + level), (x - inner[2][0], y + 1.0), (x - inner[3][0], y + thick), (x + inner[3][0], y + thick), (x + inner[2][0], y + 1.0), (x + r, y + level)],
               closed=True, color=None, fill=fill)
        c.segment((x - r, y + level), (x + r, y + level), color=WATER, width=0.8)
    c.path([(x - a, y + b) for a, b in out] + [(x + a, y + b) for a, b in reversed(out)] + [(x + a, y + b) for a, b in inner] + [(x - a, y + b) for a, b in reversed(inner)],
           closed=True, fill=tint(STEEL, 0.62), width=0.8)
    if arm:                                                 # the side arm is a hole in the wall
        c.path([(x + neck - thick - 0.06, y + h - 1.5), (x + neck + 2.0, y + h - 1.5), (x + neck + 2.0, y + h - 0.9), (x + neck - thick - 0.06, y + h - 0.9)], closed=True, fill="white", color=None)
        for z in (1.5, 0.9):
            c.segment((x + neck - thick, y + h - z), (x + neck + 2.0, y + h - z), width=0.9)
    return (x + neck + 2.0, y + h - 1.2), y + h


def plate_funnel(c, at, w=5.5, h=3.4, stem=5.2, cake=0.6, wet=0.0):
    """A funnel with a flat plate full of holes, a disc of paper and a cake on it; the ring of rubber is at `at`."""
    x, y = at
    base = y + 1.4
    if wet:
        c.path([(x - w / 2, base + 0.2), (x + w / 2, base + 0.2), (x + w / 2, base + 0.2 + wet), (x - w / 2, base + 0.2 + wet)], closed=True, color=None, fill=DEEP)
    if cake:
        c.path([(x - w / 2, base + 0.2), (x + w / 2, base + 0.2), (x + w / 2, base + 0.2 + cake), (x - w / 2, base + 0.2 + cake)], closed=True, color=None, fill=tint(SAND, 0.45))
    for s in (-1, 1):
        c.path([(x + s * w / 2, base + h), (x + s * w / 2, base - 0.3), (x + s * 0.55, y + 0.3), (x + s * 0.45, y - stem)], width=1.2, color=STEEL)
    c.path([(x - w / 2, base), (x + w / 2, base)], width=2.0, color=STEEL, dash="dotted")
    c.segment((x - w / 2 + 0.1, base + 0.18), (x + w / 2 - 0.1, base + 0.18), width=1.3, color=PAPER)
    c.path([(x - 1.75, y + 0.35), (x - 0.62, y + 0.35), (x - 0.52, y - 0.9), (x - 1.12, y - 0.9)], closed=True, fill="#444444", color=None)
    c.path([(x + 1.75, y + 0.35), (x + 0.62, y + 0.35), (x + 0.52, y - 0.9), (x + 1.12, y - 0.9)], closed=True, fill="#444444", color=None)
    return base


def hose(c, pts, width=3.0, colour="#8C6D62"):
    """A hose along a smooth line."""
    c.path(pts, color=colour, width=width, smooth=True)


def water_pump(c, at, on=True, handle=True):
    """A tap with a water pump screwed under it. `at` is the middle of the pump; gives the end of its side arm, on the left."""
    x, y = at
    c.path([(x + 3.0, y + 4.6), (x, y + 4.6), (x, y + 2.6)], color=STEEL, width=6.0)
    if handle:
        turn = 0.0 if on else 1.0                            # an open tap has its handle along the pipe
        c.segment((x + 1.6, y + 4.9), (x + 1.6, y + 5.6), color=STEEL, width=2.5)
        c.segment((x + 0.7 + 0.45 * turn, y + 5.7 - 0.5 * turn), (x + 2.5 - 0.45 * turn, y + 5.7 + 0.5 * turn), color=PUSH if turn else GOOD, width=3.0)
    c.path([(x - 0.7, y + 2.6), (x + 0.7, y + 2.6), (x + 0.7, y + 0.6), (x + 0.35, y - 0.4), (x + 0.35, y - 3.2), (x - 0.35, y - 3.2), (x - 0.35, y - 0.4), (x - 0.7, y + 0.6)],
           closed=True, fill="white", width=1.0)
    if on:
        c.path([(x - 0.13, y + 2.5), (x + 0.13, y + 2.5), (x + 0.2, y - 5.6), (x - 0.2, y - 5.6)], closed=True, fill=WATER, color=None)
    c.path([(x - 0.7, y + 1.0), (x - 1.9, y + 1.0), (x - 1.9, y + 1.5), (x - 0.7, y + 1.5)], closed=True, fill="white", width=0.9)
    return x - 1.9, y + 1.25
