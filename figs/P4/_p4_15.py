"""Shared by the figures of P4, Chapter 15: the two laws of the iodine clock, the whole law with its fork, and small signs.

The story of 2019 (kerr2019) has the colour BACK and the story of 2025 (alsaleh2025) the colour FORWARD. Peroxide is USED, iodine FORMED and
the hidden HOI HIDDEN. The numbers of the text of the chapter are checked here with an `assert`. An invented value is an open ring.
"""

import math
import os

from _p4_01 import BACK, FILL, FORMED, FORWARD, FULL, GREY, HIDDEN, UNDER, USED, WIDE, card, dots, frame, lines, np, page, pl, rings, tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OLD, NEW = BACK, FORWARD  # the story of 2019 and that of 2025
CLEAR, BLUE = "#EEF3F8", "#2A3F8F"  # the glass before and after the switch
IOD, PER, HOI, IOD2 = "\\mathrm{I^-}", "\\mathrm{H_2O_2}", "\\mathrm{HOI}", "\\mathrm{I_2}"

# ------------------------------------------------------------------------------- the glass of the lab, at 22 °C
SLOPE = math.exp(-56000 / 8.314462 * (1 / 295.15 - 1 / 313.15))  # from water of 40 °C to a room of 22 °C
K19, K25 = 0.57 * SLOPE, 0.0663 * SLOPE  # L/(mol s)
V0, B0, M0 = 2.4 * 28.4 / 15, 3.0 * 7.88 / 15, 3.0 * 31.8 / 15  # mmol/L: vitamin C, iodine molecules, iodine atoms in all
NEED = V0 - B0


def peroxide(ml):
    """The peroxide of a glass of 15 mL with so many mL from the bottle, in mmol/L."""
    return ml * 882 / 15


def wait_old():
    return NEED / (K19 * M0 * M0) * 1e3


def wait_new(ml):
    """The wait by the law of 2025 in s; the peroxide that is used up is counted."""
    return -math.log(1 - NEED / peroxide(ml)) / (K25 * M0) * 1e3


assert round(SLOPE, 3) == 0.269 and round(wait_old()) == 478
assert [round(wait_new(v)) for v in (3.0, 1.5, 0.6, 0.3)] == [149, 301, 774, 1622]

# ------------------------------------------------------------------------------- the nine recipes of 2019: (part, c0, m0 in mmol/L, mean time in s)
_t = pl.read_table(os.path.join(ROOT, "data", "P2", "kerr-2019", "extract", "switch-times.csv"))
KERR = [(int(p), 1e3 * c, 1e3 * m, t) for p, c, m, t in zip(_t["part"], _t["c0_mol_per_L"], _t["m0_mol_per_L"], _t["mean_s"], strict=True)]
PER19 = 15 * 882 / 145  # mmol/L in every glass of 2019
assert len({r[1:] for r in KERR}) == 9 and round(PER19) == 91
assert [round(PER19 / m) for m in (max(r[2] for r in KERR), min(r[2] for r in KERR))] == [7, 26]

# ------------------------------------------------------------------------------- the pairs of the lab (invented, with the law of 2025)
PAIRS = ((154, 947), (163, 846), (157, 798), (158, 773))
RATIOS = (6.16, 5.19, 5.07, 4.90)  # from the times before the rounding
_l = [math.log(r) for r in RATIOS]
MEAN = sum(_l) / 4
ERR = math.sqrt(sum((v - MEAN) ** 2 for v in _l) / 3) / 2
LOW, MID, HIGH = (math.exp(MEAN + k * 3.18 * ERR) for k in (-1, 0, 1))
assert f"{LOW:.1f} {MID:.2f} {HIGH:.1f}" == "4.5 5.31 6.2"
assert all(abs(b / a - r) < 0.03 for (a, b), r in zip(PAIRS, RATIOS, strict=True))


# ------------------------------------------------------------------------------- the whole law
def share(x):
    """The part of the hidden molecules that goes forward."""
    return 1 / (1 + x)


def ratio(x, f=5.0):
    """The ratio of two waits for f times less peroxide, with x in the strong glass."""
    return (f + x) / (1 + x)


assert ratio(1) == 3 and round(ratio(0.25), 9) == 4.2


# ------------------------------------------------------------------------------- signs
def beaker(c, x, y, w=1.0, h=1.1, fill=None, level=0.72):
    """An open vessel with a liquid; (x, y) is the middle of its foot."""
    if fill:
        c.path(
            [(x - w / 2, y + level * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h)],
            closed=True,
            color=None,
            fill=fill,
            layer=FILL,
        )
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=0.9)


def ball(c, x, y, word, color, r=0.36, fill=0.75):
    """A substance as a round sign with its name."""
    c.circle((x, y), r, width=0.9, color=color, fill=tint(color, fill))
    c.label((x, y), word, pos="center", color=color)


def pill(c, x, y, word, color, w=1.3, h=0.6):
    """A substance as a flat sign with its name; (x, y) is the middle."""
    card(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, tint(color, 0.88), r=0.2, width=0.9)
    c.label((x, y), word, pos="center", color=color)


def road(c, p, q, w, color, tip=0.35):
    """A broad arrow from p to q whose width w is a number of molecules."""
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / d, (y1 - y0) / d
    a, b = -v * w / 2, u * w / 2
    n, m = x1 - u * tip, y1 - v * tip
    k = 1 + 0.32 / w  # the head is wider than the road by the same amount for each width
    c.path(
        [(x0 + a, y0 + b), (n + a, m + b), (n + k * a, m + k * b), (x1, y1), (n - k * a, m - k * b), (n - a, m - b), (x0 - a, y0 - b)],
        closed=True,
        color=color,
        width=0.7,
        fill=tint(color, 0.72),
    )


def logticks(a, b):
    """The ticks and labels of a logarithmic axis from 10^a to 10^b."""
    t = list(range(a, b + 1))
    return t, [f"{10.0**k:g}" if -3 <= k <= 3 else f"10^{{{k}}}" for k in t]


__all__ = [
    "B0",
    "BACK",
    "BLUE",
    "CLEAR",
    "ERR",
    "FILL",
    "FORMED",
    "FORWARD",
    "FULL",
    "GREY",
    "HIDDEN",
    "HIGH",
    "HOI",
    "IOD",
    "IOD2",
    "K19",
    "K25",
    "KERR",
    "LOW",
    "M0",
    "MEAN",
    "MID",
    "NEED",
    "NEW",
    "OLD",
    "PAIRS",
    "PER",
    "PER19",
    "RATIOS",
    "SLOPE",
    "UNDER",
    "USED",
    "V0",
    "WIDE",
    "ball",
    "beaker",
    "card",
    "dots",
    "frame",
    "lines",
    "logticks",
    "math",
    "np",
    "page",
    "peroxide",
    "pill",
    "pl",
    "ratio",
    "rings",
    "road",
    "share",
    "tint",
    "wait_new",
    "wait_old",
]
