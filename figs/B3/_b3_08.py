"""The genetic code as the figures of B3 Chapter 8 draw it: the table as a square and as a wheel, a message in words, beads for amino acids and a transfer RNA. The canvas is in centimetres (_b3.page).

    CODE["UUU"], SHORT["F"], WATER["F"]      "F", "Phe", 2.8; from data/B3/genetic-code
    ink("F")                                 the colour of its kind, as in B1; a stop word is dark grey
    square(c, 0.2, 8.6)                      all 16 blocks
    wheel(c, 9.8, 4.4, 3.4)                  the wheel; (x, y) is its middle, and the number the radius with the names
    word_strip(c, 1.0, 3.0, "AUGGCC")        a message in fields, with a frame around each word; gives the middle of each word
    bead(c, 3.0, 3.0, "F"); beads(c, 1.0, 3.0, "FFLK")
    carrier(c, 3.0, 4.0, "GAA", "F")        a transfer RNA in the form of an L from the front, word below and load above
    PATH[(3, "P")], UNITS                    the places and the units of the entry 1EHZ, from data/B3/transfer-rna
"""

import csv
import itertools
import math
from pathlib import Path

from _b3 import EDGE, GREY, RNA, WRONG, tint
from _b3_01 import words
from _b3_strand import FILL, SIGN

DATA = Path(__file__).resolve().parents[2] / "data" / "B3"
KIND = {"oily": "#B45309", "polar": "#4D7C0F", "plus": "#1D4ED8", "minus": "#BE123C", "none": "#6B7280", "stop": "#1F2937"}
OF = {**dict.fromkeys("AVLIMFWP", "oily"), **dict.fromkeys("STNQCYH", "polar"), **dict.fromkeys("KR", "plus"), **dict.fromkeys("DE", "minus"), "G": "none", "*": "stop"}
UCAG = "UCAG"


def _rows(folder, name):
    with open(DATA / folder / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


CODE = {r["word"]: r["letter"] for r in _rows("genetic-code", "words")}
SHORT = {**{r["letter"]: r["short"] for r in _rows("genetic-code", "amino-acids")}, "*": "stop"}
WATER_INDEX = {r["letter"]: float(r["hydropathy"]) for r in _rows("genetic-code", "amino-acids")}
PATH = {(int(r["number"]), r["atom"]): tuple(float(r[a + "_A"]) for a in "xyz") for r in _rows("transfer-rna", "path")}
UNITS = "".join(r["unit"] for r in _rows("transfer-rna", "path") if r["atom"] == "P")


def ink(amino):
    return KIND[OF[amino]]


def pale(amino, share=0.8):
    return tint(ink(amino), share)


def changes():
    """All 549 changes of one letter: (place of the letter, word, amino acid before, amino acid after)."""
    for word, amino in CODE.items():
        for k, a in itertools.product(range(3), UCAG):
            if amino != "*" and a != word[k]:
                yield k, word, amino, CODE[word[:k] + a + word[k + 1:]]


def runs(two, code=CODE):
    """The words of a block as runs of the same meaning: [(first, last, amino acid)]."""
    out = []
    for k, a in enumerate(UCAG):
        amino = code[two + a]
        if out and out[-1][2] == amino:
            out[-1][1] = k
        else:
            out.append([k, k, amino])
    return out


def block(c, x, y, two, w=1.5, line=0.42, hot=(), blank=(), code=CODE, each=False):
    """The four words of a block with its upper left corner at (x, y). hot are words with a thick frame; blank ones have no name.
    each=True writes the name beside each word."""
    for i, j, amino in [(k, k, code[two + a]) for k, a in enumerate(UCAG)] if each else runs(two, code):
        top, low = y - i * line, y - (j + 1) * line
        c.polygon([(x, low), (x + w, low), (x + w, top), (x, top)], fill=pale(amino), color="white", width=1.0)
        words(c, x + 0.73 * w, (top + low) / 2, "?" if any(two + UCAG[k] in blank for k in range(i, j + 1)) else SHORT[amino], colour=ink(amino))
        for k in range(i, j + 1):
            words(c, x + 0.27 * w, y - (k + 0.5) * line, two + UCAG[k])
    for k, a in enumerate(UCAG):
        if two + a in hot:
            c.rounded_rect(x + 0.02, y - (k + 1) * line + 0.02, x + w - 0.02, y - k * line - 0.02, 0.05, color="ink", width=1.3)


def square(c, x, y, w=1.5, line=0.42, gap=0.08, hot=()):
    """All 64 words; the first letter chooses the row of blocks and the middle one the column."""
    for i, a in enumerate(UCAG):
        for j, b in enumerate(UCAG):
            block(c, x + j * (w + gap), y - i * (4 * line + gap), a + b, w, line, hot)


def sector(x, y, r0, r1, a0, a1, n=8):
    """A part of a ring between two angles in degrees, clockwise from the top."""
    def at(r, a):
        t = math.radians(90 - a)
        return x + r * math.cos(t), y + r * math.sin(t)
    steps = [a0 + (a1 - a0) * k / n for k in range(n + 1)]
    return [at(r1, a) for a in steps] + ([at(r0, a) for a in reversed(steps)] if r0 else [(x, y)])


def ring_point(x, y, r, a):
    t = math.radians(90 - a)
    return x + r * math.cos(t), y + r * math.sin(t)


def wheel(c, x, y, r=3.5, names=True, size="footnotesize"):
    """The wheel: first letter inside, third letter outside, and the names of the amino acids at the edge."""
    r1, r2, r4 = 0.22 * r, 0.46 * r, 0.8 * r
    for i, a in enumerate(UCAG):
        c.polygon(sector(x, y, 0, r1, 90 * i, 90 * (i + 1)), fill=tint(FILL[a], 0.75), color="white", width=0.9)
        words(c, *ring_point(x, y, 0.62 * r1, 90 * i + 45), a)
        for j, b in enumerate(UCAG):
            u = 90 * i + 22.5 * j
            c.polygon(sector(x, y, r1, r2, u, u + 22.5), fill=tint(FILL[b], 0.75), color="white", width=0.9)
            words(c, *ring_point(x, y, 0.55 * (r1 + r2), u + 11.25), b)
            for k, k2, amino in runs(a + b):
                v0, v1 = u + 5.625 * k, u + 5.625 * (k2 + 1)
                c.polygon(sector(x, y, r2, r4 if not names else r, v0, v1), fill=pale(amino), color="white", width=0.9)
                if names:
                    words(c, *ring_point(x, y, 0.875 * r, (v0 + v1) / 2), {"*": "stop"}.get(amino, SHORT[amino]), colour=ink(amino), size=size)
                for m in range(k, k2 + 1):
                    words(c, *ring_point(x, y, 0.705 * r, u + 5.625 * (m + 0.5)), UCAG[m], size=size)


def word_strip(c, x, y, letters, w=0.4, h=0.5, first=0, frames=True, hot=(), faded=(), up=None):
    """A message in fields in the colours of its letters. first is the number of the first letter of the first word. Gives the
    middle of each whole word. up draws the frame of a word in this colour."""
    for k, a in enumerate(letters):
        off = k in faded
        c.polygon([(x + k * w, y - h / 2), (x + (k + 1) * w, y - h / 2), (x + (k + 1) * w, y + h / 2), (x + k * w, y + h / 2)],
                  fill=tint(FILL[a], 0.92 if off else 0.62), color="white", width=0.7)
        words(c, x + (k + 0.5) * w, y, a, colour=WRONG if k in hot else "mutedtext" if off else "ink")
        if k in hot:
            c.rounded_rect(x + k * w + 0.02, y - h / 2 - 0.05, x + (k + 1) * w - 0.02, y + h / 2 + 0.05, 0.05, color=WRONG, width=1.5)
    mid = []
    for k in range(first, len(letters) - 2, 3):
        a, b = x + k * w, x + (k + 3) * w
        mid.append((a + b) / 2)
        if frames:
            c.path([(a + 0.05, y - h / 2 - 0.08), (a + 0.05, y - h / 2 - 0.2), (b - 0.05, y - h / 2 - 0.2), (b - 0.05, y - h / 2 - 0.08)], color=up or EDGE, width=1.0)
    return mid


def bead(c, x, y, amino, r=0.3, short=True, blank=False):
    """An amino acid as a bead in the colour of its kind; the stop word is a small dark square."""
    if amino == "*":
        c.rounded_rect(x - 0.36, y - 0.2, x + 0.36, y + 0.2, 0.05, fill=KIND["stop"], color=None)
        words(c, x, y, "stop", colour="white")
        return
    c.circle((x, y), r, fill="white" if blank else pale(amino, 0.72), color=GREY if blank else ink(amino), width=1.1)
    words(c, x, y, "?" if blank else SHORT[amino] if short else amino)


def beads(c, x, y, aminos, step=0.68, r=0.3, short=True):
    """A chain of beads from x to the right."""
    xs = [x + k * step for k in range(len(aminos))]
    real = [u for u, a in zip(xs, aminos, strict=True) if a != "*"]
    if len(real) > 1:
        c.segment((real[0], y), (real[-1], y), color=EDGE, width=1.4)
    for u, a in zip(xs, aminos, strict=True):
        bead(c, u, y, a, r, short)
    return xs


def tooth_word(c, x, y, letters, up=False, w=0.36, pitch=0.42):
    """Three letters as fields that hang from a short line, for the word of a transfer RNA; (x, y) is the middle of the line."""
    d = 1 if up else -1
    c.segment((x - 1.5 * pitch, y), (x + 1.5 * pitch, y), color=RNA, width=2.4)
    for k, a in enumerate(letters):
        u = x + (k - 1) * pitch
        c.polygon([(u - w / 2, y), (u + w / 2, y), (u + w / 2, y + d * 0.46), (u - w / 2, y + d * 0.46)], fill=FILL[a], color="white", width=0.6)
        words(c, u, y + d * 0.23, a, colour=SIGN[a])


def carrier(c, x, y, letters, amino, s=1.0, load=True, flip=False, load_ink=None):
    """A transfer RNA as an L in simple lines. (x, y) is the middle of its word, which hangs below; the load sits at the far end
    of the arm, above and to the side. letters stand from left to right as on the page. Gives the place of the load."""
    f = -1 if flip else 1
    arm = [(x, y), (x, y + 1.55 * s), (x + 0.12 * f * s, y + 2.05 * s), (x + 0.5 * f * s, y + 2.3 * s), (x + 1.75 * f * s, y + 2.3 * s)]
    for width, colour in ((11 * s, RNA), (8.4 * s, tint(RNA, 0.82))):
        c.path(arm, color=colour, width=width)
    for k in range(5):
        v = y + (0.25 + 0.3 * k) * s
        c.segment((x - 0.13 * s, v), (x + 0.13 * s, v), color=tint(RNA, 0.35), width=1.0)
    for k in range(4):
        u = x + f * (0.75 + 0.28 * k) * s
        c.segment((u, y + 2.17 * s), (u, y + 2.43 * s), color=tint(RNA, 0.35), width=1.0)
    tooth_word(c, x, y, letters)
    end = (x + 2.25 * f * s, y + 2.3 * s)
    c.segment((x + 1.75 * f * s, y + 2.3 * s), end, color=RNA, width=1.8)
    out = (end[0] + 0.3 * f, end[1])
    if load:
        bead(c, *out, amino)
    return out


__all__ = ["CODE", "KIND", "OF", "PATH", "SHORT", "UCAG", "UNITS", "WATER_INDEX", "bead", "beads", "block", "carrier", "changes", "ink", "pale", "ring_point", "runs", "sector", "square", "tooth_word", "wheel", "word_strip"]
