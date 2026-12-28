"""Shared by the figures of T4, Chapter 6: the map of temperature and conversion, the staircase, the chimney, and small pictures
of a bed and a tower. The curve comes from _t4_numbers.py, and an `assert` compares each printed number of the chapter. Gases are
ideal and one heat capacity is used, so every curve and every step is a model. All in centimetres and degrees Celsius."""

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LABEL, LINE, MAIN, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_numbers import ACID, constant, molar, root, standard, trioxide

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

METAL, WATER, NICKEL, FIRE, SULFUR, MELT = "#9AA3AF", "#1864AB", "#5F6B7A", "#D9480F", "#E0B000", "#B7791F"
CURVE, STEP, COOL = "#0F6868", "#B45309", "#1864AB"       # the curve, the beds and the coolers keep their colours in every graph
CP = 33.0                                                # J/(mol K), one mole of the gas
HEAT = -1000 * standard("sulfur")[0]                     # J/mol of sulfur dioxide


# ------------------------------------------------------------------------------------------ numbers of the chapter
def slope(so2=0.10):
    """The kelvin of the line for the whole way from 0 to 1."""
    return so2 * HEAT / CP


def bed(start, x=0.0, so2=0.10, o2=0.11):
    """Temperature and conversion at the end of a bed that goes up to the curve."""
    k = slope(so2)
    end = root(lambda y: trioxide(start + k * (y - x), 1, so2, o2) - y, x + 1e-9, 1 - 1e-9)
    return start + k * (end - x), end


def stairs(starts, so2=0.10, o2=0.11):
    """A list of (start, x in, end, x out), one for each bed."""
    out, x = [], 0.0
    for t in starts:
        e, y = bed(t, x, so2, o2)
        out.append((t, x, e, y))
        x = y
    return out


def washed(x, so2=0.10, o2=0.11):
    """The shares of dioxide and oxygen after the trioxide was taken out at the conversion x."""
    left = 1 - 1.5 * so2 * x
    return so2 * (1 - x) / left, (o2 - so2 * x / 2) / left


def chimney(x):
    """Kilograms of sulfur dioxide for one tonne of acid at the conversion x."""
    return 1000 / ACID * (1 - x) / x * molar("SO2")


FOUR = stairs((420, 440, 440, 430))
assert abs(slope() - 300) < 1 and [round(b[2]) for b in FOUR] == [615, 516, 459, 434]
assert [round(100 * b[3], 1) for b in FOUR] == [65.1, 90.5, 96.8, 98.2]
assert (round(chimney(0.98), 1), round(chimney(0.998), 1), round(chimney(0.97), 1)) == (13.3, 1.3, 20.2)


# ------------------------------------------------------------------------------------------ axes, curves, panels
def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78):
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
        words(c, x0 - 0.25, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def the_map(c, box, temps=(400, 700), low=0, ticks=None, shares=None, grid=True, xlabel="temperature, °C", ylabel="conversion, percent"):
    """The map of temperature and conversion. The conversion is in percent on the page and from 0 to 1 in `at`."""
    ticks = ticks or range(temps[0], temps[1] + 1, 50)
    shares = shares or (0, 20, 40, 60, 80, 100)
    f = plot(c, box, temps, (low, 100), ticks, shares, xlabel, ylabel, grid)
    return lambda t, x: f(t, 100 * x)


def curve(c, at, f, u0, u1, colour=CURVE, width=1.8, dash="solid", n=90, layer=MAIN):
    """The curve of f from u0 to u1."""
    c.path([at(u0 + (u1 - u0) * i / n, f(u0 + (u1 - u0) * i / n)) for i in range(n + 1)], color=colour, width=width, dash=dash, layer=layer)


def beds(c, at, steps, colour=STEP, cool=COOL, width=2.0, heads=True):
    """The slanting lines of the beds and the level lines of the coolers between them."""
    for k, (t, x, e, y) in enumerate(steps):
        c.segment(at(t, x), at(e, y), color=colour, width=width)
        if k + 1 < len(steps):
            a, b = at(e, y), at(steps[k + 1][0], y)
            c.path([a, b], color=cool, width=width * 0.8, arrow="->" if heads and a[0] - b[0] > 0.3 else None)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point of a curve: a small full square. A round point is for a measured or an invented number."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


# ------------------------------------------------------------------------------------------ things
def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def flame(c, x, y, s=0.5):
    """A flame on the point (x, y)."""
    def shape(k, colour, share):
        pts = [(x + k * u, y + k * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))]
        c.path(pts, closed=True, color=colour, width=0.8, fill=tint(colour, share))
    shape(s, FIRE, 0.35)
    shape(0.55 * s, "#F59F00", 0.3)


def grains(c, x0, y0, x1, y1, r=0.09, colour=MELT):
    """A layer of grains in rows, drawn as an idea."""
    k, y = 0, y0 + r
    while y <= y1 - 0.6 * r:
        x = x0 + r * (1 + k % 2)
        while x <= x1 - r + 1e-6:
            c.circle((x, y), r, color=colour, width=0.6, fill=tint(colour, 0.55))
            x += 2 * r
        k, y = k + 1, y + 1.74 * r


def tower(c, x0, y0, x1, y1, layers=(0.2, 0.3, 0.42, 0.55), room=None, r=0.09, colour=METAL):
    """A tower with one layer for each number (its height), the first at the top. Gives the heights (bottom, top) of the layers."""
    c.rounded_rect(x0, y0, x1, y1, 0.3, color="ink", width=1.4)
    c.rounded_rect(x0, y0, x1, y1, 0.3, color=None, width=0, fill=tint(colour, 0.85), layer=BACK)
    gap = room or (y1 - y0 - sum(layers)) / (len(layers) + 1)
    out, y = [], y1 - gap
    for h in layers:
        c.segment((x0, y - h), (x1, y - h), color=GREY, width=1.2)
        grains(c, x0 + 0.05, y - h + 0.02, x1 - 0.05, y, r)
        out.append((y - h, y))
        y -= h + gap
    return out


__all__ = [n for n in dir() if not n.startswith("__")]
