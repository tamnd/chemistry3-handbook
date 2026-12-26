"""B1, Chapter 12, fig:dna-dodecamer. The helix 1BNA from two sides: into the wide groove and into the narrow one."""

from _b1 import DNA, page, scalebar
from _b1_12 import GREY, SECOND, helix, look, say
from chb.figlib import FULL, figure

H, S = 3.5, 0.185
WIDE, NARROW = 105, 285


@figure("b1-12-dodecamer-in-space", size=(FULL, H), kind="molecule-3d",
        alt="The same short helix twice, upright. Two bands, one dark and one light blue, wind around each other, and twelve bars join them. At the left the reader looks into a wide gap between the bands, at the right into a narrow one. A ruler shows 1 nanometre.")
def f(c):
    page(c, FULL, H)
    for x, turn in ((3.6, WIDE), (9.9, NARROW)):
        helix(c, look((x, 4.55), S, turn), 5.0, 2.8)
    say(c, 3.6, 0.45, "into the wide groove", GREY)
    say(c, 9.9, 0.45, "into the narrow groove", GREY)
    scalebar(c, 5.95, 0.75, 10 * S, "1 nm")
    say(c, 6.75, 4.9, "strand 1", DNA)
    say(c, 6.75, 4.3, "strand 2", SECOND)
