"""Shared by the figures of F2, Chapter 2: labels, and the bottles and cans that carry them.

A drawing is in centimetres. Each figure that shows a pictogram has COLOURS = "real" in its own module. The labels are drawings of this
book. Their names of hazards are the English words of Regulation (EC) No 1272/2008, and no label shows a real product.
"""

import math

from _f2_ghs import pictogram

from chb.figlib import tint

GLASS = "#8FA9B8"
BROWN = "#8A5A2B"        # the glass of a brown bottle
STEEL = "#5F6B78"
LIQUID = "#3B78A8"
MARK = "#1D4ED8"         # what a figure points at
PAPER = "#FFFFFF"

SAY = {  # the words of Annex III, English
    "H220": "Extremely flammable gas", "H222": "Extremely flammable aerosol", "H225": "Highly flammable liquid and vapour",
    "H226": "Flammable liquid and vapour", "H229": "Pressurised container: May burst if heated",
    "H270": "May cause or intensify fire; oxidiser", "H272": "May intensify fire; oxidiser",
    "H280": "Contains gas under pressure; may explode if heated", "H290": "May be corrosive to metals",
    "H302": "Harmful if swallowed", "H304": "May be fatal if swallowed and enters airways",
    "H314": "Causes severe skin burns and eye damage", "H315": "Causes skin irritation", "H318": "Causes serious eye damage",
    "H319": "Causes serious eye irritation", "H336": "May cause drowsiness or dizziness", "H350": "May cause cancer",
    "H351": "Suspected of causing cancer", "H410": "Very toxic to aquatic life with long lasting effects",
}


def left(c, x, y, words, size="small", color="ink", step=0.42):
    """Lines of text that start at x; y is the middle of the first line. Gives the y of the next line."""
    for line in [words] if isinstance(words, str) else words:
        if line:
            c.text((x, y), line, pos="right", size=size, color=color, gap=0)
        y -= step
    return y


def card(c, x0, y0, x1, y1, fill=PAPER, color="ink", width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width)


def pictures(c, x, y, r, codes, gap=0.12):
    """A row of pictograms; x is the left corner of the first one."""
    for i, code in enumerate(codes):
        pictogram(c, x + r + i * (2 * r + gap), y, r, code)


def bottle(c, x, y, w, h, neck=0.42, cap=0.5, colour=GLASS, k=0.72, cap_colour=STEEL):
    """A round bottle from the side; (x, y) is the middle of its floor. h is the height without the cap."""
    s, n = h - 0.34 * w, neck * w / 2
    pts = [(x - w / 2, y + 0.1), (x - w / 2 + 0.1, y), (x + w / 2 - 0.1, y), (x + w / 2, y + 0.1), (x + w / 2, y + s)]
    pts += [(x + n + (w / 2 - n) * math.cos(t), y + s + (h - s - 0.2) * math.sin(t)) for t in [i * math.pi / 24 for i in range(1, 13)]]
    pts += [(x + n, y + h), (x - n, y + h)]
    pts += [(2 * x - a, b) for a, b in reversed(pts[4:-2])]
    c.path(pts, closed=True, fill=tint(colour, k), color=colour, width=1.1)
    c.rounded_rect(x - n - 0.08, y + h - 0.02, x + n + 0.08, y + h + cap, 0.06, fill=tint(cap_colour, 0.35), color=cap_colour, width=0.8)


def can(c, x, y, w, h, colour=STEEL, k=0.75):
    """A spray can; (x, y) is the middle of its floor and h the height of its body."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.12, fill=tint(colour, k), color=colour, width=1.0)
    c.path([(x - w / 2 + 0.05, y + h), (x - 0.24 * w, y + h + 0.28), (x + 0.24 * w, y + h + 0.28), (x + w / 2 - 0.05, y + h)], closed=True,
           fill=tint(colour, 0.5), color=colour, width=0.8)
    c.rounded_rect(x - 0.13 * w, y + h + 0.28, x + 0.13 * w, y + h + 0.62, 0.04, fill="white", color="ink", width=0.8)


def cylinder(c, x, y, w, h, colour=STEEL, k=0.6):
    """A tall gas bottle with its valve."""
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - w / 2)]
    pts += [(x + w / 2 * math.cos(t), y + h - w / 2 + w / 2 * math.sin(t)) for t in [i * math.pi / 24 for i in range(1, 24)]]
    pts += [(x - w / 2, y + h - w / 2)]
    c.path(pts, closed=True, fill=tint(colour, k), color=colour, width=1.1)
    c.rounded_rect(x - 0.12 * w, y + h - 0.03, x + 0.12 * w, y + h + 0.26, 0.02, fill=tint(colour, 0.2), color=colour, width=0.8)
    c.segment((x - 0.3 * w, y + h + 0.3), (x + 0.3 * w, y + h + 0.3), width=2.4, color=colour)


def flame(c, x, y, h, colour="#E07A1F", inner="#F6C64B"):
    """A flame of a candle, h high, with its foot at (x, y)."""
    def drop(k, dy):
        side = [(0.0, 0.0), (0.16, 0.06), (0.24, 0.2), (0.22, 0.38), (0.13, 0.62), (0.05, 0.84), (0.0, 1.0)]
        pts = [(x + k * h * a, y + dy + k * h * b) for a, b in side] + [(x - k * h * a, y + dy + k * h * b) for a, b in reversed(side[1:-1])]
        return pts
    c.path(drop(1.0, 0), closed=True, smooth=True, fill=colour, color=None)
    c.path(drop(0.55, 0.04 * h), closed=True, smooth=True, fill=inner, color=None)


def number(c, p, n, colour=MARK, r=0.2):
    c.circle(p, r, fill=colour, color=None)
    c.text(p, str(n), color="white", gap=0)
