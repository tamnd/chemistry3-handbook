"""B3, Chapter 7, fig:rnp-itself. The question of 1982 as three glasses: with the protein of the cell, with the protein taken away, and with an RNA that was made in a glass. Our own short form."""

import itertools

from _b3 import GREY, PROTEIN, hook, page
from _b3_01 import glass, lines, panel, wave, words
from _b3_07 import INKS, INTRON
from _b3 import tint
from chb.figlib import FULL, figure


def thread(c, x, y, joined):
    """An RNA with an intron, or the message and the intron beside it."""
    if joined:
        pts = wave(x, y, 2.0, 0.12, 2)
        for a, b in itertools.pairwise(pts):
            u = (a[0] - x) / 2.0
            c.segment(a, b, color=INKS["exon 1"] if u < 0.3 else INTRON if u < 0.7 else INKS["exon 2"], width=2.6)


@figure("b3-07-rna-that-cuts-itself", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three glasses with an RNA that has an intron. The first one also holds many proteins, the second one had its protein taken away, and in the third one the RNA was made in a glass by an enzyme that was then taken away. In all three the intron comes out.")
def rna_that_cuts_itself(c):
    page(c, FULL, 3.0)
    rows = (("all that is", "in the cell"), ("the protein", "taken away"), ("RNA made in a glass,", "the enzyme taken away"))
    for k, title in enumerate(rows):
        x0 = 0.06 + 4.5 * k
        panel(c, x0, 0.15, x0 + 4.35, 7.45, GREY, 0.97)
        m = x0 + 2.17
        lines(c, m, 7.05, title)
        glass(c, m, 2.2, 2.9, 3.7, 0.78)
        thread(c, m - 1.0, 4.3, True)
        thread(c, m - 1.1, 3.4, True)
        thread(c, m - 0.9, 2.6, True)
        if k == 0:
            for u, v, r in ((-0.9, 3.85, 0.2), (0.2, 3.85, 0.26), (0.95, 3.75, 0.18), (-0.45, 3.0, 0.24), (0.7, 2.98, 0.2), (1.1, 4.5, 0.17), (-1.15, 2.9, 0.16)):
                c.circle((m + u, v), r, fill=tint(PROTEIN, 0.55), color=PROTEIN, width=0.9)
        hook(c, m - 1.55, 1.2, 0.22)
        words(c, m + 0.2, 1.2, "the intron leaves")
