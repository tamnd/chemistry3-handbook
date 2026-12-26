"""Shared by the figures of A3, Chapter 6: the flame, the burner, the torch, the lamp with a cup, a grid of words and the numbers of the chapter.

The canvas is in centimetres (_a3.page). The element that is asked for is blue, what disturbs is orange and hatched.
"""

import math

from _a3 import ANALYTE, DISTURB, GREY, STRUT, tint
from _a3_numbers import C, H, R, excited

GLOW, HOT, STEEL, GLASS = "#A16207", "#FDE68A", "#64748B", "#CFE8F7"
CALCIUM = 422.673                        # nm, the strong line of the calcium atom (kramida2024)
GUIDE = {"Mn": 50, "Zn": 5000, "Cu": 1000, "Fe": 300}       # micrograms in a litre, for taste and colour (epasecondary2026)
METALS = {"Mn": "manganese", "Zn": "zinc", "Cu": "copper", "Fe": "iron", "Ni": "nickel", "Na": "sodium", "Ca": "calcium", "Mg": "magnesium"}


def share(nm, kelvin):
    """The share of the atoms that are excited, for the ratio 3 of the numbers of states."""
    b = excited(nm, kelvin)
    return b / (1 + b)


def width_pm(nm, kelvin, gram_per_mol):
    """The full width at half height, in pm, that the motion of the atoms gives to a line."""
    return 1000 * nm * math.sqrt(8 * math.log(2) * R * kelvin / (gram_per_mol / 1000)) / C


def step(nm):
    """The step in eV that belongs to a line in nm."""
    return H * C / (nm * 1e-9) / 1.602176634e-19


def bell(x, middle, wide, high=1.0):
    """A bell curve with the full width `wide` at half height."""
    return high * math.exp(-4 * math.log(2) * ((x - middle) / wide) ** 2)


def words(c, x, y, *rows, pos="center", color="ink", line=0.42):
    """Rows of words, the first one at (x, y)."""
    for k, t in enumerate(rows):
        c.text((x, y - k * line), STRUT + t, pos=pos, color=color, gap=0)


def flame(c, x, y, w, h, fill=HOT, edge=GLOW, lean=0.0, core=True):
    """A flame that stands on (x, y)."""
    def shape(w, h):
        side = [(math.sin(math.pi * t ** 0.62) * w / 2 * (1 - 0.25 * t) + 0.22 * w * (1 - t), h * t) for t in [(k / 40) ** 1.8 for k in range(41)]]
        return [(x + a + lean * b, y + b) for a, b in side] + [(x - a + lean * b, y + b) for a, b in reversed(side[:-1])]
    c.polygon(shape(w, h), fill=tint(fill, 0.25), color=edge, width=0.9)
    if core:
        c.polygon(shape(0.45 * w, 0.4 * h), fill="white", color=edge, width=0.5)


def burner(c, x, y, h=1.0, w=0.44):
    """A burner under a flame that stands on (x, y)."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h), (x - w / 2, y - h)], fill=tint(STEEL, 0.7), color=STEEL, width=0.9)
    c.polygon([(x - w, y - h), (x + w, y - h), (x + 1.2 * w, y - h - 0.18), (x - 1.2 * w, y - h - 0.18)], fill=tint(STEEL, 0.5), color=STEEL, width=0.9)


def atom(c, x, y, r=0.13, color=ANALYTE, bright=False, open_=False):
    """One atom, full for the element that is asked for. bright gives it rays, open_ makes it an ion."""
    if bright:
        for k in range(8):
            a = math.pi * k / 4
            c.segment((x + 1.35 * r * math.cos(a), y + 1.35 * r * math.sin(a)), (x + 2.2 * r * math.cos(a), y + 2.2 * r * math.sin(a)), color=GLOW, width=1.2)
    c.circle((x, y), r, n=24, fill="white" if open_ else color, color=color, width=1.3 if open_ else 0.6)


def ion(c, x, y, r=0.17, color=ANALYTE):
    """An ion: an open circle with a plus."""
    atom(c, x, y, r, color, open_=True)
    k = 0.55 * r
    c.segment((x - k, y), (x + k, y), color=color, width=1.1)
    c.segment((x, y - k), (x, y + k), color=color, width=1.1)


def electron(c, x, y):
    """A free electron: a small dark dot with a minus beside it."""
    c.circle((x, y), 0.05, n=12, fill="ink", color="ink", width=0.4)
    c.segment((x + 0.09, y + 0.09), (x + 0.21, y + 0.09), color="ink", width=0.8)


def wave(c, x0, y0, x1, y1, color=GLOW, amp=0.09, turns=None, head=True, width=1.1):
    """Light on its way from (x0, y0) to (x1, y1)."""
    d = math.hypot(x1 - x0, y1 - y0)
    n = turns or max(2, round(d / 0.32))
    u, v = (x1 - x0) / d, (y1 - y0) / d
    end = d - 0.2 if head else d
    pts = [(x0 + u * s - v * amp * math.sin(2 * math.pi * n * s / end), y0 + v * s + u * amp * math.sin(2 * math.pi * n * s / end)) for s in [end * k / (12 * n) for k in range(12 * n + 1)]]
    c.path(pts, color=color, width=width)
    if head:
        c.arrow((x0 + u * (d - 0.24), y0 + v * (d - 0.24)), (x1, y1), color=color, width=width)


def grid(c, x0, y1, widths, rows, h=0.62, head=GREY, left=True, inks=None):
    """A table of words with its upper left corner at (x0, y1). The first row is the head. inks gives a colour for a column."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    y = y1
    for k, row in enumerate(rows):
        n = max(len(t) if isinstance(t, (list, tuple)) else 1 for t in row)
        tall = h + 0.42 * (n - 1)
        if k == 0:
            c.polygon([(x0, y), (xs[-1], y), (xs[-1], y - tall), (x0, y - tall)], fill=tint(head, 0.85), color=None)
        for j, t in enumerate(row):
            t = [t] if isinstance(t, str) else list(t)
            ink = (inks or {}).get(j, "ink")
            for i, s in enumerate(t):
                at = y - tall / 2 + 0.21 * (len(t) - 1) - 0.42 * i
                if s:
                    c.text((xs[j] + 0.14, at) if left else ((xs[j] + xs[j + 1]) / 2, at), s if s.startswith("$") else STRUT + s, pos="right" if left else "center", gap=0, color=ink)
        y -= tall
        c.segment((x0, y), (xs[-1], y), color="muted" if k else "ink", width=0.5 if k else 1.0)
    return y


__all__ = ["ANALYTE", "CALCIUM", "DISTURB", "GLASS", "GLOW", "GREY", "GUIDE", "HOT", "METALS", "STEEL", "STRUT", "atom", "bell", "burner", "electron", "flame", "grid",
           "ion", "share", "step", "tint", "wave", "width_pm", "words"]
