"""T6, Chapter 9, opening. A handful of beads has walls inside for a football field."""

# names
from _t6 import LINE, page, rect, says, tint, words
from _t6_09 import heap

from chb.figlib import FULL, figure
# end

H = 2.35
GRASS = "#2F855A"


@figure("t6-09-opening-bead-and-field", size=(FULL, H), kind="drawing",
        alt="On the left a small bowl with beads, 36 grams, and beside it one bead of 4 millimetres. An arrow with the word unfolded goes to a football field seen from above, 105 by 68 metres.")
def way(c):
    page(c, FULL, H)
    heap(c, 2.4, 1.85, 0.2, rows=(9, 8, 7, 5, 3))
    c.path([(0.4, 2.5), (0.75, 1.75), (1.3, 1.6), (3.5, 1.6), (4.05, 1.75), (4.4, 2.5)], color=LINE, width=2.6)
    words(c, 2.4, 0.95, "36 g of beads, each 4 mm wide")
    c.arrow((4.75, 3.2), (6.55, 3.2), width=2.4)
    words(c, 5.65, 3.65, "unfolded")
    x0, y0, s = 7.0, 1.6, 6.0 / 105
    x1, y1, ym = x0 + 105 * s, y0 + 68 * s, y0 + 34 * s
    rect(c, x0, y0, x1, y1, colour=GRASS, width=1.6, fill=tint(GRASS, 0.75))
    c.segment(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color="#ffffff", width=1.4)
    c.circle(((x0 + x1) / 2, ym), 9.15 * s, color="#ffffff", width=1.4)
    for x, d in ((x0, 1), (x1, -1)):
        for w, h in ((16.5, 40.3), (5.5, 18.3)):
            c.path([(x, ym - h / 2 * s), (x + d * w * s, ym - h / 2 * s), (x + d * w * s, ym + h / 2 * s), (x, ym + h / 2 * s)], color="#ffffff", width=1.4)
    words(c, (x0 + x1) / 2, 0.95, "walls inside: a football field, 7000 m²")
    says(c, 13.35, 0.3, "computed, for beads that we invented")
