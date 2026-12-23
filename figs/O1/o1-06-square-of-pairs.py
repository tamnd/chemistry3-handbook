"""O1, Chapter 6, fig:mir-square-pairs. The four forms at the corners of a square: diagonals are enantiomers, sides diastereomers."""

from _o1_06 import IN, OTHER, box, grey, link, named, page, words

from chb.figlib import FULL, figure

W = 0.9 * FULL


def other(letters):
    """The letters of the mirror image."""
    return letters.translate(str.maketrans("RS", "SR"))


@figure("o1-06-square-of-pairs", size=(W, 2.5), aspect="auto", kind="drawing",
        alt="A square with (2R,3R) and (2R,3S) above, (2S,3R) and (2S,3S) below. Two thick arrows along the diagonals say enantiomers. Four thin "
            "arrows along the sides say diastereomers.")
def square(c):
    page(c, W, 2.5)
    x0, x1, y0, y1 = 2.0, 7.4, 1.0, 5.3
    corner = {"2R,3R": (x0, y1), "2R,3S": (x1, y1), "2S,3R": (x0, y0), "2S,3S": (x1, y0)}
    b = {k: box(c, x, y, 2.2, 0.8, [named(k)]) for k, (x, y) in corner.items()}
    for a in ("2R,3R", "2R,3S"):
        link(c, b[a], b[other(a)], colour=OTHER, width=2.0, back=True)
    for p, q in (("2R,3R", "2R,3S"), ("2S,3R", "2S,3S"), ("2R,3R", "2S,3R"), ("2R,3S", "2S,3S")):
        assert sum(i != j for i, j in zip(p, q)) == 1
        link(c, b[p], b[q], colour=IN, width=1.1, dash="dashed", back=True)
    c.segment((9.1, 4.2), (9.9, 4.2), color=OTHER, width=2.0)
    words(c, 9.1, 3.8, "enantiomers", OTHER, pos="right")
    grey(c, 9.1, 3.35, "both centres change", pos="right")
    c.segment((9.1, 2.5), (9.9, 2.5), color=IN, width=1.1, dash="dashed")
    words(c, 9.1, 2.1, "diastereomers", IN, pos="right")
    grey(c, 9.1, 1.65, "one centre changes", pos="right")
