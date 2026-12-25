"""M1, Chapter 13, fig:hrd-with-and-without-ties. Chains without ties stay long after a pull, and a net comes back."""

from _m1_13 import HOT, LOOSE, ONE, Net, page, tangle, walk, words

from chb.figlib import FULL, figure


@figure("m1-13-with-and-without-ties", size=(FULL, 3.2), kind="particles",
        alt="Two rows with three pictures: before, during the pull, after. Upper row, no ties: bent chains, then chains along the pull, then bent chains in a piece that is still long. Lower row, with ties: a net, "
            "the same net stretched, and the net in its first shape.")
def ties(c):
    page(c, FULL, 3.2)
    for x, t in ((1.9, "before"), (6.4, "during the pull"), (11.4, "after")):
        words(c, x, 7.75, t, "mutedtext")
    tangle(c, (0.75, 5.0, 3.05, 7.2), 8, 44, seed=41)
    for k in range(9):
        pts = [p for p in walk(44, (4.45 + 0.1 * (k * 3 % 5), 5.55 + 0.14 * k), step=0.1, turn=26, seed=60 + k, toward=0) if p[0] < 8.4]
        c.path(pts, color=LOOSE, width=1.0)
    tangle(c, (9.4, 5.4, 13.3, 6.8), 9, 44, seed=43)
    n = Net(4, 4, 0.72, seed=9, slack=2.4, reach=1.75)
    n.draw(c, (0.85, 1.35))
    n.draw(c, (4.5, 1.6), 1.75)
    n.draw(c, (10.25, 1.35))
    for y in (6.1, 2.45):
        c.arrow((4.25, y), (3.55, y), color=HOT, width=1.6)
        c.arrow((8.55, y), (9.2, y), color=HOT, width=1.6)
    words(c, 6.4, 4.45, "no ties: the chains have slid, and the piece stays long", LOOSE)
    words(c, 6.4, 0.45, "with ties: each tie comes back to its place", ONE)
