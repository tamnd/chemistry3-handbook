"""Drawings shared by the figures of B3 Chapter 12, in units of nearly a centimetre: page(c, FULL, h) makes the full width 13.6.

    way(c, 1.0, 5.0, 3.0, SHORT)            a strand as an arrow with half a head at its 3' end; to the left when x1 < x0
    rungs(c, 1.0, 5.0, 3.0, 3.4)            the pairs between two strands
    tube(c, 2.0, 1.0, glow=0.5)             a small tube with a lid; (x, y) is its lowest point
    tile(c, 2.0, 1.0, "G")                  a letter as a small square
    CURVES["D3"], above("D3")               the light of a glass in 40 cycles, and the light above its ground
"""

import csv
from pathlib import Path

from _b3 import DNA, EDGE, STRUT, tint
from _b3_strand import FILL, SIGN, primer

OLD, LONG_ONE, SHORT_ONE = "#8B929C", "#8FA8E0", DNA
TO_RIGHT, TO_LEFT = "#C2410C", "#2563EB"                 # the two primers
GLOW = "#22C55E"
FOLDER = Path(__file__).resolve().parents[2] / "data" / "B3" / "real-curves" / "extract"
ROWS = list(csv.DictReader((FOLDER / "curves.csv").open(encoding="utf-8")))
GLASSES = {r["glass"]: (float(r["copies"]), float(r["crossing_of_the_authors"])) for r in csv.DictReader((FOLDER / "glasses.csv").open(encoding="utf-8"))}
CURVES = {g: [float(r[g]) for r in ROWS] for g in GLASSES}


def page(c, width, height):
    """As _b3.page, with a full width of 13.6 units, so that a frame from 0.1 to 13.5 stands inside the picture."""
    c.view(0, 13.6, 0, 13.6 * height / width)


def above(name):
    """The light above the ground. The ground is the mean of five cycles that end about seven before the crossing point."""
    light = CURVES[name]
    last = max(4, int(GLASSES[name][1]) - 6)
    first = max(2, last - 4)
    ground = sum(light[first - 1:last]) / (last - first + 1)
    return [v - ground for v in light]


def way(c, x0, x1, y, colour=SHORT_ONE, height=0.11, under=False):
    """A strand from its 5' end at x0 to its 3' end at x1; under turns the half head down."""
    primer(c, x0, x1, y, colour=colour, height=-height if under else height)


def rungs(c, x0, x1, y0, y1, step=0.22, colour="#CBD5E1"):
    n = max(1, round(abs(x1 - x0) / step))
    for k in range(n):
        x = x0 + (k + 0.5) * (x1 - x0) / n
        c.segment((x, y0), (x, y1), color=colour, width=0.8)


def tube(c, x, y, w=1.1, h=2.2, level=0.62, glow=0.0, fill="#BFD9EC"):
    """A small tube with a lid. glow from 0 to 1 is the light of the dye."""
    a, b, k = x - w / 2, x + w / 2, y + 0.42 * h
    v = y + level * h
    ink = tint(GLOW, 1 - glow) if glow else tint(fill, 0.35)
    m = 0.2 * w
    if v > k:
        c.polygon([(x - m, y + 0.04), (x + m, y + 0.04), (b, k), (b, v), (a, v), (a, k)], fill=ink, color=None)
    c.path([(a, y + h), (a, k), (x - m, y), (x + m, y), (b, k), (b, y + h)], color=EDGE, width=1.3)
    c.rounded_rect(a - 0.08, y + h, b + 0.08, y + h + 0.2, 0.05, fill="#E5E7EB", color=EDGE, width=1.0)


def tile(c, x, y, letter, size=0.36):
    """A letter as a small square in its colour, for strands that fold."""
    c.rounded_rect(x - size / 2, y - size / 2, x + size / 2, y + size / 2, 0.05, fill=FILL[letter], color="#475569", width=0.6)
    c.text((x, y), STRUT + letter, color=SIGN[letter], gap=0)


__all__ = ["CURVES", "GLASSES", "GLOW", "LONG_ONE", "OLD", "SHORT_ONE", "TO_LEFT", "TO_RIGHT", "above", "rungs", "tile", "tube", "way"]
