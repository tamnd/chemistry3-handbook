"""Shared by the figures of M3: the page in centimetres, the colours of the volume, words, axes, curves, areas and marks.

    page(c, FULL, 3.0)
    at = plot(c, (1.4, 1.2, 9.0, 6.4), (0, 10), (0, 1), (0, 2, 4, 6, 8, 10), (0, 0.5, 1), "strain in percent", "stress in MPa")
    curve(c, at, lambda x: x / (1 + x), 0, 10, colour=METAL)

The colours (docs/plan/volumes/M3.md, section 1): metals are grey, ceramics and glasses warm, polymers green, composites striped, and the
letters of the class stand beside the colour. A measured point is a filled dot, an invented one an open ring, a computed one a small square,
and a model is a line with the word "model". The words of a figure go through TeX, so a percent sign has a backslash before it, in a raw string.
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

METAL, CERAMIC, POLYMER, COMPOSITE = "#4B5563", "#B45309", "#15803D", "#7C3AED"
PULL, CRACK = "#1D4ED8", "#B91C1C"                      # an arrow of a force, a crack and what it does
GREY, LINE, STEEL = "#6B7280", "#374151", "#9AA3AF"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                                       # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our", "simulated", "not")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",;:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    """A pale card with round corners, and its title at the top."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def soft(pts, closed=False, times=3):
    """The same line with its corners cut off, for shores and streams."""
    for _ in range(times):
        out = [] if closed else [pts[0]]
        for i in range(len(pts) if closed else len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        pts = out if closed else [*out, pts[-1]]
    return pts


def cross(c, x, y, r=0.16, colour=WRONG, width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=2.0):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)



# ------------------------------------------------------------------------------------------ axes, curves, areas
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


def curve(c, at, f, u0, u1, colour=METAL, width=1.8, dash="solid", n=120, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def under(c, at, f, u0, u1, colour, share=0.72, n=80):
    """The area between the curve of f and the axis at zero."""
    pts = [at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)]
    c.path([at(u0, 0), *pts, at(u1, 0)], closed=True, color=None, width=0, fill=tint(colour, share), layer=FILL)


def block(c, at, u0, u1, v, colour, share=0.72, width=1.2):
    """A rectangle from the axis up to v."""
    (x0, y0), (x1, y1) = at(u0, 0), at(u1, v)
    rect(c, x0, y0, x1, y1, colour=colour, width=width, fill=tint(colour, share), layer=FILL)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point: a small full square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def ring(c, x, y, colour="ink", r=0.09):
    """An invented point: an open ring."""
    c.circle((x, y), r, fill="#ffffff", color=colour, width=1.2, layer=MARK)


def dot(c, x, y, colour="ink", r=0.09):
    """A measured point: a filled dot."""
    c.circle((x, y), r, fill=colour, color=colour, width=0.6, layer=MARK)


def simpson(f, a, b, n=800):
    """The area under f from a to b."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))


def root(f, a, b):
    """The place between a and b where f changes its sign."""
    up = f(a) > 0
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == up else (a, m)
    return (a + b) / 2


def powers(c, box, xs, ys, xpowers, ypowers, xlabel="", ylabel="", minor=True, drop=0.8):
    """Axes with powers of ten on both sides. xs and ys are ranges as numbers, xpowers and ypowers the whole powers that get a word."""
    x0, y0, x1, y1 = box
    lx, ly = [math.log10(v) for v in xs], [math.log10(v) for v in ys]

    def at(u, v):
        return x0 + (x1 - x0) * (math.log10(u) - lx[0]) / (lx[1] - lx[0]), y0 + (y1 - y0) * (math.log10(v) - ly[0]) / (ly[1] - ly[0])

    for p, word in xpowers:
        x = at(10**p, ys[0])[0]
        c.segment((x, y0), (x, y1), color="light", width=0.7, layer=BACK)
        words(c, x, y0 - 0.32, word)
    for p, word in ypowers:
        y = at(xs[0], 10**p)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, y, word, pos="left", gap=1.5)
    if minor:
        for p in range(math.floor(lx[0]), math.ceil(lx[1])):
            for k in range(1, 10):
                if xs[0] <= k * 10**p <= xs[1]:
                    x = at(k * 10**p, ys[0])[0]
                    c.segment((x, y0 - (0.1 if k == 1 else 0.05)), (x, y0), width=0.6)
        for p in range(math.floor(ly[0]), math.ceil(ly[1])):
            for k in range(1, 10):
                if ys[0] <= k * 10**p <= ys[1]:
                    y = at(xs[0], k * 10**p)[1]
                    c.segment((x0 - (0.1 if k == 1 else 0.05), y), (x0, y), width=0.6)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.58, ylabel, pos="right", colour="mutedtext")
    return at


def line(c, at, pts, colour=METAL, width=1.8, dash="solid", layer=MAIN):
    """A line through given pairs of numbers, as the readings of a test."""
    c.path([at(u, v) for u, v in pts], color=colour, width=width, dash=dash, layer=layer)


def arrow(c, x0, y0, x1, y1, colour=PULL, width=2.2, layer=MARK):
    c.path([(x0, y0), (x1, y1)], arrow="->", color=colour, width=width, layer=layer)
