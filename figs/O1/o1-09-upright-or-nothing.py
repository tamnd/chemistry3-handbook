"""O1, Chapter 9, fig:eli-upright. The two forms of 1-bromo-4-tert-butylcyclohexane in their stable shape."""

from _o1_09 import GO, OUT, RIGHT, WRONG, chair, cross, hook, page, ring, words

from chb.figlib import FULL, figure

BULK = r"\mathrm{C(CH_3)_3}"


@figure("o1-09-upright-or-nothing", size=(FULL, 2.1), kind="structure",
        alt="Two chairs of a ring of six with a large group in a flat place at the left end. Left, cis: Br stands straight up at the right end, and a hydrogen atom points straight "
            "down on each neighbour, with a green hook. Right, trans: Br lies flat at the right end; the hydrogen atoms of the neighbours point down, none opposite to Br, with a red cross.")
def upright(c):
    page(c, FULL, 2.1)
    place = ring()
    for x, what, say, colour in ((3.5, "up", "\\emph{cis}: Br is upright", RIGHT), (10.2, "flat", "\\emph{trans}: Br is flat", WRONG)):
        h = GO if what == "up" else "ink"
        groups = [(3, "flat", BULK, "ink", 0.8), (0, what, r"\mathrm{Br}", OUT, 1.35)] + [(k, "up", r"\mathrm{H}", h, 0.95) for k in (1, 5)]
        chair(c, x, 2.95, place, groups)
        words(c, x, 0.35, say, colour)
        (hook if what == "up" else cross)(c, x + 2.6, 1.6, 0.2)
