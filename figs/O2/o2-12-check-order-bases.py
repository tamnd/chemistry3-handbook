"""O2, Chapter 12, fig:amn-check-order. Six molecules with one nitrogen atom to judge."""

from _o2_12 import mole, page, tag

from chb.figlib import FULL, figure

H = 1.85
ROW = (("morpholine", 1.0), ("4-nitroaniline", 3.1), ("butan-1-amine", 5.5), ("benzamide", 8.0), ("pyridine", 10.2), ("aniline", 12.05))


@figure("o2-12-check-order-bases", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six skeletal formulas with letters. A: a ring of six with NH and O at opposite places. B: a benzene ring with NH2 and a nitro group at the opposite corner. C: a chain of four carbon atoms with "
            "NH2. D: a benzene ring with a C=O that carries NH2. E: a ring of benzene with N in place of one CH. F: a benzene ring with NH2.")
def order(c):
    page(c, FULL, H)
    for k, (name, x) in enumerate(ROW):
        mole(c, name, x, 2.8, 0.5, color="ink")
        tag(c, x, 0.4, "ABCDEF"[k])
