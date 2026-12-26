"""Shared by the figures of F6, Chapter 4: candles, logs, bars of tin, closed glasses, plants and the numbers of the gain.
All places are in centimetres. The desk, the bell, the balance and the cards are those of Chapter 5.

    candle(c, x, y, 1.2, lit=True)                  a candle that stands at (x, y)
    glass(c, x, y, 0.8, "sealed", skin=True)        a round glass with a neck; tin lies in it
    marks(c, [(x, y), ...])                         the grey marks of phlogiston, an idea and nothing that one sees
"""

from _f6_05 import (
    CREAM, FIRE, FULL, GLASS, GREY, INK, LAVOISIER, METAL, PAULZE, PRIESTLEY, RED, SLIP, SOURCE, STRUT, TODAY, W, WATER, WIDE, WOOD, balance, bell,
    box, card, ch, desk, dot, figure, heap, math, mouse, page, particles, photo, say, sheet, smooth, strip, tint, today, when,
)

LEAF, POWDER, COAL, SULFUR = "#3F7D3A", "#B9B2A3", "#3B3B3F", "#C9A400"
OXYGEN = "#DC2626"
MASS = {"O": 15.999, "Sn": 118.71, "Pb": 207.2, "Fe": 55.845, "Mg": 24.305, "Zn": 65.38}


def gain(metal, n, m):
    """The full gain of a metal in percent when n atoms of it take m atoms of oxygen."""
    return 100 * m * MASS["O"] / (n * MASS[metal])


def flame(c, x, y, h):
    """A flame with its foot at (x, y)."""
    w = 0.34 * h
    c.polygon(smooth([(x, y), (x + w, y + 0.3 * h), (x + 0.45 * w, y + 0.68 * h), (x, y + h), (x - 0.45 * w, y + 0.68 * h), (x - w, y + 0.3 * h), (x, y)]),
              color=FIRE, fill=tint(FIRE, 0.45), width=0.9)
    c.polygon(smooth([(x, y + 0.08 * h), (x + 0.4 * w, y + 0.3 * h), (x, y + 0.6 * h), (x - 0.4 * w, y + 0.3 * h), (x, y + 0.08 * h)]), color=None, fill=tint(FIRE, 0.85))


def candle(c, x, y, h=1.2, w=0.36, lit=True, f=0.62):
    """A candle that stands at (x, y); without a flame it has a thread of smoke."""
    box(c, x - w / 2, y, x + w / 2, y + h, "#FBF6E6", WOOD, 0.9)
    c.segment((x, y + h), (x, y + h + 0.16), color=INK, width=1.3)
    if lit:
        flame(c, x, y + h + 0.1, f)
    else:
        c.path(smooth([(x, y + h + 0.2), (x + 0.09, y + h + 0.36), (x - 0.07, y + h + 0.54), (x + 0.07, y + h + 0.72)]), color=GREY, width=0.9)


def log(c, x, y, w=1.5, h=0.5):
    """A log that lies on the height y, with its middle at x."""
    r = h / 2
    c.polygon([(x - w / 2, y), (x + w / 2 - 0.1, y), (x + w / 2 - 0.1, y + h), (x - w / 2, y + h)], color=WOOD, fill=tint(WOOD, 0.45), width=1.0)
    for k, v in enumerate((0.3, 0.55, 0.78)):
        c.segment((x - 0.4 * w + 0.1 * k, y + v * h), (x + (0.18 + 0.05 * k) * w, y + v * h), color=WOOD, width=0.6)
    end = lambda q: [(x + w / 2 - 0.1 + 0.55 * q * r * math.cos(math.pi * k / 16), y + r + q * r * math.sin(math.pi * k / 16)) for k in range(33)]
    c.polygon(end(1), color=WOOD, fill=tint(WOOD, 0.75), width=1.0)
    c.path(end(0.55), color=WOOD, width=0.6)


def ingot(c, x, y, w=1.2, h=0.36, colour=METAL):
    """A bar of metal that lies on the height y, with its middle at x."""
    d = 0.2
    a, b = x - w / 2, x + w / 2 - d
    c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], color=colour, fill=tint(colour, 0.45), width=1.0)
    c.polygon([(a, y + h), (b, y + h), (b + d, y + h + 0.6 * d), (a + d, y + h + 0.6 * d)], color=colour, fill=tint(colour, 0.8), width=1.0)
    c.polygon([(b, y), (b + d, y + 0.6 * d), (b + d, y + h + 0.6 * d), (b, y + h)], color=colour, fill=tint(colour, 0.2), width=1.0)


def glass(c, x, y, r, neck="sealed", skin=False, inside="#F4F9FC", tin=True):
    """A round glass with a neck that goes up; (x, y) is the middle of the ball. "sealed" has a point of melted glass at the top,
    "open" has the point broken off. Tin lies in it, and skin puts the white powder on the tin. Gives the top of the neck."""
    n, top = 0.16 * r + 0.04, y + 2.15 * r
    a = math.asin(n / r)
    ball = [(x + r * math.sin(a + (2 * math.pi - 2 * a) * k / 60), y + r * math.cos(a + (2 * math.pi - 2 * a) * k / 60)) for k in range(61)]
    end = [(x - n, top - 0.25), (x - 0.02, top), (x + 0.02, top), (x + n, top - 0.25)] if neck == "sealed" else [(x - n, top - 0.3), (x - 0.3 * n, top - 0.4), (x + 0.4 * n, top - 0.25), (x + n, top - 0.36)]
    line = [*ball, end[0], *end[1:], ball[0]]
    c.polygon(line, color=None, fill=inside)
    if tin:
        low = -0.55
        t0 = math.asin(low)
        c.polygon([(x + 0.97 * r * math.cos(t), y + 0.97 * r * math.sin(t)) for t in [math.pi - t0 + (math.pi + 2 * t0) * k / 24 for k in range(25)]], color=METAL, fill=tint(METAL, 0.35), width=0.8)
        if skin:
            u = math.cos(t0) * r * 0.9
            c.polygon(smooth([(x - u, y + low * r), (x - 0.5 * u, y + low * r + 0.17 * r), (x, y + low * r + 0.1 * r), (x + 0.5 * u, y + low * r + 0.18 * r), (x + u, y + low * r)]),
                      color=POWDER, fill="white", width=1.0)
    c.path([*ball, end[0], *end[1:], ball[0]] if neck == "sealed" else [end[-1], *ball, end[0]], color=GLASS, width=1.3)
    if neck != "sealed":
        c.path(end, color=GLASS, width=1.0)
    return x, top


def marks(c, places, r=0.065):
    """The grey marks of phlogiston."""
    for x, y in places:
        c.polygon([(x, y + 1.3 * r), (x + 1.3 * r, y), (x, y - 1.3 * r), (x - 1.3 * r, y)], color=GREY, fill=tint(GREY, 0.45), width=0.7)


def leaf(c, x, y, a, s, colour=LEAF):
    """A leaf that starts at (x, y) and points along the angle a in degrees; s is its length."""
    u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
    p = lambda t, q: (x + s * (t * u - q * v), y + s * (t * v + q * u))
    c.polygon(smooth([p(0, 0), p(0.35, 0.2), p(0.75, 0.14), p(1, 0), p(0.75, -0.14), p(0.35, -0.2), p(0, 0)]), color=colour, fill=tint(colour, 0.55), width=0.8)
    c.segment(p(0, 0), p(0.8, 0), color=colour, width=0.5)


def plant(c, x, y, h=1.4, colour=LEAF):
    """A sprig with three pairs of leaves and one at the top."""
    c.segment((x, y), (x, y + 0.8 * h), color=colour, width=1.6)
    for k in range(3):
        v, s = y + h * (0.2 + 0.22 * k), h * (0.42 - 0.07 * k)
        leaf(c, x, v, 32, s, colour)
        leaf(c, x, v, 148, s, colour)
    leaf(c, x, y + 0.76 * h, 90, 0.26 * h, colour)


def horse(c, x, y, s=1.0, colour="#7A5C43"):
    """A horse seen from the side, with the head to the left. The feet stand at y, and the middle of the body is at x."""
    p = lambda pts: [(x + s * u, y + s * v) for u, v in pts]
    for u in (-0.55, -0.38, 0.5, 0.68):
        c.path(p([(u, 0.75), (u + 0.02, 0.4), (u - 0.02, 0)]), color=colour, width=2.6 * s)
    body = [(-0.72, 0.98), (-0.62, 0.66), (0, 0.6), (0.62, 0.64), (0.82, 0.92), (0.66, 1.2), (0.1, 1.16), (-0.32, 1.22), (-0.62, 1.55), (-0.82, 1.88), (-1.0, 1.8),
            (-1.34, 1.42), (-1.28, 1.28), (-1.12, 1.3), (-0.94, 1.42), (-0.8, 1.3), (-0.72, 0.98)]
    c.polygon(smooth(p(body)), color=colour, fill=tint(colour, 0.5), width=1.0)
    c.path(p([(-0.36, 1.26), (-0.62, 1.6), (-0.8, 1.9)]), color=colour, width=2.6 * s)
    c.path(smooth(p([(0.8, 1.05), (1.0, 0.85), (0.98, 0.5)])), color=colour, width=2.4 * s)
    c.circle((x - 1.02 * s, y + 1.62 * s), 0.035 * s, n=10, color=INK, fill=INK)


def weight(c, x, y, s=0.4):
    """A small weight with a knob on the height y."""
    c.polygon([(x - s / 2, y), (x + s / 2, y), (x + 0.4 * s, y + 0.8 * s), (x - 0.4 * s, y + 0.8 * s)], color=WOOD, fill=tint(SULFUR, 0.45), width=0.9)
    c.circle((x, y + 0.93 * s), 0.16 * s, n=16, color=WOOD, fill=tint(SULFUR, 0.45), width=0.9)


def grid(c, xs, ys, rows, head=None, size="footnotesize", lead=0.4, colours=None, ground=None):
    """A table: xs are the left edges of the columns and the right end, ys the lower edges of the rows from the top down with the
    top first. rows holds lists of words; a word can be a list of lines."""
    all_rows = ([head] if head else []) + list(rows)
    for k, row in enumerate(all_rows):
        a, b = ys[k], ys[k + 1]
        if head and k == 0:
            box(c, xs[0], b, xs[-1], a, tint(ground or SOURCE, 0.85), None)
        elif k % 2 == 0:
            box(c, xs[0], b, xs[-1], a, tint(GREY, 0.94), None)
        for q, cell in enumerate(row):
            lines = [cell] if isinstance(cell, str) else cell
            words = [rf"\textbf{{{w}}}" for w in lines] if (head and k == 0) else lines
            say(c, xs[q] + 0.15, (a + b) / 2 + lead * (len(lines) - 1) / 2, words, pos="right", size=size, lead=lead, color=(colours or {}).get(q, INK) if not (head and k == 0) else INK)
    c.segment((xs[0], ys[0]), (xs[-1], ys[0]), color=GREY, width=0.8)
    c.segment((xs[0], ys[-1]), (xs[-1], ys[-1]), color=GREY, width=0.8)


__all__ = ["COAL", "CREAM", "FIRE", "FULL", "GLASS", "GREY", "INK", "LAVOISIER", "LEAF", "MASS", "METAL", "OXYGEN", "PAULZE", "POWDER", "PRIESTLEY",
           "RED", "SLIP", "SOURCE", "STRUT", "SULFUR", "TODAY", "W", "WATER", "WIDE", "WOOD", "balance", "bell", "box", "candle", "card", "ch",
           "desk", "dot", "figure", "flame", "gain", "glass", "grid", "heap", "horse", "ingot", "leaf", "log", "marks", "math", "mouse", "page",
           "particles", "photo", "plant", "say", "sheet", "smooth", "strip", "tint", "today", "weight", "when"]
