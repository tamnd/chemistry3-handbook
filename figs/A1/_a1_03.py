"""Shared by the figures of A1, Chapter 3: a saucer with a heap of powder, a labelled bottle, a balance with its display, a paper with a
folded corner, a flask, a burette, a tablet, and the three things that carry a unit: an ammeter, a clock and a weight.

The canvas is in centimetres (_a1.page), and each thing stands with its foot at y and its middle at x.
"""

import math

import numpy as np
from _a1 import ANALYTE, GREY, INDICATOR, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, strip, tint

W = 13.46                                # the width of a page across the text, in centimetres
GLASS, RIM = "#EAF2F6", "#7C97A6"        # glass and its edge
POWDER, SHADE = "#FBFAF5", "#8B8B80"     # a white powder and its edge
PAPER, METAL = "#FFFEF7", "#D5D9DE"
BASE, SALT, GAS = "#B45309", "#1D4ED8", "#4D7C0F"      # the base, the standard and the carbon dioxide of this chapter
SMALL = "footnotesize"


def saucer(c, x, y, w=2.2, fill=GLASS):
    """A flat dish. Gives the height of its floor."""
    way = [(-0.5, 0.17), (-0.36, 0.05), (-0.3, 0), (0.3, 0), (0.36, 0.05), (0.5, 0.17), (0.46, 0.17), (0.33, 0.075), (-0.33, 0.075), (-0.46, 0.17)]
    c.polygon([(x + w * a, y + w * b) for a, b in way], fill=fill, color=RIM, width=0.9)
    return y + 0.075 * w


def heap(c, x, y, w=1.4, h=0.6, fill=POWDER, edge=SHADE, seed=1, grains=26):
    """A heap of powder on the height y, w wide and h high, with some grains on it."""
    t = np.linspace(-1, 1, 41)
    c.polygon([(x + w / 2 * a, y + h * (1 - a * a) ** 1.3) for a in t], fill=fill, color=edge, width=0.8)
    rng = np.random.default_rng(seed)
    for _ in range(grains):
        a = rng.uniform(-0.75, 0.75)
        c.circle((x + w / 2 * a, y + h * (1 - a * a) ** 1.3 * rng.uniform(0.12, 0.85)), 0.018, n=8, fill=edge, color=None)


def crust(c, x, y, w=1.4, h=0.3, seed=1):
    """A wet crust: a flat pool with a few lumps in it."""
    t = np.linspace(0, math.pi, 30)
    c.polygon([(x + w / 2 * math.cos(a), y + 0.42 * h * math.sin(a) ** 0.5) for a in t], fill="#CFE5F0", color="#5F93B5", width=0.8)
    for k, (a, r) in enumerate(((-0.28, 0.13), (-0.08, 0.17), (0.14, 0.12), (0.3, 0.09))):
        c.circle((x + a * w, y + 0.12 * h + r * 0.6), r, n=7 + k, fill="#EEF4F4", color=SHADE, width=0.6)


def bottle(c, x, y, w=1.7, h=2.6, words=(), fill="#DCEAF1", full=0.75, cap=True, colour="ink", size="", line=0.4):
    """A bottle with a label. words are the lines of the label. Gives the height of its top."""
    s, n = 0.72 * h, 0.17 * w
    way = [(-w / 2, y + 0.06), (-w / 2 + 0.06, y), (w / 2 - 0.06, y), (w / 2, y + 0.06), (w / 2, y + s), (n, y + s + 0.13 * h), (n, y + h), (-n, y + h),
           (-n, y + s + 0.13 * h), (-w / 2, y + s)]
    c.polygon([(x + a, b) for a, b in way], fill="white", color=RIM, width=1.0)
    if full:
        top = y + min(full, 1) * s
        c.polygon([(x - w / 2 + 0.05, y + 0.05), (x + w / 2 - 0.05, y + 0.05), (x + w / 2 - 0.05, top), (x - w / 2 + 0.05, top)], fill=fill, color=None)
    if cap:
        c.rounded_rect(x - n - 0.05, y + 0.93 * h, x + n + 0.05, y + 1.07 * h, 0.04, fill="#4B5563", color="#374151", width=0.7)
    if words:
        high = line * len(words) + 0.12
        m = y + 0.42 * s
        c.polygon([(x - w / 2 + 0.03, m - high / 2), (x + w / 2 - 0.03, m - high / 2), (x + w / 2 - 0.03, m + high / 2), (x - w / 2 + 0.03, m + high / 2)],
                  fill=PAPER, color="muted", width=0.6)
        for k, t in enumerate(words):
            c.text((x, m + line * ((len(words) - 1) / 2 - k)), STRUT + t, color=colour, size=size)
    return y + 1.07 * h


def balance(c, x, y, w=2.6, show="0.5105 g", colour="ink"):
    """A balance with its display. Gives the height of its pan."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + 0.44 * w, y + 0.72), (x - 0.44 * w, y + 0.72)], fill=METAL, color="#6B7280", width=1.0)
    c.rounded_rect(x - 0.33 * w, y + 0.12, x + 0.33 * w, y + 0.6, 0.05, fill="#EEF6E8", color="#6B7280", width=0.7)
    c.text((x, y + 0.36), STRUT + show, color=colour)
    c.segment((x, y + 0.72), (x, y + 0.86), color="#6B7280", width=3)
    c.rounded_rect(x - 0.4 * w, y + 0.86, x + 0.4 * w, y + 0.95, 0.03, fill="#C3C9D0", color="#6B7280", width=0.8)
    return y + 0.95


def paper(c, x, y, w, h, fold=0.35, fill=PAPER, colour="muted"):
    """A sheet with its lower left corner at (x, y) and its upper right corner folded."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h - fold), (x + w - fold, y + h), (x, y + h)], fill=fill, color=colour, width=0.9)
    c.path([(x + w - fold, y + h), (x + w - fold, y + h - fold), (x + w, y + h - fold)], color=colour, width=0.7)


def flask(c, x, y, h=1.6, fill="#EDF4F7", level=0.4):
    """A conical flask with a liquid up to the part `level` of its cone."""
    k, foot, neck = h / 1.6, 0.66, 0.2
    side = lambda z: foot - (foot - neck) * min(z / 1.15, 1)
    c.polygon([(x + k * a, y + k * b) for a, b in ((-foot + 0.05, 0), (foot - 0.05, 0), (foot, 0.07), (neck, 1.15), (neck, 1.6), (-neck, 1.6), (-neck, 1.15), (-foot, 0.07))],
              fill="white", color=RIM, width=1.0)
    if level:
        z = 1.15 * level
        c.polygon([(x + k * a, y + k * b) for a, b in ((-foot + 0.08, 0.04), (foot - 0.08, 0.04), (side(z) - 0.03, z), (-side(z) + 0.03, z))], fill=fill, color=None)
        c.segment((x - k * (side(z) - 0.03), y + k * z), (x + k * (side(z) - 0.03), y + k * z), color=RIM, width=0.7)
    return y + h


def tube(c, x, y, h=3.0, w=0.34, full=0.6, fill="#F3D9B8", marks=11):
    """A burette with its tip at (x, y): a tap, a scale, and the liquid up to the part `full`."""
    c.polygon([(x - 0.03, y), (x + 0.03, y), (x + 0.08, y + 0.3), (x - 0.08, y + 0.3)], fill=fill, color=RIM, width=0.8)
    a, b = y + 0.42, y + h
    c.polygon([(x - w / 2, a), (x + w / 2, a), (x + w / 2, b), (x - w / 2, b)], fill="white", color=None)
    c.polygon([(x - w / 2, a), (x + w / 2, a), (x + w / 2, a + full * (b - a)), (x - w / 2, a + full * (b - a))], fill=fill, color=None)
    c.path([(x - w / 2, b), (x - w / 2, a), (x - 0.08, y + 0.3), (x + 0.08, y + 0.3), (x + w / 2, a), (x + w / 2, b)], color=RIM, width=1.0)
    for i in range(marks):
        z = a + 0.1 + (b - a - 0.25) * i / (marks - 1)
        c.segment((x - w / 2, z), (x - w / 2 + (0.6 if i % 5 == 0 else 0.35) * w, z), color="ink", width=0.5)
    c.segment((x - 0.26, y + 0.35), (x + 0.26, y + 0.35), color="#4B5563", width=2.6)
    return b


def drop(c, x, y, r=0.09, fill="#F3D9B8", colour=BASE):
    """A falling drop with its middle at (x, y)."""
    t = np.linspace(-210, 30, 25)
    c.polygon([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in t] + [(x, y + 2.1 * r)], fill=fill, color=colour, width=0.7)


def tablet(c, x, y, w=1.3):
    """A white tablet with a line across it."""
    t = np.linspace(0, 2 * math.pi, 50)
    c.polygon([(x + w / 2 * math.cos(a), y - 0.14 + 0.24 * w * math.sin(a)) for a in t], fill="#E5E5DD", color=SHADE, width=0.9)
    c.polygon([(x + w / 2 * math.cos(a), y + 0.24 * w * math.sin(a)) for a in t], fill="white", color=SHADE, width=0.9)
    c.segment((x - 0.2 * w, y - 0.17 * w), (x + 0.2 * w, y + 0.17 * w), color=SHADE, width=0.9)


def ammeter(c, x, y, r=0.45):
    """An instrument for a current, with its middle at (x, y)."""
    c.circle((x, y), r, n=50, fill="white", color="ink", width=1.1)
    c.text((x, y), STRUT + r"\textbf{A}")


def clock(c, x, y, r=0.45, hand=80):
    """A clock with its middle at (x, y)."""
    c.circle((x, y), r, n=50, fill="white", color="ink", width=1.1)
    for a in range(0, 360, 30):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 0.82 * r * u, y + 0.82 * r * v), (x + 0.93 * r * u, y + 0.93 * r * v), color="ink", width=0.7)
    c.segment((x, y), (x + 0.45 * r * math.cos(math.radians(90 - hand / 2)), y + 0.45 * r * math.sin(math.radians(90 - hand / 2))), color="ink", width=1.5)
    c.segment((x, y), (x + 0.75 * r * math.cos(math.radians(90 - hand)), y + 0.75 * r * math.sin(math.radians(90 - hand))), color="ink", width=1.0)


def weight(c, x, y, h=0.9):
    """A weight of steel with its foot at y."""
    k = h / 0.9
    c.polygon([(x - 0.3 * k, y), (x + 0.3 * k, y), (x + 0.3 * k, y + 0.6 * k), (x + 0.12 * k, y + 0.68 * k), (x - 0.12 * k, y + 0.68 * k), (x - 0.3 * k, y + 0.6 * k)],
              fill=METAL, color="#4B5563", width=1.0)
    c.circle((x, y + 0.78 * k), 0.13 * k, n=24, fill=METAL, color="#4B5563", width=1.0)


__all__ = ["ANALYTE", "BASE", "GAS", "GLASS", "GREY", "INDICATOR", "METAL", "PAPER", "POWDER", "PRODUCT", "RIGHT", "RIM", "SALT", "SHADE", "SMALL",
           "STRUT", "TITRANT", "W", "WRONG", "ammeter", "balance", "bottle", "clock", "cross", "crust", "drop", "flask", "heap", "hook", "page", "paper",
           "saucer", "strip", "tablet", "tint", "tube", "weight"]
