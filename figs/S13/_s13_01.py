"""Shared by the figures of S13, Chapter 1: the balloon, the glass tube and its plates, and the numbers of 1897.

Plus is red and minus is blue, each with its sign, as everywhere in S13. Glass that glows is green, and metal parts of an
instrument are grey. Each number that the text of the chapter prints is checked here with an `assert`.
"""

import csv
import math
import os

from _s13 import ELECTRON, PROTON, electron, page, proton
from chb.figlib import BACK, FILL, FULL, WIDE, figure, tint

GLOW, IRON, RUBBER = "#15803D", "#6B7280", "#D97706"
CM = 2.54

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/S13/thomson-1897/extract/plates.csv"), encoding="utf-8") as f:
    PLATES = [(r["gas"], r["cathode"], float(r["mass_per_charge_1e-7"])) for r in csv.DictReader(f)]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/S13/thomson-1897/extract/heat.csv"), encoding="utf-8") as f:
    HEAT = [(r["tube"], r["gas"], float(r["mass_per_charge_1e-7"])) for r in csv.DictReader(f)]

# CODATA 2022 and AME 2020
E, ME, U = 1.602176634e-19, 9.1093837139e-31, 1.66053906892e-27
MH, SHARE = 1.00782503, ME / U / 1.00782503
RAY, H_ION = ME / E * 1e9, (MH - ME / U) * U / E * 1e9              # micrograms for one coulomb (1 kg = 1e9 micrograms)
MEAN = sum(x for *_, x in PLATES) / 7 / 100                        # 1e-7 g for 10 C is 0.01 micrograms for 1 C
assert f"{RAY:.5f} {H_ION:.1f} {MEAN:.4f}" == "0.00569 10.4 0.0129"
assert round(10.4 / 0.0129) == 806 and round(10.4 / 0.00569) == 1828 and round(H_ION / RAY) == 1836
assert f"{MEAN / RAY:.1f}" == "2.3" and f"{100 * SHARE:.3f}" == "0.054" and round(MH * U / ME) == 1837
N_BALLOON = 1e-8 / E
assert f"{N_BALLOON:.2e}" == "6.24e+10" and f"{6.24e10 * ME:.2e}" == "5.68e-20" and round(N_BALLOON / 31557600, -2) == 2000
assert round(195.084 / 55.845, 1) == 3.5


def balloon(c, x, y, r, minus=(), string=1.0, up=1):
    """A blown balloon with its knot below, or with its knot above for up=-1. minus is a list of places in units of r where a minus stands."""
    pts = []
    for i in range(72):
        a = math.radians(5 * i)
        k = 1.0 + 0.16 * max(0.0, -math.sin(a)) ** 3
        pts.append((x + r * math.cos(a) * (1 - 0.10 * max(0.0, -math.sin(a))), y + up * 1.12 * r * k * math.sin(a)))
    low, tail = y - up * 1.12 * 1.16 * r, up * r
    c.path(pts, closed=True, color=RUBBER, width=1.0, fill=tint(RUBBER, 0.78))
    c.path([(x - 0.09 * r, low), (x + 0.09 * r, low), (x + 0.14 * r, low - 0.13 * tail), (x - 0.14 * r, low - 0.13 * tail)], closed=True,
           color=RUBBER, width=0.8, fill=tint(RUBBER, 0.5))
    if string:
        c.curve([(x, low - 0.13 * tail), (x + 0.08 * r, low - (0.13 + 0.4 * string) * tail), (x - 0.05 * r, low - (0.13 + string) * tail)],
                color="muted", width=0.7)
    for u, v in minus:
        electron(c, x + u * r, y + v * r, 0.13)


def plate(c, x0, x1, y, h=0.16, sign=0, n=5):
    """A metal plate seen from the side, with the signs of its charge on it."""
    c.rounded_rect(x0, y, x1, y + h, 0.03, color="ink", width=0.6, fill=tint(IRON, 0.6))
    for i in range(n if sign else 0):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        (proton if sign > 0 else electron)(c, x, y + h / 2, 0.12)


def tube(c, x, y, long=8.6, neck=0.42, belly=1.05, glow=True, fill=None):
    """The glass of a tube from x to x + long with its middle at the height y: a narrow part and a round end that glows."""
    r = belly
    end = x + long - r
    a0 = math.degrees(math.asin(neck / r))
    arc = [(end + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(int(180 - a0), int(a0) - 181, -4)]
    pts = [(x, y + neck), (end - r * math.cos(math.radians(a0)), y + neck), *arc[1:], (end - r * math.cos(math.radians(a0)), y - neck), (x, y - neck)]
    c.path(pts, closed=True, color="muted", width=1.0, fill=fill or tint(IRON, 0.94), layer=BACK)
    if glow:
        cap = [(end + (r - 0.07) * math.cos(math.radians(a)), y + (r - 0.07) * math.sin(math.radians(a))) for a in range(52, -53, -4)]
        c.path(cap, color=GLOW, width=3.2)
    return end + r


def cathode(c, x, y, h=0.56, sign=True):
    """The minus plate: a disc of metal seen from the side, with its wire through the glass."""
    c.segment((x - 0.55, y), (x, y), color="ink", width=1.0)
    c.rounded_rect(x, y - h / 2, x + 0.11, y + h / 2, 0.02, color="ink", width=0.6, fill=tint(IRON, 0.35))
    if sign:
        electron(c, x - 0.75, y, 0.13)


def anode(c, x, y, h=0.7, gap=0.1, sign=True, neck=0.42):
    """The plus plate with a hole in its middle, with its wire up through the glass."""
    for s in (1, -1):
        c.rounded_rect(x, min(y + s * gap / 2, y + s * h / 2), x + 0.13, max(y + s * gap / 2, y + s * h / 2), 0.02, color="ink", width=0.6,
                       fill=tint(IRON, 0.35))
    if sign:
        c.segment((x + 0.065, y + h / 2), (x + 0.065, y + neck + 0.3), color="ink", width=1.0)
        proton(c, x + 0.065, y + neck + 0.46, 0.13)


def bend(x0, x1, y, slope, end, n=16):
    """The path between two plates: a parabola from x0 to x1 and then a straight line to end. slope is that of the line."""
    pts = [(x0 + (x1 - x0) * i / n, y + slope * (x1 - x0) * (i / n) ** 2 / 2) for i in range(n + 1)]
    return [*pts, (end, y + slope * (end - (x0 + x1) / 2))]


__all__ = ["BACK", "CM", "ELECTRON", "FILL", "FULL", "GLOW", "HEAT", "H_ION", "IRON", "MEAN", "PLATES", "PROTON", "RAY", "RUBBER", "WIDE", "anode",
           "balloon", "bend", "cathode", "electron", "figure", "page", "plate", "proton", "tint", "tube"]
