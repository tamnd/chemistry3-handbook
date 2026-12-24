"""Shared by the figures of T1, Chapter 3: the scale, a small plot, a sink, a lock and a key, a drop, and the free count at a
line. All in centimetres."""

import math

from _t1 import BACK, FILL, GREY, LINE, MAIN, MARK, WATER, tint, words
from _t1_02 import DRY, METAL, PALE, loaf

INK = "#1b1b1b"


def scale(c, x, y, text, w=3.2):
    """A kitchen scale with its lower left corner at (x, y). Its plate is at the height y + 0.85, which it gives back."""
    c.path([(x + 0.1, y), (x + w - 0.1, y), (x + w - 0.3, y + 0.6), (x + 0.3, y + 0.6)], closed=True, width=1.1, fill=tint(METAL, 0.5))
    c.path([(x, y + 0.7), (x + w, y + 0.7), (x + w, y + 0.85), (x, y + 0.85)], closed=True, width=1.0, fill=tint(METAL, 0.3))
    c.path([(x + w / 2 - 0.12, y + 0.6), (x + w / 2 - 0.12, y + 0.7)], width=1.0)
    c.path([(x + w / 2 + 0.12, y + 0.6), (x + w / 2 + 0.12, y + 0.7)], width=1.0)
    c.path([(x + w / 2 - 0.75, y + 0.09), (x + w / 2 + 0.75, y + 0.09), (x + w / 2 + 0.75, y + 0.51), (x + w / 2 - 0.75, y + 0.51)], closed=True, width=0.8,
           fill="white")
    words(c, x + w / 2, y + 0.3, text)
    return y + 0.85


def crumb(c, x, y, w, h, n=9, seed=2):
    """The holes of a cut loaf."""
    import random
    r = random.Random(seed)
    spots = []
    while len(spots) < n:
        p = (x + r.uniform(0.12, 0.88) * w, y + r.uniform(0.14, 0.72) * h, r.uniform(0.045, 0.09))
        if all(math.dist(p[:2], q[:2]) > 0.3 for q in spots):
            spots.append(p)
            c.circle(p[:2], p[2], color=DRY, width=0.7, fill="white")


def bread(c, x, y, w=2.6, h=1.5, seed=2):
    loaf(c, x, y, w, h)
    crumb(c, x, y, w, h, seed=seed)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - 0.78, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.05, y1 + 0.55, ylabel, pos="right" if x0 < 2.2 else "center", colour="mutedtext")
    return at


def lock(c, x, y, s=0.5, open_=False, colour=GREY, text=""):
    """A padlock with the middle of its body at (x, y)."""
    r, up = 0.55 * s, 0.35 * s if not open_ else 0.75 * s
    arc = [(x + r * math.cos(math.pi * k / 20), y + 0.6 * s + up + r * math.sin(math.pi * k / 20)) for k in range(21)]
    c.path([(x + r, y + (0.6 if not open_ else 0.6) * s), *arc, (x - r, y + 0.6 * s + (0 if not open_ else up * 0.7))], width=1.8, color=colour)
    c.path([(x - 0.85 * s, y - 0.65 * s), (x + 0.85 * s, y - 0.65 * s), (x + 0.85 * s, y + 0.65 * s), (x - 0.85 * s, y + 0.65 * s)], closed=True, width=1.1,
           color=colour, fill=tint(colour, 0.75))
    if text:
        c.label((x, y), text, pos="center", gap=0)
    else:
        c.circle((x, y + 0.1 * s), 0.13 * s, fill=colour, color=colour)
        c.segment((x, y + 0.1 * s), (x, y - 0.3 * s), color=colour, width=1.6)


def key(c, x, y, s=0.5, colour="#1D4ED8", text=""):
    """A key that points to the right. The middle of its ring is at (x, y)."""
    c.circle((x, y), 0.48 * s, color=colour, width=1.8, fill="white", layer=FILL)
    c.segment((x + 0.48 * s, y), (x + 2.0 * s, y), color=colour, width=2.0)
    for d in (1.55, 1.95):
        c.segment((x + d * s, y), (x + d * s, y - 0.35 * s), color=colour, width=2.0)
    if text:
        words(c, x + 2.2 * s, y, text, pos="right")


def pot(c, x, y, w=1.7, h=1.2, level=0.6, lid=False, colour=WATER):
    """An open pot with its lower left corner at (x, y)."""
    if level:
        c.path([(x, y), (x + w, y), (x + w, y + level * h), (x, y + level * h)], closed=True, color=None, fill=tint(colour, 0.7), layer=BACK)
        c.segment((x, y + level * h), (x + w, y + level * h), color=colour, width=1.0, layer=FILL)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.4)
    for a, b in ((x, -1), (x + w, 1)):
        c.segment((a, y + 0.75 * h), (a + 0.25 * b, y + 0.75 * h), width=2.2)
    if lid:
        c.path([(x - 0.05, y + h), (x + w + 0.05, y + h)], width=2.2)


def box_lid(c, x, y, w, h):
    """A food box with its lid on."""
    c.path([(x, y + h), (x + 0.12, y), (x + w - 0.12, y), (x + w, y + h)], closed=True, width=1.1, fill=tint(WATER, 0.93), layer=BACK)
    c.path([(x - 0.1, y + h), (x + w + 0.1, y + h), (x + w + 0.1, y + h + 0.16), (x - 0.1, y + h + 0.16)], closed=True, width=1.1, fill=tint(WATER, 0.55))


def free(c, x, y, n, r=0.3):
    """The free count at a line: a ring with a number. It is filled when nothing is free."""
    c.circle((x, y), r, color=LINE, width=1.3, fill=tint(LINE, 0.65) if n == 0 else "white", layer=MARK)
    c.label((x, y), str(n), pos="center", math=False, gap=0)


def beside(c, x, y, lines, colour="ink"):
    """The words of a stream that runs along the page: the first line above it, the others below it."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        words(c, x, y + 0.27 if k == 0 else y - 0.27 - 0.4 * (k - 1), t, colour=colour)


def block(c, x, y, text, w=1.7, h=1.2):
    """The box of a plant with its middle at (x, y)."""
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, width=1.1, fill=tint(GREY, 0.88))
    words(c, x, y, text)


def unit(c, x, y, text, ins, outs, up=None, w=1.7, h=1.5, reach=2.15, line=True, pad=0.22, gap=0.8):
    """One box with its middle at (x, y). ins and outs are lists of words for the streams from the left and to the right, up is
    the words of the water that leaves at the top."""
    from _t1 import GONE, arrow, dotted_box
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, width=1.1, fill=tint(GREY, 0.88))
    words(c, x, y, text)
    for side, streams in ((-1, ins), (1, outs)):
        n = len(streams)
        for k, t in enumerate(streams):
            v = y + ((n - 1) / 2 - k) * gap
            a, b = x + side * (w / 2 + reach), x + side * w / 2
            arrow(c, [(a, v), (b, v)] if side < 0 else [(b, v), (a, v)])
            beside(c, x + side * (w / 2 + pad + 0.05 + (reach - pad) / 2), v, t)
    if up:
        arrow(c, [(x, y + h / 2), (x, y + h / 2 + 0.95)], "gone")
        words(c, x + 0.2, y + h / 2 + 0.75, up, pos="right")
    if line:
        dotted_box(c, x - w / 2 - pad, y - h / 2 - pad, x + w / 2 + pad, y + h / 2 + pad)


__all__ = ["BACK", "DRY", "FILL", "GREY", "INK", "LINE", "MAIN", "MARK", "METAL", "PALE", "WATER", "beside", "block", "box_lid", "bread", "crumb", "free", "key", "lock", "plot", "pot",
           "scale", "unit"]
