"""B3, Chapter 11, fig:gtl-apart-and-together. One chain of 86 amino acids that folds and is cut (the cell), and two chains made apart as tails of a large protein (1978)."""

from _b3 import GREY, PROTEIN, SULFUR, page, tint
from _b3_01 import lines, panel, words
from _b3_11 import GUEST
from chb.figlib import FULL, figure

CHAIN_A, CHAIN_B = "#1D4ED8", PROTEIN


def thread(c, pts, colour, width=4.0):
    c.path(pts, color=colour, width=width)


def pair(c, x, y, middle):
    """Chain A above chain B with their bridges, with or without the piece in the middle."""
    thread(c, [(x, y), (x + 1.9, y)], CHAIN_B)
    thread(c, [(x + 0.25, y + 0.75), (x + 1.55, y + 0.75)], CHAIN_A)
    if middle:
        thread(c, [(x + 1.9, y), (x + 2.4, y + 0.3), (x + 2.45, y + 1.05), (x + 1.8, y + 1.45), (x - 0.1, y + 1.4), (x - 0.25, y + 0.95), (x + 0.25, y + 0.75)], GREY, 2.4)
    for p, q in (((x + 0.65, y), (x + 0.65, y + 0.75)), ((x + 1.35, y), (x + 1.35, y + 0.75))):
        c.segment(p, q, color=SULFUR, width=2.0)
    c.path([(x + 0.5, y + 0.8), (x + 0.5, y + 1.02), (x + 0.95, y + 1.02), (x + 0.95, y + 0.8)], color=SULFUR, width=1.8)


def big(c, x, y, colour, name):
    c.circle((x, y), 0.62, fill=tint(GUEST, 0.8), color=GUEST, width=1.1)
    thread(c, [(x + 0.62, y), (x + 1.75, y)], colour)
    words(c, x + 1.2, y + 0.35, name, colour=colour)


@figure("b3-11-apart-and-together", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Two rows. The cell: one chain of B, a middle piece and A folds, three bridges close, and the middle piece is cut out. 1978: chain A and chain B are made in two bacteria, each as the tail of a large protein. They are cut off and mixed, and a part of them finds the right bridges.")
def two_ways(c):
    page(c, FULL, 3.1)
    panel(c, 0.1, 4.25, 13.36, 7.75, PROTEIN)
    panel(c, 0.1, 0.1, 13.36, 4.05, GUEST)
    words(c, 0.3, 7.4, "the cell", "right", PROTEIN)
    words(c, 0.3, 3.7, "1978", "right", GUEST)
    y = 5.65
    thread(c, [(0.4, y), (1.4, y)], CHAIN_B)
    thread(c, [(1.4, y), (2.7, y)], GREY, 2.4)
    thread(c, [(2.7, y), (3.45, y)], CHAIN_A)
    for x, t, k in ((0.9, "B", CHAIN_B), (2.05, "middle", GREY), (3.05, "A", CHAIN_A)):
        words(c, x, y + 0.38, t, colour=k)
    words(c, 1.95, 4.65, "one chain")
    c.arrow((3.8, y + 0.1), (4.7, y + 0.1), width=1.1)
    pair(c, 5.4, y - 0.35, True)
    words(c, 6.45, 4.65, "it folds, bridges close")
    c.arrow((8.35, y + 0.1), (9.25, y + 0.1), width=1.1)
    pair(c, 10.2, y - 0.35, False)
    words(c, 11.15, 4.65, "the middle is cut out")
    big(c, 1.0, 2.75, CHAIN_A, "A")
    big(c, 1.0, 1.3, CHAIN_B, "B")
    words(c, 1.95, 0.42, "two bacteria, two tails")
    c.arrow((3.3, 2.0), (4.2, 2.0), width=1.1)
    thread(c, [(5.0, 2.6), (5.4, 2.8), (5.9, 2.55), (6.3, 2.7)], CHAIN_A)
    thread(c, [(5.0, 1.6), (5.5, 1.35), (6.1, 1.6), (6.7, 1.35), (7.0, 1.45)], CHAIN_B)
    words(c, 6.0, 0.42, "cut off, cleaned, mixed")
    c.arrow((7.6, 2.0), (8.5, 2.0), width=1.1)
    pair(c, 8.95, 1.65, False)
    words(c, 9.95, 1.2, "a part")
    lines(c, 12.2, 2.3, ["and many", "wrong pairs"], colour="mutedtext")
    words(c, 10.6, 0.42, "bridges close")
