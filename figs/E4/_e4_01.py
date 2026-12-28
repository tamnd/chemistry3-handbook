"""Shared by the figures of E4, Chapter 1: the page in centimetres, the colours of the volume, words, cut planets, axes and marks.

    page(c, FULL, 3.0)
    planet(c, 3.0, 4.0, 2.5, 0.546)            a cut planet whose core has 0.546 of the radius
    at = plot(c, (1.6, 1.2, 9.0, 6.4), (0, 60), (0, 100), (0, 20, 40, 60), (0, 50, 100), "share in percent", "iron in percent")

The colours (docs/plan/volumes/E4.md): what likes rock is green, what likes iron violet, what likes sulfur yellow, what likes the air blue.
A measured point is a filled dot, an invented one an open ring, a computed one a small square, and a model is a line with the word "model".
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

ROCK, IRON, SULFUR, AIR = "#3F7D4E", "#6D4AA8", "#A67C00", "#2F6FB3"
CRUST, MELT, STONE = "#7A5C3E", "#C2570C", "#8A8478"
GREY, LINE, PALE = "#6B7280", "#374151", "#D6D8DD"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our", "simulated", "not")

EARTH = 6371.0                       # mean radius in km
CORE, INNER = 3481.0, 1220.0         # radius of the core and of the inner core in km
MEAN = 5513.0                        # mean density in kg/m3
TURN = 0.3307                        # turning number of the Earth
SHARE = 0.325                        # share of the mass that is in the core


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.42, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def left(c, x, y, lines, colour="ink", line=0.42):
    """Lines that begin at x."""
    words(c, x, y, lines, pos="right", colour=colour, line=line, gap=0)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",;:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def card(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A pale card with round corners, and its title at the top."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.35, title)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width, layer=MARK)


def hook(c, x, y, r=0.2, colour=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width, layer=MARK)


def arrow(c, p, q, colour=LINE, width=1.4, layer=MAIN, dash="solid"):
    c.path([p, q], arrow="->", color=colour, width=width, layer=layer, dash=dash)


def lead(c, p, q):
    """A thin line from a word to its thing."""
    c.segment(p, q, color=GREY, width=0.6, layer=MARK)


def blob(x, y, rx, ry, rng, rough=0.08, n=48):
    """The outline of a stone: a round line that is a little uneven."""
    waves = [(k, rng.uniform(0, 2 * math.pi), rng.uniform(0.3, 1) / k**0.6) for k in range(2, 7)]
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + rough * sum(a * math.sin(k * t + p) for k, p, a in waves)
        out.append((x + rx * r * math.cos(t), y + ry * r * math.sin(t)))
    return out


def planet(c, x, y, r, core=None, inner=None, stone=0.72, metal=0.45, edge=ROCK, dash="solid", outline=1.4):
    """A cut planet: a green mantle, a violet core and perhaps an inner core. core and inner are parts of the radius."""
    c.circle((x, y), r, fill=tint(ROCK, stone), color=edge, width=outline, layer=BACK)
    if core:
        c.circle((x, y), r * core, fill=tint(IRON, metal), color=IRON, width=1.0, layer=FILL, dash=dash)
    if inner:
        c.circle((x, y), r * inner, fill=tint(IRON, 0.12), color=IRON, width=0.8, layer=FILL)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8):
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
        if grid:
            c.segment(p, (p[0], y1), color="light", width=0.6, layer=BACK)
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour=LINE, width=1.8, dash="solid", n=160, layer=MAIN):
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point: a small full square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def ring(c, x, y, colour="ink", r=0.09):
    """An invented point: an open ring."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.2, layer=MARK)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured point: a filled dot."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=MARK)


def thousands(v):
    return f"{v:,.0f}" if abs(v) >= 10000 else f"{v:.0f}"


# ------------------------------------------------------------------------------------------ the two sums of the chapter
def turning(share, q):
    """The turning number of a ball with two parts, from the share of the mass in the core and the core as a part of the radius."""
    return 0.4 * (share * q**2 + (1 - share) * (1 - q**5) / (1 - q**3))


def two_parts(k, q):
    """The densities of mantle and core as parts of the mean density, from the two sums."""
    u = k / 0.4
    s = (u - q**2) / (1 - q**2)
    return s, (1 - s * (1 - q**3)) / q**3


def iron_of_core(x, earth=32.68, mantle=6.30):
    """The iron of the core in percent, from the balance. x is the share of the mass in the core."""
    return (earth - (1 - x) * mantle) / x


assert abs(turning(0.37, CORE / EARTH) - TURN) < 0.0002
assert abs(iron_of_core(SHARE) - 87.5) < 0.05
__all__ = ["AIR", "BACK", "CORE", "CRUST", "EARTH", "FILL", "GREY", "INNER", "IRON", "LABEL", "LINE", "MAIN", "MARK", "MEAN", "MELT", "PALE", "RIGHT",
           "ROCK", "SHARE", "STONE", "SULFUR", "TURN", "WRONG", "arrow", "blob", "card", "cross", "curve", "dot", "hook", "iron_of_core", "lead", "left",
           "mark", "math", "page", "planet", "plot", "rect", "ring", "says", "thousands", "tint", "turning", "two_parts", "words"]
