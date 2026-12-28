"""B3, Chapter 11, fig:gtl-stranger-reads. The steps from a gene to a finished protein in a human cell and in a bacterium, as a table with marks."""

from _b3 import RIGHT, WRONG, cross, hook, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

ROWS = (("start of the copy", "own promoter", "looks for another one", False),
        ("introns", "are cut out", "stay in the message", False),
        ("start of the protein", "from the cap to an AUG", "a short word before the AUG", False),
        ("the words", "GAA is Glu", "GAA is Glu", True),
        ("the twenty amino acids", "the same", "the same", True),
        ("leader and middle piece", "are cut off", "stay", False),
        ("bridges of sulfur", "close in a room of their own", "do not last inside", False))


@figure("b3-11-stranger-reads", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="A table for a gene with introns. In the bacterium the words and the twenty amino acids are the same as in a human cell. Different are the promoter, the introns that stay, the sign for the start of the protein, the leader and middle piece that stay, and the bridges that do not last.")
def stranger(c):
    page(c, FULL, 2.55)
    y0, h = 5.6, 0.72
    words(c, 6.0, 6.0, "human cell", colour="mutedtext")
    words(c, 10.55, 6.0, "\\emph{E. coli}", colour="mutedtext")
    c.segment((0.1, y0), (13.36, y0), color="ink", width=0.9)
    for k, (step, one, two, same) in enumerate(ROWS):
        y = y0 - (k + 0.5) * h
        if same:
            c.polygon([(0.1, y - h / 2), (13.36, y - h / 2), (13.36, y + h / 2), (0.1, y + h / 2)], fill=tint(RIGHT, 0.9), color=None)
        words(c, 0.2, y, step, "right")
        words(c, 6.0, y, one)
        words(c, 10.55, y, two)
        (hook if same else cross)(c, 13.05, y, 0.14 if same else 0.11, RIGHT if same else WRONG)
        c.segment((0.1, y - h / 2), (13.36, y - h / 2), color="#D5D9DE", width=0.6)
