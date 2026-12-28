"""Shared by the figures of M3, Chapter 14: energies of one kilogram, the bills of the poles, paper slips, a line with powers of ten.

The energies are from data/M3/embodied-energy, the masses of the poles from data/M3/map-of-solids (rod() in _propmap.py).
"""

import math

from _m3 import CRACK, GREY, PULL, block, cross, curve, hook, line, mark, page, plot, rect, ring, says, under, words
from _propmap import CERAMIC, COMPOSITE, METAL, POLYMER, RIGHT, SOLID, WOOD, WRONG, card, rod, strong_rod

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint

NEW, SCRAP = "#374151", "#0F766E"
COPPER, GOLD, IRON, ALU, ZINC = "#B45309", "#A16207", "#6B7280", "#94A3B8", "#1D4ED8"
H = {"St": 20.1, "Al": 155, "Pi": 8.5, "Ti": 703, "Mg": 265, "CF": 229 * 2 / 3}           # MJ/kg, as sold; for CF the fibre alone, two thirds of the mass
MASS = {k: rod(k)[1] for k in H} | {"tube": rod("Al", wall=0.1)[1], "stays": strong_rod("St")[1]}          # g
BILL = {k: MASS[k] * H[{"tube": "Al", "stays": "St"}.get(k, k)] / 1000 for k in MASS}         # MJ
NAME = {"St": "steel", "Al": "aluminium alloy", "Ti": "titanium alloy", "Mg": "magnesium alloy", "Pi": "pine", "CF": "carbon fibre in resin", "tube": "aluminium tube"}
INK = {k: SOLID[k]["ink"] for k in H} | {"tube": METAL}

assert [round(BILL[k], 1) for k in ("St", "Ti", "Al", "tube", "Mg")] == [3.2, 84.9, 14.5, 4.7, 20.0]
assert round(BILL["Pi"], 2) == 0.37 and round(BILL["CF"], 1) == 5.2 and round(BILL["stays"], 1) == 4.0


def log_place(x0, x1, lo, hi):
    """The place of a number on a line with powers of ten between x0 and x1."""
    return lambda v: x0 + (x1 - x0) * math.log10(v / lo) / math.log10(hi / lo)


def log_axis(c, x0, x1, y, lo, hi, what, top=None, drop=0.75):
    """A level line with powers of ten at the height y, with pale lines up to top. Gives the place of a number."""
    at = log_place(x0, x1, lo, hi)
    for p in range(round(math.log10(lo)), round(math.log10(hi)) + 1):
        for k in range(1, 10):
            v = k * 10.0**p
            if v > hi * 1.001:
                break
            if top is not None:
                c.segment((at(v), y), (at(v), top), color="light", width=0.8 if k == 1 else 0.25, layer=BACK)
            if k == 1:
                words(c, at(v), y - 0.3, f"{v:g}" if v < 9999 else f"{v:,.0f}")
    c.path([(x0, y), (x1 + 0.3, y)], arrow="->", width=0.9)
    words(c, (x0 + x1) / 2, y - drop, what, colour="mutedtext")
    return at


def slip(c, x0, y0, x1, y1, title, rows, step=0.56, first=1.15, ink=GREY):
    """A bill on paper: a torn lower border, a title, and rows of a word on the left and a number on the right."""
    n = round((x1 - x0) / 0.3)
    low = [(x1 - (x1 - x0) * k / n, y0 + (0.12 if k % 2 else 0)) for k in range(n + 1)]
    c.polygon([(x0, y1), (x1, y1), *low], color=ink, width=0.9, fill="white", layer=BACK)
    words(c, (x0 + x1) / 2, y1 - 0.4, title)
    c.segment((x0 + 0.2, y1 - 0.75), (x1 - 0.2, y1 - 0.75), color=ink, width=0.7)
    for k, (what, much, *colour) in enumerate(rows):
        y = y1 - first - k * step
        tone = colour[0] if colour else "ink"
        words(c, x0 + 0.2, y, what, pos="right", gap=0, colour=tone)
        words(c, x1 - 0.2, y, much, pos="left", gap=0, colour=tone)


def ball(c, x, y, r, ink, word="", share=0.55):
    c.circle((x, y), r, color=ink, width=0.9, fill=tint(ink, share), layer=MAIN)
    if word:
        words(c, x, y, word)


__all__ = [
    "ALU", "BACK", "BILL", "CERAMIC", "COMPOSITE", "COPPER", "CRACK", "FILL", "FULL", "GOLD", "GREY", "H", "INK", "IRON", "MAIN", "MARK", "MASS", "METAL", "NAME", "NEW", "POLYMER",
    "PULL", "RIGHT", "SCRAP", "WOOD", "WRONG", "ZINC", "ball", "block", "card", "cross", "curve", "figure", "hook", "line", "log_axis", "log_place", "mark", "math", "page", "plot",
    "rect", "ring", "says", "slip", "tint", "under", "words",
]  # fmt: skip
