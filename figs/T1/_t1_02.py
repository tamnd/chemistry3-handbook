"""Shared by the figures of T1, Chapter 2: the jug, the tap, the clock, the loaf, and bars that are cut into shares. All in
centimetres. The jug stands for an amount and the tap for a flow in the whole chapter."""

import math

from _t1 import BACK, FILL, GREY, MAIN, WATER, tint, words

METAL = "#9AA3AF"
DRY = "#8A6D3B"                 # what is dry: bread, grass
GRASS = "#4D7C0F"
PALE = tint(WATER, 0.72)


def jug(c, x, y, w=1.9, h=2.3, level=0.6, marks=4, colour=WATER):
    """A measuring jug with its lower left corner at (x, y). level is the filled share of its height."""
    t = 0.08 * w                                                       # the walls lean outwards
    left = lambda v: x + t * (1 - v)
    right = lambda v: x + w - t * (1 - v)
    if level > 0:
        c.path([(left(0), y), (right(0), y), (right(level), y + level * h), (left(level), y + level * h)], closed=True, color=None,
               fill=tint(colour, 0.7), layer=BACK)
        c.segment((left(level), y + level * h), (right(level), y + level * h), color=colour, width=1.0, layer=FILL)
    c.path([(x - 0.18, y + h + 0.08), (left(0.93), y + 0.93 * h), (left(0), y), (right(0), y), (right(1), y + h)], width=1.1)
    c.path([(right(0.85), y + 0.85 * h), (x + w + 0.45, y + 0.8 * h), (x + w + 0.42, y + 0.3 * h), (right(0.22), y + 0.22 * h)], width=1.1)
    for k in range(1, marks + 1):
        v = 0.2 * k * 4 / marks
        c.segment((right(v) - 0.42, y + v * h), (right(v) - 0.08, y + v * h), width=0.7)


def tap(c, x, y, s=1.0, wall=1.6):
    """A kitchen tap whose mouth is at (x, y). It comes from the right, from a wall that is `wall` away."""
    r = 0.17 * s
    c.path([(x - r, y), (x - r, y + 0.55 * s), (x + 0.15 * s, y + 0.9 * s), (x + wall * s, y + 0.9 * s), (x + wall * s, y + 0.5 * s),
            (x + 0.32 * s, y + 0.5 * s), (x + r, y + 0.4 * s), (x + r, y)], closed=True, fill=tint(METAL, 0.45), width=1.0)
    c.path([(x + 0.75 * s, y + 0.9 * s), (x + 0.75 * s, y + 1.15 * s), (x + 1.0 * s, y + 1.15 * s), (x + 1.0 * s, y + 0.9 * s)], closed=True,
           fill=tint(METAL, 0.3), width=1.0)
    c.path([(x + 0.4 * s, y + 1.15 * s), (x + 1.35 * s, y + 1.15 * s), (x + 1.35 * s, y + 1.32 * s), (x + 0.4 * s, y + 1.32 * s)], closed=True,
           fill=tint(METAL, 0.3), width=1.0)


def stream(c, x, y0, y1, r=0.12):
    """Falling water from y1 down to y0."""
    c.path([(x - r, y1), (x - 0.8 * r, y0), (x + 0.8 * r, y0), (x + r, y1)], closed=True, color=WATER, width=0.7, fill=PALE, layer=FILL)


def clock(c, x, y, r=0.75, part=1 / 6, hand=True):
    """A stopwatch. The wedge is the share of the round that has gone by."""
    c.circle((x, y), r, width=1.2, fill="white")
    c.path([(x - 0.12, y + r), (x - 0.12, y + r + 0.17), (x + 0.12, y + r + 0.17), (x + 0.12, y + r)], width=1.1, closed=True, fill=tint(GREY, 0.6))
    pts = [(x, y)] + [(x + 0.82 * r * math.sin(2 * math.pi * part * k / 24), y + 0.82 * r * math.cos(2 * math.pi * part * k / 24)) for k in range(25)]
    c.path(pts, closed=True, color=None, fill=tint(GREY, 0.75), layer=FILL)
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + 0.82 * r * math.sin(a), y + 0.82 * r * math.cos(a)), (x + 0.95 * r * math.sin(a), y + 0.95 * r * math.cos(a)), width=0.7)
    if hand:
        a = 2 * math.pi * part
        c.segment((x, y), (x + 0.75 * r * math.sin(a), y + 0.75 * r * math.cos(a)), width=1.4)


def bar(c, x, y, w, h, parts, layer=FILL):
    """A bar from x to x + w, cut into the shares `parts`: (share, colour, words or None). The shares add up to 1."""
    assert abs(sum(p[0] for p in parts) - 1) < 1e-6
    at = x
    for share, colour, text in parts:
        c.path([(at, y), (at + share * w, y), (at + share * w, y + h), (at, y + h)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.65),
               layer=layer)
        if text:
            words(c, at + share * w / 2, y + h / 2, text)
        at += share * w
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=1.0, layer=MAIN)


def loaf(c, x, y, w=2.6, h=1.5, wet=0.38):
    """A loaf, cut open: the lower part `wet` of its area is drawn as its water. The shape is a box with a round top."""
    top = [(x + w / 2 + w / 2 * math.cos(math.pi * k / 40), y + 0.62 * h + 0.38 * h * math.sin(math.pi * k / 40)) for k in range(41)]
    c.path([(x, y), (x + w, y), *top], closed=True, color=DRY, width=1.3, fill=tint(DRY, 0.7))
    return top


def card(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A sheet of paper or a panel, with a title at its upper edge."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=1.0, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.3, title)


def cross(c, x0, y0, x1, y1):
    """The mark of a wrong idea: two grey strokes."""
    c.segment((x0, y0), (x1, y1), color=GREY, width=1.6)
    c.segment((x0, y1), (x1, y0), color=GREY, width=1.6)
