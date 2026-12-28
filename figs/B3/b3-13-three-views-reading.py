"""B3, Chapter 13, fig:sqc-three-views. Reading in three views: stripes on a film, a chain without the OH, and the share of the chains that get as far as a letter (p = 0.002)."""

from _b3 import GREY, WRONG
from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, page, way
from _b3_13 import NEW, ladder, tiles
from chb.figlib import FULL, figure


@figure("b3-13-three-views-reading", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a film with four lanes and ten dark stripes at different heights. For the molecule: a pattern strand with a new chain above it that ends with an H in place of OH, so that the next letter finds no place. On paper: a curve that falls from 100 percent at letter 0 to 37 percent at letter 500.")
def three_views(c):
    page(c, FULL, 2.7)
    for x, t in ((2.0, "for the eye"), (6.6, "for the molecule"), (11.3, "on paper")):
        words(c, x, 6.5, t, colour="mutedtext")
    ladder(c, 0.6, 0.5, NEW[:10], 4.2, 0.7)
    old = "".join({"A": "T", "T": "A", "G": "C", "C": "G"}[a] for a in NEW[:7])
    tiles(c, 5.0, 2.6, old, 0.48)
    tiles(c, 5.0, 3.6, NEW[:4], 0.48)
    way(c, 4.0, 4.95, 3.6, SHORT_ONE)
    c.segment((4.2, 2.6), (5.0, 2.6), color=GREY, width=1.6)
    words(c, 7.25, 3.6, "H", colour=WRONG)
    c.circle((7.25, 3.6), 0.26, fill=None, color=WRONG, width=1.6)
    tiles(c, 7.7, 4.75, NEW[4], 0.48)
    c.arrow((7.94, 4.45), (7.45, 3.95), color=GREY, width=1.0, dash="dashed")
    words(c, 6.6, 1.55, "no OH, no next bond")
    at = plot(c, 9.9, 1.35, 3.4, 3.9, (0, 500), (0, 100), [0, 250, 500], [0, 50, 100], "letter", "chains, percent")
    c.path([at(n, 100 * 0.998**n) for n in range(0, 501, 10)], color=SHORT_ONE, width=2.0)
