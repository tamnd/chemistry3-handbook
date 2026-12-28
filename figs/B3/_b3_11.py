"""Drawings and numbers shared by the figures of B3 Chapter 11, in centimetres (_b3.page).

    piece(c, 1.0, 2.0, "G", "CTTAA")              a piece of DNA after a cut: letters above from 5' to 3', below from 3' to 5'; b=4 moves the lower strand
    cutline(c, 1.0, 2.0, 0, 4)                    the way of a cut through a double strand, behind the letter 0 above and 4 below
    bar(c, 1.0, 3.0, 2.0, -0.4, 0.0, LIKE)        a joined or free end without letters: two strands as bars
    round_dna(c, 6.0, 4.0, 2.0, marks)            a ring of DNA
    knife(c, 5.0, 3.0)                            the enzyme: two halves that hold the DNA
    free, tied = ends(4, 5386)                    joined share of a thread with 4 free letters

The numbers of the text are computed here once more, and a wrong one stops the figures.
"""

import csv
import math
from pathlib import Path

from _b3 import DNA, EDGE, GREY, PROTEIN, tint
from _b3_01 import scissors, words
from _b3_strand import APART, PITCH, end, partner, strand

HOST, GUEST, KNIFE, SEAM, MARK = DNA, "#B45309", PROTEIN, "#BE123C", "#7C3AED"
DATA = Path(__file__).resolve().parents[2] / "data" / "B3"
RT = 8.314462618e-3 * 310.15
AVOGADRO = 6.02214076e23


def rows(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def hold(k):
    """The constant of k free letters between two long pieces, in L/mol: k + 1 steps of -5.9 kJ/mol and a start of +8.1."""
    return math.exp((5.9 * (k + 1) - 8.1) / RT)


def crowd(n):
    """The concentration of one end of a thread of n pairs around the other end, in mol/L."""
    far = math.sqrt(2 * 50 * 0.34 * n) * 1e-8                     # dm
    return 1 / (AVOGADRO * 4 / 3 * math.pi * far ** 3)


def closed(k, n):
    x = hold(k) * crowd(n)
    return x / (1 + x)


assert abs(crowd(5386) * 1e9 - 5) < 0.3
assert [float(f"{closed(k, 5386):.1e}") for k in (4, 8, 12)] == [2.0e-5, 1.6e-1, 1.0]


def piece(c, x, y, top, bottom, a=0, b=0, pitch=PITCH, marks=True, **kw):
    """The letters of both strands as they stand on the page; a and b are the columns where they begin. Gives the x of column 0 and the pitch."""
    if bottom:
        strand(c, x + b * pitch, y, bottom, True, "right", pitch, ends=False, **kw)
        if marks:
            end(c, x + b * pitch - 0.16, y, "3", "left")
            end(c, x + (b + len(bottom) - 0.5) * pitch + 0.12, y, "5", "right")
    if top:
        strand(c, x + a * pitch, y + APART, top, False, "left", pitch, ends=False, **kw)
        if marks:
            end(c, x + (a - 0.5) * pitch - 0.12, y + APART, "5", "left")
            end(c, x + (a + len(top) - 1) * pitch + 0.16, y + APART, "3", "right")


def halves(word, cut):
    """The two pieces of a word that reads the same twice, cut behind `cut` letters: (top, bottom, a, b) each."""
    low = partner(word)
    n = len(word) - cut
    return (word[:cut], low[:n], 0, 0), (word[cut:], low[n:], cut, n)


def cutline(c, x, y, above, below, pitch=PITCH, colour=SEAM):
    """The way of a cut: down through the upper strand behind letter number `above` (counted from 0), along the middle, down through the lower one."""
    p, q, m = x + (above + 0.27) * pitch, x + (below + 0.73) * pitch, y + APART / 2
    c.path([(p, y + APART + 0.42), (p, m), (q, m), (q, y - 0.42)], color=colour, width=1.8, dash="dashed")


def block(c, x0, x1, y0, y1, fill, color=EDGE, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def bar(c, x0, x1, y, left=0.0, right=0.0, colour=HOST, gap=0.34, thick=0.13):
    """A double strand as two bars. A positive left or right makes the upper strand longer on that side, a negative one the lower strand."""
    u0, u1 = x0 - max(left, 0), x1 + max(right, 0)
    v0, v1 = x0 - max(-left, 0), x1 + max(-right, 0)
    n = max(1, round((x1 - x0) / 0.2))
    for k in range(n):
        p = x0 + (k + 0.5) * (x1 - x0) / n
        c.segment((p, y), (p, y + gap), color="#B6BCC4", width=0.9)
    block(c, u0, u1, y + gap - thick / 2, y + gap + thick / 2, colour, None)
    block(c, v0, v1, y - thick / 2, y + thick / 2, colour, None)


def arc(x, y, r, a, b, n=60):
    """Points on a circle from a to b in degrees, clockwise from the top."""
    return [(x + r * math.sin(math.radians(a + (b - a) * k / n)), y + r * math.cos(math.radians(a + (b - a) * k / n))) for k in range(n + 1)]


def round_dna(c, x, y, r, parts=((0, 360, DNA),), gap=0.16, width=2.6):
    """A ring of DNA as two circles; parts are (from, to, colour) in degrees, clockwise from the top."""
    for a, b, ink in parts:
        n = max(6, round((b - a) / 2))
        for k in range(n):
            t = math.radians(a + (b - a) * (k + 0.5) / n)
            c.segment((x + (r - gap / 2) * math.sin(t), y + (r - gap / 2) * math.cos(t)), (x + (r + gap / 2) * math.sin(t), y + (r + gap / 2) * math.cos(t)), color=tint(ink, 0.6), width=0.8)
        for d in (-gap / 2, gap / 2):
            c.path(arc(x, y, r + d, a, b, max(6, round(abs(b - a) / 3))), color=ink, width=width)


def knife(c, x, y, s=1.0, colour=KNIFE):
    """The enzyme round a double strand that you see from its end or from the side: two equal halves, one behind the other."""
    for d, pale in ((-1, 0.45), (1, 0.72)):
        pts = [(x + d * 0.5 * s + 0.62 * s * math.cos(t) * (1 + 0.1 * math.cos(3 * t)), y + 0.95 * s * math.sin(t) * (1 + 0.06 * math.cos(2 * t))) for t in (2 * math.pi * k / 48 for k in range(48))]
        c.polygon(pts, fill=tint(colour, pale), color=colour, width=1.2)


def chip(c, x, y, text, colour=GREY, w=None, h=0.56, pale=0.86):
    """Words in a small field; (x, y) is its middle."""
    w = w or 0.35 + 0.19 * len(text)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, fill=tint(colour, pale), color=colour, width=0.8)
    words(c, x, y, text)


__all__ = ["APART", "DATA", "EDGE", "GREY", "GUEST", "HOST", "KNIFE", "MARK", "PITCH", "RT", "SEAM", "arc", "bar", "block", "chip", "closed", "crowd", "cutline", "end", "halves", "hold", "knife", "piece", "round_dna", "rows",
           "scissors"]
