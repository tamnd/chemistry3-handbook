"""P10, Chapter 13: the ring of the data lab with its thirty lines, and the sheet for the morning."""

import csv
from pathlib import Path

from _p10_pet import (BACK, BAD, BETA, FILL, FINE, FULL, GAMMA, GREY, INK, LABEL, MARK, MOTHER, PALE, SHINE, bold, card, figure, lines, math, np, page, rect, says, tint, words)

HERE = Path(__file__).resolve().parents[2] / "data/P10/ring-model/extract"


def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return [r for r in csv.reader(v for v in f if not v.startswith("#"))][1:]


PAIRS = [(int(a), int(b)) for _, a, b in rows("pairs.csv")]
ORIGIN = [o for _, o in rows("answer.csv")]


def place(x, y, r, k):
    """The middle of the inner face of detector k. Number 40 is at the top, and the numbers go round as on a clock."""
    a = math.radians(9 * k)
    return x + r * math.sin(a), y + r * math.cos(a)


def clock(c, x, y, r, thick, lit=(), size=FINE, every=1, out=0.24):
    for k in range(1, 41):
        a0, a1 = math.radians(9 * k - 4.0), math.radians(9 * k + 4.0)
        pts = [(x + q * math.sin(a), y + q * math.cos(a)) for q, a in ((r, a0), (r + thick, a0), (r + thick, a1), (r, a1))]
        c.polygon(pts, color=GREY, fill="#E5E7EB", width=0.5, layer=FILL)
        if k % every == 0:
            c.text(place(x, y, r + thick + out, k), str(k), size=size)


@figure("p10-13-sheet-with-a-ring", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A ring of forty small detectors, numbered like a clock with 40 at the top, 10 at the right, 20 at the bottom and 30 at the left. The radius is 4 centimetres. A cross marks the middle, and the first pair, 15 and 30, is drawn as a line.")
def sheet(c):
    """P10, Chapter 13, fig:pet-sheet-ring."""
    page(c, FULL, 3.6)
    x, y, r = 4.7, 4.57, 4.0
    clock(c, x, y, r, 0.12)
    for k in range(-3, 4):
        c.segment((x + k, y - 0.07), (x + k, y + 0.07), color=GREY, width=0.6)
        c.segment((x - 0.07, y + k), (x + 0.07, y + k), color=GREY, width=0.6)
    c.segment((x - 3.4, y), (x + 3.4, y), color=PALE, width=0.6, layer=BACK)
    c.segment((x, y - 3.4), (x, y + 3.4), color=PALE, width=0.6, layer=BACK)
    c.segment(place(x, y, r, 15), place(x, y, r, 30), color=INK, width=1.0)
    lines(c, 9.9, 7.4, ("The line of pair 1", "from 15 to 30", "is drawn."))
    lines(c, 9.9, 5.4, ("The marks on the", "cross are 1 cm", "apart."), color=GREY)
    says(c, "drawn by us")


@figure("p10-13-thirty-lines", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The ring with all thirty lines. Most of the green lines meet at a point to the upper right of the middle, and most of the blue ones at a point to the lower left. Five dashed red lines pass both points.")
def thirty(c):
    """P10, Chapter 13, fig:pet-thirty-lines."""
    page(c, FULL, 3.2)
    x, y, r = 4.0, 4.05, 3.4
    clock(c, x, y, r, 0.12, every=5)
    look = {"P": (GAMMA, "solid"), "Q": (BETA, "solid"), "chance": (BAD, "dashed")}
    for p, o in zip(PAIRS, ORIGIN, strict=True):
        c.segment(place(x, y, r, p[0]), place(x, y, r, p[1]), color=look[o][0], width=1.0, dash=look[o][1])
    for u, v in ((13.3, 11.5), (-17.9, -8.3)):
        c.circle((x + u * r / 40, y + v * r / 40), 0.17, color=INK, fill=None, width=1.6, layer=LABEL)
    for k, (o, text) in enumerate((("P", "15 lines from the right one"), ("Q", "10 lines from the left one"), ("chance", "5 lines by chance"))):
        c.segment((8.2, 6.6 - 0.75 * k), (8.9, 6.6 - 0.75 * k), color=look[o][0], width=1.6, dash=look[o][1])
        words(c, 9.05, 6.6 - 0.75 * k, text, pos="right")
    c.circle((8.55, 4.2), 0.17, color=INK, fill=None, width=1.6)
    lines(c, 9.05, 4.2, ("found by a program", "from the lines only"))
    lines(c, 8.2, 2.7, ("Six pairs came twice or more,", "so you see fewer than", "thirty lines."), color=GREY)
    says(c, "simulated")


@figure("p10-13-sheet-for-a-morning", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Five slips: A needs 16 parts, B 11, C 6, D 4 and E 2. Below, a table with five hours from eight to twelve and an empty field for a slip under each. Under the hours stand the factors 1.46, 2.13, 3.12, 4.55 and 6.65.")
def morning(c):
    """P10, Chapter 13, fig:pet-sheet-morning."""
    page(c, FULL, 2.7)
    for k, (tag, n) in enumerate(zip("ABCDE", (16, 11, 6, 4, 2), strict=True)):
        x = 2.55 + 2.2 * k
        rect(c, x, 5.15, x + 1.95, 6.55, color=INK, fill=tint(SHINE, 0.8), width=1.0)
        bold(c, x + 0.35, 5.85, tag)
        words(c, x + 1.25, 5.85, f"{n} parts")
    words(c, 2.3, 5.85, "slips", pos="left")
    half = 109.77 / 60
    for k in range(5):
        x = 2.55 + 2.2 * k
        words(c, x + 0.97, 4.6, f"{8 + k} o'clock")
        rect(c, x, 2.95, x + 1.95, 4.25, color=GREY, fill="white", width=0.9)
        f = 2 ** ((k + 1) / half)
        words(c, x + 0.97, 2.5, f"{f:.2f}")
        rect(c, x, 1.0, x + 1.95, 2.1, color=GREY, fill="white", width=0.9)
    words(c, 2.3, 3.6, "one slip", pos="left")
    words(c, 2.3, 2.5, "times", pos="left")
    words(c, 2.3, 1.55, "gives", pos="left")
    says(c, "invented", y=0.4)
