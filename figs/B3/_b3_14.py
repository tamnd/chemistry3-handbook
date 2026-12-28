"""Drawings shared by the figures of B3 Chapter 14, in centimetres (_b3.page). All texts are invented for the chapter.

    row(c, 1.0, 3.0, "GATTACA", 0.4, fills={2: "#..."})   letters in small fields; x is the left edge
    blocks(c, 1.0, 3.0, ["a", "b", None], 1.1, 0.9)        a list of repeats and pieces; gives the middle of each piece
    cas9(c, 4.0, 3.0, 1.0)                                 the protein as two halves with a groove between them
    cut(c, 5.0, 3.0)                                       the mark of a cut
"""

import math

from _b3 import EDGE, PROTEIN, RNA, WRONG, tint
from _b3_01 import words

REPEAT = "CGAGTATCTCG"
PIECES = ("AGGCTTAC", "TCATGGAA", "GTTACCGA", "CAAGTGCT")
FRONT, BACK = "TTACA", "GATT"
INKS = ("#B45309", "#1D4ED8", "#4D7C0F", "#86198F", "#BE123C", "#0E7490")
BLOCK = "#9CA3AF"
TARGET = "ACTTGCATGAACTCTAGTCA"
PALE = "#F3F4F6"


def whole():
    """The invented line of the opening: five repeats with four pieces between them."""
    text, kind = FRONT, [-1] * len(FRONT)
    for k in range(5):
        text += REPEAT
        kind += [9] * len(REPEAT)
        if k < 4:
            text += PIECES[k]
            kind += [k] * len(PIECES[k])
    return text + BACK, kind + [-1] * len(BACK)


def row(c, x, y, text, pitch=0.4, high=0.46, fills=None, inks=None, line="#C9CED6", size=None, width=0.5):
    """Letters in fields from left to right. fills and inks give the colour of a field and of its letter by its number."""
    for k, a in enumerate(text):
        u = x + k * pitch
        c.polygon([(u, y - high / 2), (u + pitch, y - high / 2), (u + pitch, y + high / 2), (u, y + high / 2)], fill=(fills or {}).get(k, "white"), color=line, width=width)
        if a != " ":
            words(c, u + pitch / 2, y, a, colour=(inks or {}).get(k, "ink"), **({"size": size} if size else {}))


def field(c, x0, x1, y, high, fill, colour):
    c.polygon([(x0, y - high / 2), (x1, y - high / 2), (x1, y + high / 2), (x0, y + high / 2)], fill=fill, color=colour, width=0.9)


def blocks(c, x, y, pieces, wide=1.0, piece=1.2, high=0.55, last=True, ends=0.5):
    """A list of repeats (grey) with pieces between them. A piece is a colour, or None for one without a partner."""
    c.segment((x - ends, y), (x + len(pieces) * (wide + piece) + wide * last + ends, y), color=EDGE, width=1.6)
    mid, u = [], x
    for k, ink in enumerate([*pieces, "end"]):
        if k < len(pieces) or last:
            field(c, u, u + wide, y, high, tint(BLOCK, 0.35), EDGE)
            u += wide
        if k < len(pieces):
            field(c, u, u + piece, y, 0.8 * high, "white" if ink is None else tint(ink, 0.35), EDGE if ink is None else ink)
            if ink is None:
                words(c, u + piece / 2, y, "?")
            mid.append(u + piece / 2)
            u += piece
    return mid


def blob(cx, cy, a, b, turn=0.0, dent=0.0, n=48):
    """An uneven oval."""
    t = math.radians(turn)
    pts = []
    for k in range(n):
        v = 2 * math.pi * k / n
        r = 1 + 0.05 * math.sin(3 * v + 0.6) - dent * max(0.0, math.cos(v - math.radians(dent and 270))) ** 6
        p, q = a * r * math.cos(v), b * r * math.sin(v)
        pts.append((cx + p * math.cos(t) - q * math.sin(t), cy + p * math.sin(t) + q * math.cos(t)))
    return pts


def cas9(c, x, y, s=1.0, pale=0.78, apart=1.0):
    """The protein from the side: a half above and a half below, with the groove for the strands at the height y."""
    c.polygon(blob(x - 0.15 * s, y + 1.05 * s * apart, 2.0 * s, 0.95 * s, 4), fill=tint(PROTEIN, pale), color=PROTEIN, width=1.2)
    c.polygon(blob(x + 0.2 * s, y - 1.0 * s * apart, 2.15 * s, 0.9 * s, -4), fill=tint(PROTEIN, pale - 0.12), color=PROTEIN, width=1.2)


def cut(c, x, y, r=0.17, colour=WRONG):
    """The place of a cut: a small lightning-like mark across a strand."""
    c.path([(x + 0.09, y + 1.6 * r), (x - 0.07, y + 0.25 * r), (x + 0.07, y - 0.25 * r), (x - 0.09, y - 1.6 * r)], color=colour, width=1.8)


def ladder(c, x0, x1, y, apart=0.5, step=0.22, colour="#1E3A8A", pale=0.45, ends=True, width=1.6):
    """A straight double strand as two lines with their pairs."""
    n = max(1, round((x1 - x0) / step))
    for k in range(n):
        u = x0 + (k + 0.5) * (x1 - x0) / n
        c.segment((u, y - apart / 2), (u, y + apart / 2), color=tint(colour, pale), width=1.0)
    c.segment((x0, y + apart / 2), (x1, y + apart / 2), color=colour, width=width)
    c.segment((x0, y - apart / 2), (x1, y - apart / 2), color=colour, width=width)


__all__ = ["BACK", "BLOCK", "FRONT", "INKS", "PALE", "PIECES", "REPEAT", "RNA", "TARGET", "blob", "blocks", "cas9", "cut", "field", "ladder", "row", "whole"]
