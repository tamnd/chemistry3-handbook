"""B3, Chapter 13, fig:sqc-stopped. A piece of the gene of insulin after the right primer, and the chains of the glass with the stopper of G."""

from _b3 import GREY, WRONG
from _b3_01 import words
from _b3_12 import TO_RIGHT, page, way
from _b3_13 import NEW, tiles
from chb.figlib import FULL, figure

S, X = 0.62, 5.6


@figure("b3-13-stopped-at-each-letter", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Below, the pattern strand with nine letters, ACACGCCGA. Above it four new chains, all with the same orange primer. They read TG, TGTG, TGTGCG and TGTGCGG, and the last G of each has a red frame. On the right stand their lengths: 2, 4, 6 and 7 letters after the primer.")
def stopped(c):
    page(c, FULL, 2.9)
    old = "".join({"A": "T", "T": "A", "G": "C", "C": "G"}[a] for a in NEW[:9])
    c.segment((1.3, 1.1), (X, 1.1), color=GREY, width=2.0)
    tiles(c, X, 1.1, old, S)
    c.text((1.2, 1.1), r"$3^\prime$", pos="left", gap=2)
    c.text((X + 9 * S + 0.1, 1.1), r"$5^\prime$", pos="right", gap=2)
    words(c, 3.4, 0.55, "pattern", colour="mutedtext")
    stops = [k + 1 for k, a in enumerate(NEW[:9]) if a == "G"]
    if stops != [2, 4, 6, 7]:
        raise ValueError(stops)
    for r, n in enumerate(stops):
        y = 2.35 + 1.15 * r
        way(c, 1.3, X - 0.05, y, TO_RIGHT, 0.16)
        c.text((1.2, y), r"$5^\prime$", pos="left", gap=2)
        tiles(c, X, y, NEW[:n], S, wrong=(n - 1,))
        words(c, X + n * S + 0.2, y, "ends", "right", WRONG)
        words(c, 13.3, y, f"{n} letters", "left")
    words(c, 3.4, 6.45, "primer", colour=TO_RIGHT)
    words(c, X + 2.0, 6.9, "new letters")
