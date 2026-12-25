"""Shared by the figures of T1, Chapter 12: the money of the invented plant, the two costs of a purge, the prices of the lab, axes, bars
of money and small drawings. All in centimetres. The loop comes from _t1_numbers.loop."""

import csv
import math
import pathlib

from _t1 import BACK, ENERGY, GREY, MAIN, MARK, MASS, ROUND, WATER, tint, words
from _t1_numbers import MOLAR, loop

GAS, PEOPLE, PLANT, BILL = ENERGY, "#0F766E", MASS, ROUND        # the parts of a tonne, the same colours on each page
LAND, METAL = "#4D7C0F", "#9AA3AF"


def share(i, n):
    """The part of a sum that is paid in each of n years at the rate i."""
    return i / (1 - (1 + i) ** -n) if i else 1 / n


# ------------------------------------------------------------------------------- the invented plant, 1000 t in a day
TONNES, HOURS = 350_000, 8400
YEARLY_PLANT, YEARLY_PEOPLE = 500e6 * share(0.10, 20), 17.5e6
GAS_NEED, GAS_PRICE = 30, 5                                      # GJ for a tonne, dollars for a GJ
PARTS = {"gas": GAS_NEED * GAS_PRICE, "people": YEARLY_PEOPLE / TONNES, "plant": YEARLY_PLANT / TONNES}
assert [round(v) for v in PARTS.values()] == [150, 50, 168] and round(sum(PARTS.values())) == 368
assert [round(1000 * share(i, n) / 10, 1) for i, n in ((0.05, 20), (0.1, 20), (0.1, 10))] == [8.0, 11.7, 16.3]


def tonne(hours):
    """What a tonne costs in dollars when the plant runs this many hours in a year."""
    return PARTS["gas"] + (YEARLY_PLANT + YEARLY_PEOPLE) / (TONNES * hours / HOURS)


assert [round(tonne(h)) for h in (8400, 6000, 4200, 2000, 1000)] == [368, 455, 586, 1065, 1980]
CO2 = GAS_NEED / 0.890 * MOLAR["CO2"] / 1000                     # t for a tonne of ammonia
assert round(CO2, 2) == 1.48


# ------------------------------------------------------------------------------------- the best purge
def costs(argon, r=0.01):
    """Lost gas and pumping for 100 mol of fresh gas, in moles of gas. argon is the share of argon in the purge."""
    q = 1 / argon - 1
    return q, r * (391 - 5 * q + 396 / q)


def best(r=0.01):
    q = math.sqrt(396 * r / (1 - 5 * r))
    return 1 / (q + 1)


for _a in (0.05, 0.1, 0.2, 0.33, 0.5):
    assert abs(costs(_a)[1] - 0.01 * loop(_a)["recycle"]) < 0.002
assert [round(100 * best(r)) for r in (0.005, 0.01, 0.02)] == [41, 33, 25] and round(sum(costs(best())), 1) == 7.8

# ------------------------------------------------------------------------------------- the prices of the lab
SHORT_TON, BTU = 0.90718474, 1.05506                             # t; GJ for a million British thermal units


def prices():
    """year -> (ammonia US, 30 GJ of gas US or None, 30 GJ of gas EU), in dollars, dollars and euros for a tonne."""
    root = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "data" / "T1").is_dir())
    with open(root / "data/T1/ammonia-and-gas/extract/ammonia-and-gas.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if not x.startswith("#")))
    out = {}
    for r in rows:
        us = r["gas_us_usd_per_million_btu"]
        eu = (float(r["gas_eu_first_half_eur_per_GJ"]) + float(r["gas_eu_second_half_eur_per_GJ"])) / 2
        out[int(r["year"])] = (float(r["ammonia_us_usd_per_short_ton"]) / SHORT_TON, 30 * float(us) / BTU if us else None, 30 * eu)
    return out


# ------------------------------------------------------------------------------------- drawing
def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer)


def log(v):
    return math.log10(v)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.8, over=0.25, fx=float, fy=float):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. fx and fy are log for paper with powers of ten.
    Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return (x0 + (x1 - x0) * (fx(u) - fx(xs[0])) / (fx(xs[1]) - fx(xs[0])),
                y0 + (y1 - y0) * (fy(v) - fy(ys[0])) / (fy(ys[1]) - fy(ys[0])))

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
        if tick(u):
            words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + over, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + over)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + over + 0.3, ylabel, pos="right", colour="mutedtext")
    return at


def line(c, at, f, u0, u1, n=160, top=None, **kw):
    """The curve of f on the axes `at`, cut at the height top."""
    us = [u0 + (u1 - u0) * k / n for k in range(n + 1)]
    c.curve([at(u, f(u)) for u in us if top is None or f(u) <= top], **kw)


def thousands(v):
    """A whole number as the text writes it: 1200, but 12,000."""
    return f"{v:,.0f}" if v >= 10000 else f"{v:.0f}"


def stack(c, x, y0, w, per_cm, parts, inside=True, least=0.42, colour=None):
    """A bar of money, standing on (x, y0) with x its middle: parts from the bottom to the top as (sum, colour, words)."""
    y = y0
    for v, col, text in parts:
        h = v / per_cm
        rect(c, x - w / 2, y, x + w / 2, y + h, colour=col, width=0.9, fill=tint(col, 0.62))
        if inside and text and h >= least:
            words(c, x, y + h / 2, text)
        y += h
    return y


def dot(c, p, colour="ink", r=0.09, fill=None):
    c.circle(p, r, color=colour, width=1.0, fill=fill or colour, layer=MARK)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, k=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, k), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def cross(c, x0, y0, x1, y1, width=1.8):
    """The mark of a wrong idea: two grey strokes."""
    c.segment((x0, y0), (x1, y1), color=GREY, width=width, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=GREY, width=width, layer=MARK)


def purse(c, x, y, s=1.0, colour=GAS):
    """A purse with its middle at (x, y), about 1.5 s wide and 1.4 s high."""
    pts = [(x + s * (0.72 * math.cos(a) * (1 + 0.08 * math.sin(a))), y - 0.12 * s + s * 0.55 * math.sin(a))
           for a in (math.radians(d) for d in range(-215, 36, 10))]
    c.path(pts, closed=True, color=colour, width=1.2, fill=tint(colour, 0.75))
    top = max(p[1] for p in (pts[0], pts[-1]))
    c.rounded_rect(x - 0.62 * s, top - 0.02, x + 0.62 * s, top + 0.17 * s, 0.06 * s, color=colour, width=1.2, fill=tint(colour, 0.35))
    for d in (-0.1, 0.1):
        c.circle((x + d * s, top + 0.27 * s), 0.09 * s, color=colour, width=1.0, fill="white")


def wave(x0, x1, y, size=0.09, length=1.1, n=60):
    """The points of a river or of any other wave, from x0 to x1."""
    return [(x0 + (x1 - x0) * k / n, y + size * math.sin(2 * math.pi * (x1 - x0) * k / n / length)) for k in range(n + 1)]


def coin(c, x, y, r=0.2):
    c.circle((x, y), r, color="#8A6A00", width=1.0, fill="#F6E3A1")
    c.circle((x, y), 0.68 * r, color="#8A6A00", width=0.5)


def works(c, x, y, s=1.0, colour=MASS, smoke=False):
    """A plant seen from the road, standing on y with its left end at x, 3 s wide: a hall, a column, a chimney and a round tank."""
    rect(c, x, y, x + 1.05 * s, y + 0.7 * s, colour=colour, fill=tint(colour, 0.75))
    for k in range(3):
        rect(c, x + (0.13 + 0.31 * k) * s, y + 0.28 * s, x + (0.3 + 0.31 * k) * s, y + 0.46 * s, colour=colour, width=0.6, fill="white")
    c.rounded_rect(x + 1.2 * s, y, x + 1.52 * s, y + 1.65 * s, 0.14 * s, color=colour, width=1.0, fill=tint(colour, 0.6))
    for k in range(3):
        c.segment((x + 1.2 * s, y + (0.42 + 0.4 * k) * s), (x + 1.52 * s, y + (0.42 + 0.4 * k) * s), color=colour, width=0.6)
    c.path([(x + 1.72 * s, y), (x + 1.78 * s, y + 2.0 * s), (x + 1.92 * s, y + 2.0 * s), (x + 1.98 * s, y)], closed=True, color=colour, width=1.0,
           fill=tint(colour, 0.8))
    for k in (-1, 1):
        c.segment((x + 2.55 * s + k * 0.24 * s, y), (x + 2.55 * s + k * 0.24 * s, y + 0.4 * s), color=colour, width=1.0)
    c.circle((x + 2.55 * s, y + 0.62 * s), 0.4 * s, color=colour, width=1.0, fill=tint(colour, 0.7))
    c.path([(x + 1.04 * s, y + 0.55 * s), (x + 1.2 * s, y + 0.55 * s)], color=colour, width=1.4)
    if smoke:
        for k, r in enumerate((0.13, 0.19, 0.26)):
            c.circle((x + (1.98 + 0.27 * k) * s, y + (2.16 + 0.17 * k) * s), r * s, color=GREY, width=0.6, fill=tint(GREY, 0.85))


def house(c, x, y, s=0.5, colour="#92400E"):
    """A house standing on y with its middle at x, 1.2 s wide."""
    rect(c, x - 0.5 * s, y, x + 0.5 * s, y + 0.7 * s, colour=colour, width=0.8, fill="white")
    c.path([(x - 0.64 * s, y + 0.7 * s), (x, y + 1.25 * s), (x + 0.64 * s, y + 0.7 * s)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.55))
    rect(c, x - 0.13 * s, y, x + 0.13 * s, y + 0.38 * s, colour=colour, width=0.6, fill=tint(colour, 0.75))


def person(c, x, y, s=0.7, colour="ink"):
    """A person standing on y, s high."""
    c.circle((x, y + 0.86 * s), 0.13 * s, color=colour, width=0.9, fill="white")
    c.path([(x, y + 0.73 * s), (x, y + 0.36 * s)], color=colour, width=1.0)
    c.path([(x - 0.17 * s, y), (x, y + 0.36 * s), (x + 0.17 * s, y)], color=colour, width=1.0)
    c.path([(x - 0.22 * s, y + 0.44 * s), (x, y + 0.64 * s), (x + 0.22 * s, y + 0.44 * s)], color=colour, width=1.0)


def ears(c, x, y, n=5, gap=0.28, h=0.55, colour="#8F6B00"):
    """A row of n ears of wheat standing on y, from x to the right."""
    for k in range(n):
        u = x + gap * k
        c.segment((u, y), (u, y + h), color=colour, width=0.9)
        for j in range(3):
            for d in (-1, 1):
                c.segment((u, y + h - 0.1 * j), (u + 0.07 * d, y + h + 0.07 - 0.1 * j), color=colour, width=0.9)


def truck(c, x, y, s=0.5, colour=MASS):
    rect(c, x, y + 0.2 * s, x + 1.5 * s, y + 1.05 * s, colour=colour, width=0.9, fill=tint(colour, 0.75))
    c.path([(x + 1.55 * s, y + 0.2 * s), (x + 1.55 * s, y + 0.85 * s), (x + 1.95 * s, y + 0.85 * s), (x + 2.15 * s, y + 0.5 * s), (x + 2.15 * s, y + 0.2 * s)],
           closed=True, color=colour, width=0.9, fill=tint(colour, 0.55))
    for u in (0.35, 1.15, 1.85):
        c.circle((x + u * s, y + 0.17 * s), 0.16 * s, width=0.9, fill="white")


__all__ = ["BACK", "BILL", "CO2", "GAS", "GAS_NEED", "GREY", "LAND", "MAIN", "MARK", "MASS", "METAL", "PARTS", "PEOPLE", "PLANT", "TONNES", "WATER",
           "best", "coin", "costs", "cross", "dot", "ears", "house", "line", "log", "panel", "person", "plot", "prices", "purse", "rect", "share",
           "stack", "thousands", "tint", "tonne", "truck", "wave", "words", "works"]
