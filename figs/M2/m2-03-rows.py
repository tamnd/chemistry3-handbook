"""M2, Chapter 3: stacks from the side and as rows of letters. The marks h and c come from the letters, and the long rows from the data set polytypes."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import (
    INK,
    LIGHT,
    RISE,
    WRONG,
    H,
    box,
    marks,
    page,
    record,
    side,
    strip,
    words,
)
from chb.figlib import FULL, figure

R3 = math.sqrt(3)


def key(c, x, y, both=True):
    """What the two colours of a layer mean."""
    for dx, m, t in ((0, "h", "h: the same letter on both sides"), (6.7, "c", "c: two different letters"))[: 2 if both else 1]:
        box(c, x + dx, y - 0.16, 0.42, 0.32, H[m])
        words(c, x + dx + 0.55, y, t, pos="right", gap=0, size="small")


@figure("m2-03-letters-of-a-stack", size=(FULL, 2.9), kind="crystal",
        alt="Three stacks of seven layers from the side, with small balls and a grey line that joins one ball of each layer to the next. Left the line is a zigzag with the letters A B A B A B A. In the "
            "middle it climbs to the right without a turn, A B C A B C A. On the right it goes right, back past the start, and on, with the letters A B A C A B A.")
def letters(c):
    page(c, FULL, 2.9)
    d = 1.02
    for x, word, name in ((1.05, "ABABABA", "A B"), (5.15, "ABCABCA", "A B C"), (10.4, "ABACABA", "A B A C")):
        ys = side(c, word, (x, 1.25), d, columns=4 if word.startswith("ABC") else 3)
        for t, y in zip(word, ys, strict=True):
            words(c, x - 0.62, y, t, colour=INK[t], size="small")
        words(c, x + (1.5 if word.startswith("ABC") else 1.1), 0.35, name)


@figure("m2-03-check-write-the-letters", size=(FULL, 2.6), kind="crystal",
        alt="Three stacks of six layers from the side, with grey small balls. Upright lines mark three places A, B and C in turn. The lowest layer lies on A in each stack. The other layers "
            "have no letter: they are to be found.")
def check(c):
    page(c, FULL, 2.6)
    d, plain = 1.02, dict.fromkeys("ABC", LIGHT)
    for x, word, name in ((1.0, "ABABAB", "left"), (5.4, "ABCABC", "middle"), (9.8, "ABCBAB", "right")):
        w = d * R3 / 2
        for i in range(3):
            for k, t in enumerate("ABC"):
                p = x + w * (i + k / 3)
                c.segment((p, 1.12), (p, 1.35 + 5 * d * RISE + 0.35), color=INK[t], width=0.5, dash="dotted")
                words(c, p, 0.86, t, colour=INK[t], size="footnotesize")
        side(c, word, (x, 1.45), d, columns=3, line=False, colour=plain)
        words(c, x + 1.15, 0.32, name, colour="mutedtext")


@figure("m2-03-sixty-letters", size=(FULL, 3.25), kind="crystal",
        alt="Rows of boxes with letters. Above the 60 layers of a crystal of zinc sulfide in three rows of 20: only six boxes are dark, and each row has the dark boxes at the same two places. "
            "Below the 30 layers of a crystal of cadmium iodide in two rows of 15: 20 boxes are dark.")
def sixty(c):
    page(c, FULL, 3.25)
    zinc, cadmium = record(2310814), record(2106999)
    assert (len(zinc), marks(zinc).count("h"), len(cadmium), marks(cadmium).count("h")) == (60, 6, 30, 20)
    w, h, x = 0.56, 0.52, 1.35
    words(c, x, 7.85, "zinc sulfide, 60 layers", pos="right", gap=0)
    for k in range(3):
        y = 7.0 - 0.68 * k
        words(c, x - 0.15, y + h / 2, f"{20 * k + 1}", pos="left", gap=0, size="small", colour="mutedtext")
        strip(c, zinc[20 * k:20 * k + 20], x, y, w, h, signs=marks(zinc)[20 * k:20 * k + 20], size="footnotesize")
    words(c, x, 4.2, "cadmium iodide, 30 layers", pos="right", gap=0)
    for k in range(2):
        y = 3.35 - 0.68 * k
        words(c, x - 0.15, y + h / 2, f"{15 * k + 1}", pos="left", gap=0, size="small", colour="mutedtext")
        strip(c, cadmium[15 * k:15 * k + 15], x, y, w, h, signs=marks(cadmium)[15 * k:15 * k + 15], size="footnotesize")
    key(c, x, 1.55)
    words(c, x, 0.75, "The number on the left is that of the first layer of the row. The stack grows to the right.", pos="right", gap=0, size="small", colour="mutedtext")


@figure("m2-03-a-fault-in-the-stack", size=(FULL, 3.2), kind="crystal",
        alt="Left a cubic stack of eleven layers from the side. The line that joins the balls climbs to the right, turns back by one step between a layer C and the next layer B, and climbs again. A dotted "
            "line marks the place where a layer A is missing. Right the same layers with their marks: c, c, c, c, c, h, h, c, c, c, c.")
def fault(c):
    page(c, FULL, 3.2)
    word, d = "ABCABCBCABC", 0.8
    signs = ["c" if i in (0, len(word) - 1) else "h" if word[i - 1] == word[i + 1] else "c" for i in range(len(word))]
    assert "".join(signs) == "ccccchhcccc"
    x, y0 = 1.3, 0.75
    ys = side(c, word, (x, y0), d, columns=5, line=True)
    cut = (ys[5] + ys[6]) / 2
    c.segment((0.35, cut), (11.6, cut), color=WRONG, width=1.2, dash="dashed")
    words(c, 11.7, cut, ["one A", "is missing"], pos="right", gap=0, colour=WRONG, size="small")
    for t, m, y in zip(word, signs, ys, strict=True):
        words(c, 0.62, y, t, colour=INK[t], size="small")
        box(c, 7.2, y - 0.27, 0.62, 0.54, H[m], m, "#FFFFFF" if m == "h" else "ink")
    for i, t in ((5, "B on both sides"), (6, "C on both sides"), (3, "C below, B above"), (8, "C below, B above")):
        words(c, 8.05, ys[i], t, pos="right", gap=0, size="small", colour="ink" if i in (5, 6) else "mutedtext")
    words(c, 7.5, 7.85, "marks", size="small", colour="mutedtext")
    words(c, x + 1.9, 7.85, "from the side", size="small", colour="mutedtext")


@figure("m2-03-problem-stack-strip", size=(FULL, 1.6), kind="drawing",
        alt="Four rows of twelve boxes, named K, L, M and N. K has only light boxes. In L each third box is dark. In M each second box is dark. In N all boxes are dark.")
def problem(c):
    page(c, FULL, 1.6)
    for k, (name, m) in enumerate((("K", "c" * 12), ("L", "hcc" * 4), ("M", "hc" * 6), ("N", "h" * 12))):
        y = 3.2 - 0.78 * k
        words(c, 0.75, y + 0.28, name)
        for i, t in enumerate(m):
            box(c, 1.3 + 0.62 * i, y, 0.62, 0.56, H[t])
    for y, m, t in ((2.55, "h", "h"), (1.85, "c", "c")):
        box(c, 9.7, y - 0.2, 0.5, 0.4, H[m])
        words(c, 10.4, y, t, pos="right", gap=0)
