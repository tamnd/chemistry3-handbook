"""A strand of DNA or RNA as every figure of B3 draws it.

A sugar is a small pentagon and a phosphate a circle with a minus. The four letters have four shapes: A and G are long, C and T
(and U) are short, and at the free end A and T have two teeth, G and C three. A tooth of a long letter goes into a gap of the
short one, so that a right pair closes and a wrong one does not. The colours differ in brightness too, and each letter bears its sign.

    xs = strand(c, 1.0, 3.0, "GATTAC")                      # its letters point up; the 5' end is at the left
    strand(c, 1.0, 5.0, "CTAATG", up=False, five="right")   # the partner, written as it stands on the page
    duplex(c, 1.0, 3.0, "GATTAC")                           # both strands; bottom="CTAGTG" draws a wrong pair with a red field
    primer(c, 2.0, 5.0, 1.0)                                # an arrow with half a head, from the 5' to the 3' end
    gene_line(c, 0.8, 3.0, 12.0)                            # the gene of insulin to scale, with its five pieces

The canvas is in centimetres (_b3.page). x is the middle of the first letter at the left, y the middle of its sugar.
"""

import math

from _b3 import GREY, PROTEIN, STRUT, WRONG, tint
from _b3_numbers import PARTNER, START, STOP, pieces

FILL = {"A": "#14532D", "C": "#2563EB", "G": "#F5C451", "T": "#E0705A", "U": "#E0705A"}
SIGN = {"A": "white", "C": "white", "G": "black", "T": "black", "U": "black"}
LONG, SHORT, TOOTH, FOOT, PITCH = 0.72, 0.54, 0.085, 0.16, 0.7
APART = 2 * FOOT + LONG + SHORT                    # from sugar to sugar in a right pair
SUGAR, BONE = "#CBD5E1", "#475569"


def long(letter):
    return letter in "AG"


def base(c, x, y, letter, up=True, width=0.5, size=None, teeth=True, faded=False):
    """One letter with its foot at the sugar (x, y). A long letter has teeth, a short one has the gaps for them."""
    d, n = (1 if up else -1), (3 if letter in "GC" else 2)
    low, high = y + d * FOOT, y + d * (FOOT + (LONG if long(letter) else SHORT))
    x0, u = x - width / 2, width / (2 * n + 1)
    tip = high + d * TOOTH if long(letter) else high - d * TOOTH
    top = [(x0, high)]
    for k in range(n if teeth else 0):
        a, b = x0 + (2 * k + 1) * u, x0 + (2 * k + 2) * u
        top += [(a, high), (a, tip), (b, tip), (b, high)]
    ink = tint(FILL[letter], 0.75) if faded else FILL[letter]
    c.polygon([(x0, low), *top, (x0 + width, high), (x0 + width, low)], fill=ink, color=BONE, width=0.6)
    c.text((x, (low + high) / 2 - d * (0 if long(letter) else 0.5 * TOOTH)), STRUT + letter, color="black" if faded else SIGN[letter], gap=0, **({"size": size} if size else {}))


def sugar(c, x, y, r=0.13):
    """The sugar: a small pentagon with a corner up."""
    c.polygon([(x + r * math.cos(math.radians(90 + 72 * k)), y + r * math.sin(math.radians(90 + 72 * k))) for k in range(5)], fill=SUGAR, color=BONE, width=0.7)


def phosphate(c, x, y, r=0.105):
    """The phosphate: a small circle with a minus."""
    c.circle((x, y), r, fill="white", color=BONE, width=0.7)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=BONE, width=0.9)


def strand(c, x, y, letters, up=True, five="left", pitch=PITCH, ends=True, width=0.5, size=None, teeth=True, faded=(), shifts=None):
    """A strand as it stands on the page from left to right. five says at which side its 5' end is; ends=False leaves the marks
    out only where a caption or a second drawing has them. faded are the numbers of the letters in a pale colour, and shifts
    moves single sugars up or down. Gives the x of each letter."""
    if five not in ("left", "right"):
        raise ValueError("five is left or right")
    xs = [x + k * pitch for k in range(len(letters))]
    ys = [y + (shifts or {}).get(k, 0) for k in range(len(letters))]
    s = -1 if five == "left" else 1                # the phosphate of a letter stands on the side of its 5' end
    way = list(zip(xs, ys, strict=True))
    first = (xs[0] - pitch / 2, ys[0]) if s < 0 else (xs[-1] + pitch / 2, ys[-1])
    c.path([first, *way] if s < 0 else [*way, first], color=BONE, width=1.3)
    for k, a in enumerate(letters):
        other = k + s
        v = (ys[k] + ys[other]) / 2 if 0 <= other < len(ys) else ys[k]
        phosphate(c, xs[k] + s * pitch / 2, v)
        base(c, xs[k], ys[k], a, up, width, size, teeth, k in faded)
        sugar(c, xs[k], ys[k])
    if ends:
        a, b = (xs[0] - pitch / 2 - 0.12, ys[0]), (xs[-1] + 0.16, ys[-1])
        if five == "right":
            a, b = (xs[0] - 0.16, ys[0]), (xs[-1] + pitch / 2 + 0.12, ys[-1])
        end(c, *a, "5" if five == "left" else "3", "left")
        end(c, *b, "3" if five == "left" else "5", "right")
    return xs


def end(c, x, y, number, pos):
    """The mark of an end of a strand: 5' or 3'."""
    c.text((x, y), rf"${number}^\prime$", pos=pos, gap=3)


def partner(letters, rna=False):
    """The other strand as it stands under the first one, letter below letter (from its 3' to its 5' end)."""
    text = "".join(PARTNER[a] for a in letters)
    return text.replace("T", "U") if rna else text


def fits(a, b):
    return PARTNER[a] == b.replace("U", "T") or PARTNER[b] == a.replace("U", "T")


def duplex(c, x, y, top, bottom=None, pitch=PITCH, mark=True, **kw):
    """Two strands, the upper one from 5' to 3' and the lower one from 3' to 5'. y is the middle of the lower sugars. A wrong
    pair has a red field; two long letters push the strands apart, and two short ones leave a hole. Gives the x of each pair."""
    bottom = partner(top) if bottom is None else bottom
    if len(top) != len(bottom):
        raise ValueError(f"{len(top)} letters above and {len(bottom)} below")
    apart = {}
    for k, (a, b) in enumerate(zip(top, bottom, strict=True)):
        wrong = not fits(a, b)
        if wrong and long(a) and long(b):
            apart[k] = (LONG - SHORT) / 2 + TOOTH
        if wrong and mark:
            m, h = x + k * pitch, apart.get(k, 0)
            c.rounded_rect(m - 0.33, y - 0.2 - h, m + 0.33, y + APART + 0.2 + h, 0.08, fill=tint(WRONG, 0.8), color=WRONG, width=0.9)
    xs = strand(c, x, y, bottom, True, "right", pitch, shifts={k: -h for k, h in apart.items()}, **kw)
    strand(c, x, y + APART, top, False, "left", pitch, shifts=apart, **kw)
    return xs


def primer(c, x0, x1, y, words="", colour=PROTEIN, height=0.16, pos="above"):
    """A primer or a new strand as an arrow from its 5' end at x0 to its 3' end at x1, with half a head at the 3' end."""
    s = 1 if x1 > x0 else -1
    if abs(x1 - x0) < 0.35:
        raise ValueError("an arrow needs 0.35 cm")
    c.polygon([(x0, y), (x1 - s * 0.28, y), (x1 - s * 0.28, y + 1.5 * height), (x1, y), (x1 - s * 0.28, y - 0.35 * height), (x0, y - 0.35 * height)], fill=colour, color=None)
    if words:
        c.text(((x0 + x1) / 2, y + (1.5 * height if pos == "above" else -0.35 * height)), STRUT + words, pos=pos, color=colour, gap=1)


def gene_line(c, x, y, width, height=0.5, first=1, last=1431, names=True, marks=True):
    """The gene of insulin from letter first to letter last, to scale: an exon is a box, dark where the text for the protein is,
    and an intron a thin line. names writes the exons under it and the introns above it, and marks the first letter of ATG and the last one of TAG.
    Gives a function that says where a letter stands."""
    def at(n):
        return x + (n - first) * width / (last - first)
    for name, (a, b) in pieces().items():
        a, b = max(a, first), min(b, last)
        if a > b:
            continue
        if name.startswith("intron"):
            c.segment((at(a), y), (at(b), y), color=GREY, width=1.4)
        else:
            c.polygon([(at(a), y - height / 2), (at(b), y - height / 2), (at(b), y + height / 2), (at(a), y + height / 2)], fill=tint(PROTEIN, 0.75), color=PROTEIN, width=0.8)
            u, v = max(a, START), min(b, STOP)
            if u < v:
                c.polygon([(at(u), y - height / 2), (at(v), y - height / 2), (at(v), y + height / 2), (at(u), y + height / 2)], fill=PROTEIN, color=PROTEIN, width=0.8)
        if names:
            thin = name.startswith("intron")
            c.text((at((a + b) / 2), y if thin else y - height / 2), STRUT + name, pos="above" if thin else "below", gap=2, color="mutedtext" if thin else "ink")
    if marks:
        for n, word in ((START, "ATG"), (STOP, "TAG")):
            if first <= n <= last:
                c.segment((at(n), y + height / 2), (at(n), y + height / 2 + 0.3), color="ink", width=0.9)
                c.text((at(n), y + height / 2 + 0.3), STRUT + word, pos="above", gap=1)
    return at


__all__ = ["APART", "BONE", "FILL", "LONG", "PITCH", "SHORT", "SIGN", "base", "duplex", "end", "fits", "gene_line", "long", "partner", "phosphate", "primer", "strand", "sugar"]
