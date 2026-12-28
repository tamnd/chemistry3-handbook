"""Shared by the figures of T4, Chapter 1: rings with their groups, the barrel, the cloth, the works and the people, axes with
equal steps or equal factors, and the numbers of the chapter with an `assert` for each printed one. All in centimetres."""

import csv
import math
from pathlib import Path

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LABEL, LINE, MAIN, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words

from chb.figlib import FULL, figure

TAR, MAUVE, INDIGO, FIELD, WOOD, BRICK, WATER = "#2B2622", "#7B4FA3", "#2F4B8F", "#4F7F34", "#A9793F", "#A65E45", "#1864AB"
CARBON, HYDROGEN, NITROGEN, OXYGEN = "#3F4650", "#FFFFFF", "#2F6FD0", "#D0342C"

# ------------------------------------------------------------------------------------------ numbers of the chapter
ACRE, CWT = 0.40469, 50.802                  # hectares, kilograms
ROOT = Path(__file__).resolve().parents[2]


def seasons():
    """(first year, hectares, kilograms of dye for a hectare) for each season of the records."""
    with open(ROOT / "data/F6/indigo-trade/extract/land-and-crop.csv") as f:
        return [(int(r["season"][:4]), float(r["acres"]) * ACRE, float(r["cwt"]) * CWT / (float(r["acres"]) * ACRE)) for r in csv.DictReader(f)]


FIELDS = seasons()
YIELD = FIELDS[0][2]
assert round(YIELD, 1) == 17.7 and round(FIELDS[0][1] / 1000) == 683 and round(1000 / YIELD, 1) == 56.6
assert round(80e6 / YIELD / 100, -3) == 45000


def skin(litres):
    """Width in cm and skin for each litre in cm^2 of a cylinder that is as high as it is wide."""
    d = (4000 * litres / math.pi) ** (1 / 3)
    return d, 1.5 * math.pi * d * d / litres


assert [round(v, 1) for v in (*skin(1), *skin(10000))] == [10.8, 553.6, 233.5, 25.7]


def cost(n, r=0.8, first=100.0):
    """The cost of unit n on a learning curve."""
    return first * n ** math.log2(r)


assert round(cost(100), 1) == 22.7 and round(cost(64), 1) == 26.2 and round(cost(128), 1) == 21.0


# ------------------------------------------------------------------------------------------ rings
def corners(x, y, r):
    return [(x + r * math.cos(math.radians(90 - 60 * k)), y + r * math.sin(math.radians(90 - 60 * k))) for k in range(6)]


def ring(c, x, y, r=0.55, groups=(), colour="ink", width=1.1, lines=(0, 2, 4), fill=None, group="ink", layer=MAIN):
    """A benzene ring with a corner on top. groups is a list of (corner, words): corner 0 is the top one, and they go on with the
    clock. lines are the sides with a second line. Gives the corners."""
    p = corners(x, y, r)
    c.path(p, closed=True, color=colour, width=width, fill=fill, layer=layer)
    for k in lines:
        a, b = p[k], p[(k + 1) % 6]
        s = [(x + 0.76 * (q[0] - x), y + 0.76 * (q[1] - y)) for q in (a, b)]
        t = [(s[0][0] + 0.1 * (s[1][0] - s[0][0]), s[0][1] + 0.1 * (s[1][1] - s[0][1])), (s[1][0] + 0.1 * (s[0][0] - s[1][0]), s[1][1] + 0.1 * (s[0][1] - s[1][1]))]
        c.path(t, color=colour, width=width, layer=layer)
    for k, what in groups:
        q = p[k]
        e = (x + (r + 0.45) * (q[0] - x) / r, y + (r + 0.45) * (q[1] - y) / r)
        c.segment(q, e, color=colour, width=width, layer=layer)
        if k == 0:
            c.text((e[0], e[1] + 0.2), what, pos="center", color=group)
        elif k == 3:
            c.text((e[0], e[1] - 0.2), what, pos="center", color=group)
        else:
            c.text(e, what, pos="right" if k in (1, 2) else "left", color=group, gap=1.2)
    return p


def rings(c, x, y, n, r=0.45, **kw):
    """n rings in a row, joined at their sides, with the middle of the row at (x, y)."""
    w = r * math.sqrt(3)
    for k in range(n):
        ring(c, x + (k - (n - 1) / 2) * w, y, r, lines=(1, 3, 5) if k == 0 else (0, 2), **kw)


# ------------------------------------------------------------------------------------------ axes and curves
def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78, factors=False):
    """The axes of a graph in the box (x0, y0, x1, y1), with equal steps or with equal factors. Gives the function from numbers to
    the page."""
    x0, y0, x1, y1 = box
    g = math.log10 if factors else float

    def at(u, v):
        return x0 + (x1 - x0) * (g(u) - g(xs[0])) / (g(xs[1]) - g(xs[0])), y0 + (y1 - y0) * (g(v) - g(ys[0])) / (g(ys[1]) - g(ys[0]))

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


def comma(n):
    return f"{n:,}".replace(",", "{,}") if n >= 10000 else str(n)


def mark(c, x, y, colour="ink", r=0.08):
    """A computed point of a curve: a small full square."""
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


# ------------------------------------------------------------------------------------------ things, drawn as ideas
def barrel(c, x, y, h=2.6, full=True):
    """A barrel with its foot at (x, y), and tar that runs over the rim."""
    w = 0.36 * h
    side = [(w * (0.8 + 0.24 * math.sin(math.pi * k / 16)), h * k / 16) for k in range(17)]
    c.path([(x + u, y + v) for u, v in side] + [(x - u, y + v) for u, v in reversed(side)], closed=True, color="ink", width=1.1, fill=tint(WOOD, 0.35))
    for f in (-0.5, 0, 0.5):
        c.path([(x + f * u, y + v) for u, v in side], color=WOOD, width=0.7)
    for k in (3, 13):
        u, v = side[k]
        c.path([(x - u, y + v), (x + u, y + v)], color="#5F6B7A", width=2.6)
    top = [(x + 0.8 * w * math.cos(2 * math.pi * k / 40), y + h + 0.17 * w * math.sin(2 * math.pi * k / 40)) for k in range(40)]
    c.path(top, closed=True, color="ink", width=1.1, fill=TAR if full else "#ffffff")
    if full:
        drip = [(x + 0.1 * w, y + h - 0.13 * w), (x + 0.12 * w, y + 0.62 * h), (x + 0.2 * w, y + 0.56 * h), (x + 0.28 * w, y + 0.62 * h), (x + 0.3 * w, y + 0.8 * h),
                (x + 0.42 * w, y + 0.76 * h), (x + 0.52 * w, y + 0.82 * h), (x + 0.55 * w, y + h - 0.1 * w)]
        c.path(drip, closed=True, color=TAR, width=0.6, fill=TAR)


def cloth(c, x, y, w=2.6, h=2.6, colour=MAUVE, folds=6):
    """A cloth that hangs from a rod, with the lower left corner of its folds at (x, y)."""
    n = 60
    low = [(x + w * k / n, y + 0.045 * h * math.cos(2 * math.pi * folds * k / n)) for k in range(n + 1)]
    c.path(low + [(x + w, y + h), (x, y + h)], closed=True, color=None, width=0, fill=tint(colour, 0.25))
    for k in range(folds):
        a, b = x + w * (k + 0.55) / folds, x + w * (k + 0.95) / folds
        c.path([(a, y - 0.03 * h), (b, y + 0.03 * h), (b, y + h), (a, y + h)], closed=True, color=None, width=0, fill=colour)
    c.path(low + [(x + w, y + h), (x, y + h)], closed=True, color="ink", width=0.9)
    c.segment((x - 0.25, y + h), (x + w + 0.25, y + h), color=WOOD, width=3.4)


def works(c, x, y, s=1.0, smoke=True, colour=BRICK):
    """A works with a saw roof and a chimney, 2.4 s wide, with its lower left corner at (x, y)."""
    c.path([(x + s * u, y + s * v) for u, v in ((0, 0), (1.7, 0), (1.7, 0.7), (1.15, 1.1), (1.15, 0.7), (0.58, 1.1), (0.58, 0.7), (0, 1.1))],
           closed=True, color="ink", width=1.0, fill=tint(colour, 0.55))
    c.path([(x + s * u, y + s * v) for u, v in ((1.85, 0), (2.25, 0), (2.17, 1.9), (1.93, 1.9))], closed=True, color="ink", width=1.0, fill=tint(colour, 0.3))
    for k in range(3):
        rect(c, x + s * (0.17 + 0.52 * k), y + 0.22 * s, x + s * (0.42 + 0.52 * k), y + 0.5 * s, width=0.7, fill=tint("#F2C230", 0.4))
    if smoke:
        for u, v, r in ((2.12, 2.1, 0.13), (2.32, 2.3, 0.18), (2.62, 2.46, 0.23)):
            c.circle((x + s * u, y + s * v), s * r, color=None, width=0, fill=tint(GREY, 0.55))


def flask(c, x, y, h=1.2, colour=MAUVE, share=0.45):
    """A conical flask with its foot at (x, y)."""
    w, n = 0.38 * h, 0.11 * h
    c.path([(x - w, y), (x + w, y), (x + n, y + 0.68 * h), (x + n, y + h), (x - n, y + h), (x - n, y + 0.68 * h)], closed=True, color=None, width=0, fill="#ffffff", layer=FILL)
    k = share
    e = w + (n - w) * k / 0.68
    c.path([(x - w, y), (x + w, y), (x + e, y + k * h), (x - e, y + k * h)], closed=True, color=None, width=0, fill=tint(colour, 0.15))
    c.path([(x - n, y + h), (x - n, y + 0.68 * h), (x - w, y), (x + w, y), (x + n, y + 0.68 * h), (x + n, y + h)], color="ink", width=1.1)
    c.segment((x - 1.5 * n, y + h), (x + 1.5 * n, y + h), width=1.1)


def person(c, x, y, h=1.1, colour=GREY):
    """A person with the feet at (x, y)."""
    c.circle((x, y + 0.86 * h), 0.13 * h, color="ink", width=0.8, fill=tint(colour, 0.6))
    c.path([(x - 0.2 * h, y + 0.3 * h), (x - 0.17 * h, y + 0.62 * h), (x - 0.08 * h, y + 0.71 * h), (x + 0.08 * h, y + 0.71 * h), (x + 0.17 * h, y + 0.62 * h), (x + 0.2 * h, y + 0.3 * h),
            (x + 0.1 * h, y + 0.3 * h), (x + 0.1 * h, y), (x - 0.1 * h, y), (x - 0.1 * h, y + 0.3 * h)], closed=True, color="ink", width=0.8, fill=tint(colour, 0.35))


def paper(c, x, y, h=1.4, seal=True, lines=5):
    """A written page with a seal, with its middle at (x, y)."""
    w = 0.74 * h
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2 - 0.2 * h), (x + w / 2 - 0.2 * h, y + h / 2), (x - w / 2, y + h / 2)], closed=True, color="ink", width=1.0, fill="#ffffff")
    c.path([(x + w / 2, y + 0.3 * h), (x + w / 2 - 0.2 * h, y + 0.3 * h), (x + w / 2 - 0.2 * h, y + h / 2)], color="ink", width=0.7)
    for k in range(lines):
        v = y + h * (0.2 - 0.12 * k)
        c.segment((x - 0.36 * w, v), (x + (0.36 if k < lines - 2 else 0.02) * w, v), color=GREY, width=0.9)
    if seal:
        c.circle((x + 0.24 * w, y - 0.3 * h), 0.11 * h, color=WRONG, width=0.8, fill=tint(WRONG, 0.35))


def field(c, x0, y0, x1, y1, rows=4, colour=FIELD):
    """A field with rows of small plants, from above and a little from the side."""
    rect(c, x0, y0, x1, y1, colour=colour, width=1.0, fill=tint(colour, 0.75))
    step = (y1 - y0) / rows
    for k in range(rows):
        y, x = y0 + step * (k + 0.2), x0 + 0.2 + 0.13 * (k % 2)
        while x < x1 - 0.12:
            c.segment((x, y), (x, y + 0.42 * step), color=colour, width=0.9)
            for s in (-1, 1):
                c.path([(x, y + 0.18 * step), (x + 0.09 * s, y + 0.4 * step)], color=colour, width=1.5)
            x += 0.28


def powder(c, x, y, w=1.3, colour=INDIGO):
    """A heap of powder with the middle of its foot at (x, y)."""
    pts = [(x + w * (k / 20 - 0.5), y + 0.42 * w * math.exp(-((k / 20 - 0.5) / 0.26) ** 2) - 0.42 * w * math.exp(-((0.5) / 0.26) ** 2)) for k in range(21)]
    c.path(pts, closed=True, color=None, width=0, fill=colour)


def flame(c, x, y, s=0.5):
    """A flame on the point (x, y)."""
    for k, colour, share in ((s, LINE, 0.35), (0.55 * s, "#F59F00", 0.3)):
        c.path([(x + k * u, y + k * v) for u, v in ((0, 0), (-0.38, 0.22), (-0.36, 0.6), (-0.12, 0.85), (-0.02, 1.3), (0.2, 0.95), (0.38, 0.6), (0.34, 0.2))],
               closed=True, color=colour, width=0.8, fill=tint(colour, share))


def lamp(c, x, y, h=1.7):
    """A street lamp with its foot at (x, y)."""
    c.segment((x, y), (x, y + 0.7 * h), width=2.0)
    c.segment((x - 0.14 * h, y), (x + 0.14 * h, y), width=2.4)
    c.path([(x - 0.09 * h, y + 0.7 * h), (x + 0.09 * h, y + 0.7 * h), (x + 0.15 * h, y + 0.92 * h), (x - 0.15 * h, y + 0.92 * h)], closed=True, color="ink", width=1.0, fill="#FFE59A")
    c.path([(x - 0.17 * h, y + 0.92 * h), (x + 0.17 * h, y + 0.92 * h), (x, y + 1.03 * h)], closed=True, color="ink", width=0.9, fill=GREY)
    c.path([(x, y + 0.73 * h), (x - 0.04 * h, y + 0.78 * h), (x, y + 0.88 * h), (x + 0.04 * h, y + 0.78 * h)], closed=True, color=None, width=0, fill=LINE)


def vessel(c, x, y, w, h, colour, share, lip=0.06):
    """An open glass with its foot at (x, y), filled to a share of its height."""
    rect(c, x - w / 2, y, x + w / 2, y + share * h, colour=None, width=0, fill=colour, layer=FILL)
    c.path([(x - w / 2 - lip, y + h), (x - w / 2, y + h - lip), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - lip), (x + w / 2 + lip, y + h)], width=1.1)


def drum(c, x, y, w, h, colour=MASS, share=0.7, width=1.1):
    """A cylinder with its foot at (x, y)."""
    e = 0.13 * w
    low = [(x + w / 2 * math.cos(math.radians(a)), y + e + e * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    top = [(x + w / 2 * math.cos(math.radians(a)), y + h - e + e * math.sin(math.radians(a))) for a in range(0, 360, 6)]
    c.path([(x - w / 2, y + h - e)] + low + [(x + w / 2, y + h - e)], closed=True, color=None, width=0, fill=tint(colour, share), layer=FILL)
    c.path([(x - w / 2, y + h - e)] + low + [(x + w / 2, y + h - e)], width=width)
    c.path(top, closed=True, width=width, fill=tint(colour, min(share + 0.15, 0.95)))


__all__ = [n for n in dir() if not n.startswith("__")]
