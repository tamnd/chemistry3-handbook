"""B3, Chapter 4, fig:rpl-opening. A pile of a hundred copies of this book, 100 x 1.5 million letters, with one wrong letter; and a bacterium, which makes one wrong letter in about five billion (2.1e-10, Niccum 2018)."""

from _b3 import DNA, EDGE, GREY, WRONG, page, tint
from _b3_01 import cell, helix, words
from _b3_strand import base
from chb.figlib import FULL, figure

INKS = ("#1E3A8A", "#0F6868", "#B45309", "#86198F", "#4D7C0F", "#64748B")


@figure("b3-04-opening-a-hundred-copies", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On the left ten piles of ten books. A lens on one book shows five letters, and the middle one is red. On the right a bacterium with its thread of DNA, and below it stands: one wrong letter in five billion.")
def opening(c):
    page(c, FULL, 2.7)
    c.segment((0.1, 1.05), (8.0, 1.05), color=EDGE, width=1.2)
    for k in range(10):
        for j in range(10):
            x, y = 0.2 + 0.78 * k + 0.05 * ((3 * j + k) % 3 - 1), 1.07 + 0.37 * j
            c.polygon([(x, y), (x + 0.68, y), (x + 0.68, y + 0.35), (x, y + 0.35)], fill=tint(INKS[(3 * j + 2 * k) % 6], 0.35), color="#475569", width=0.5)
            c.segment((x + 0.1, y + 0.17), (x + 0.42, y + 0.17), color="white", width=1.0)
    c.segment((4.35, 2.75), (5.0, 3.95), color=EDGE, width=1.0)
    c.circle((5.55, 5.3), 1.45, fill="white", color=EDGE, width=2.0)
    for k, a in enumerate("GATCA"):
        base(c, 4.55 + 0.5 * k, 4.75, a, width=0.42, faded=k != 2)
    c.rounded_rect(5.29, 4.8, 5.81, 5.55, 0.06, color=WRONG, width=1.8)
    words(c, 4.0, 0.5, "150 million letters, one of them wrong")
    cell(c, 11.0, 3.2, 4.6, 2.0)
    for j, (v, w) in enumerate(((3.55, 2.9), (3.15, 3.5), (2.75, 2.7))):
        helix(c, 11.0 - w / 2 + 0.1 * j, v, w, high=0.11, turns=w / 0.7, width=1.1)
    words(c, 11.0, 4.75, "Escherichia coli", colour=GREY)
    words(c, 11.0, 0.95, "one letter wrong", colour=DNA)
    words(c, 11.0, 0.5, "in five billion", colour=DNA)
