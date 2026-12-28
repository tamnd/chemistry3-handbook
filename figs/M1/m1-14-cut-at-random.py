"""M1, Chapter 14: ten chains of 40 beads after ten cuts at random places."""

from _m1_14 import ONE, RADICAL, THREE, TWO, beads, lots, page, pieces, scissors, words

from chb.figlib import FULL, figure

H = 2.75


@figure("m1-14-cut-at-random", size=(FULL, H), aspect="auto", kind="particles",
        alt="Ten rows of forty beads. Ten cuts lie at random places. Four rows are whole, three rows have one cut, two rows have two cuts "
             "and one row has three.")
def ten_chains(c):
    page(c, FULL, H)
    cuts = lots()[:10]
    for i, parts in enumerate(pieces(cuts)):
        y, k = 6.3 - 0.6 * i, 0
        for j, n in enumerate(parts):
            beads(c, 0.45 + 0.3 * k + (0.1 * (j - (len(parts) - 1) / 2)), y, n, 0.3, 0.1, (ONE, TWO, THREE, RADICAL)[j])
            k += n
            if j < len(parts) - 1:
                scissors(c, 0.45 + 0.3 * k - 0.15 + 0.1 * (j + 0.5 - (len(parts) - 1) / 2), y, 0.23)
        words(c, 12.95, y, str(len(parts)), "mutedtext")
    words(c, 12.75, 6.75, "pieces", "mutedtext")
    words(c, 0.35, 0.35, "10 cuts, 20 pieces, 20 beads for each piece in the mean", "ink", "right")
